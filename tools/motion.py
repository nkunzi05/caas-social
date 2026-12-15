"""Render a motion-graphics Reel (1080x1920, 30 fps) from an animated HTML page.

Usage:  python3 tools/motion.py posts/<post-id> [--seconds 20] [--music upbeat|chill|lofi|house|none] [--cover 1.2]
Input:  posts/<post-id>/motion.html  (1080x1920 page, animated with CSS @keyframes and/or a window.onSeek(t) hook)
Output: posts/<post-id>/reel.mp4 + reel-cover.jpg (the frame at --cover seconds)

How it films: every CSS animation / transition on the page is paused and moved to the exact frame time
(document.getAnimations() -> currentTime), and window.onSeek(t) (seconds) is called if the page defines it,
for counters and anything driven by JS. So the page never runs on its own clock and every frame is exact.
Write animations with absolute `animation-delay`s from t=0 and `animation-fill-mode: both`.
The page may set <body data-seconds="20"> to give its own length.
Sound: an original track from tools/music.py (no samples, nothing Instagram can mute).
"""
import argparse
import asyncio
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from music import STYLES, make_track, pick_style, write_wav  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

W, H, FPS = 1080, 1920, 30

SEEK_JS = """t => {
  for (const a of document.getAnimations()) { a.pause(); a.currentTime = t * 1000; }
  if (window.onSeek) window.onSeek(t);
}"""


def page_time(t, timing):
    """Video time -> page time. Each scene plays at normal speed, then holds its last frame until the voice is done."""
    if not timing:
        return t
    sc = [s for s in timing["scenes"] if s["video_start"] <= t + 1e-6][-1]
    return min(sc["page_start"] + t - sc["video_start"], sc["page_end"] - 0.02)


async def film(page_path: Path, seconds: float, out_video: Path, cover_t: float, cover_path: Path, timing=None):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": W, "height": H})
        await pg.goto(page_path.resolve().as_uri())
        await pg.wait_for_load_state("networkidle")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        if not seconds:
            seconds = float(await pg.evaluate("document.body.dataset.seconds || 20"))
        tmp_out = out_video.with_name(out_video.stem + ".tmp.mp4")
        ff = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg",
             "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
             "-profile:v", "high", "-movflags", "+faststart", str(tmp_out)], stdin=subprocess.PIPE)
        n = int(round(seconds * FPS))
        for i in range(n):
            t = i / FPS
            await pg.evaluate(SEEK_JS, page_time(t, timing))
            jpg = await pg.screenshot(type="jpeg", quality=92)
            ff.stdin.write(jpg)
            if i == int(cover_t * FPS):
                cover_path.write_bytes(jpg)
        ff.stdin.close()
        await b.close()
        if ff.wait() != 0:
            sys.exit("ffmpeg failed")
        os.replace(tmp_out, out_video)
    return seconds


async def stills(page_path: Path, times: list[float], outdir: Path):
    """Draw single frames at full size (for checking before the full render)."""
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": W, "height": H})
        await pg.goto(page_path.resolve().as_uri())
        await pg.wait_for_load_state("networkidle")
        await pg.evaluate("document.fonts.ready")
        for t in times:
            await pg.evaluate(SEEK_JS, t)
            await pg.screenshot(path=str(outdir / f"still_{t:05.2f}.jpg"), type="jpeg", quality=85)
        await b.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--seconds", type=float, default=0)
    ap.add_argument("--music", choices=(*STYLES, "none"))
    ap.add_argument("--cover", type=float, default=1.2, help="time (s) of the frame used as reel-cover.jpg")
    ap.add_argument("--stills", help="comma-separated times: only draw these frames into --out (no video)")
    ap.add_argument("--out", help="folder for --stills")
    a = ap.parse_args()
    folder = Path(a.folder)
    page = folder / "motion.html"
    if not page.exists():
        sys.exit(f"{page} not found")
    if a.stills:
        out = Path(a.out or folder)
        out.mkdir(parents=True, exist_ok=True)
        asyncio.run(stills(page, [float(x) for x in a.stills.split(",")], out))
        return
    with tempfile.TemporaryDirectory() as td:
        silent = Path(td) / "silent.mp4"
        tf = folder / "timing.json"                                  # written by tools/voice.py plan
        timing = json.loads(tf.read_text()) if tf.exists() else None
        seconds = asyncio.run(film(page, timing["seconds"] if timing else a.seconds, silent, a.cover,
                                   folder / "reel-cover.jpg", timing))
        out = folder / "reel.mp4"
        tmp_out = folder / "reel.tmp.mp4"
        if a.music == "none":
            audio = ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        else:
            style, seed = pick_style(folder.name)
            style = a.music or style
            wav = Path(td) / "music.wav"
            write_wav(wav, make_track(seconds, style, seed))
            audio = ["-i", str(wav)]
            print(f"soundtrack: {style}")
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), *audio, "-map", "0:v", "-map", "1:a",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                            str(tmp_out)])
        if r.returncode != 0:
            sys.exit("ffmpeg (audio) failed")
        os.replace(tmp_out, out)
        print(out, f"{out.stat().st_size / 1e6:.1f} MB, {seconds:.1f} s")


if __name__ == "__main__":
    main()
