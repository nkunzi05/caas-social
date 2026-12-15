"""Put a voice-over on a tip Reel.

script.json in the post folder, one entry per scene, in order:
  [{"page_start": 0, "page_end": 2.7, "text": "Your Facebook page is not a website."}, ...]
voice/01.mp3, 02.mp3 ... = the spoken line for each scene (ElevenLabs, see RUNBOOK step 4b).

  python3 tools/voice.py posts/<id> split   cut voice/take.mp3 (one recording, ~1.5 s pauses) into 01.mp3, 02.mp3 ...
  python3 tools/voice.py posts/<id> clean   raw line-1.mp3, line-2.mp3 ... -> trimmed, 8% faster, even volume 01.mp3, 02.mp3 ...
  python3 tools/voice.py posts/<id> plan    measure the clips -> timing.json (scenes hold until their line is finished)
  python3 tools/motion.py posts/<id> ...    film it (picks up timing.json by itself)
  python3 tools/voice.py posts/<id> mix     lay the voice over reel.mp4; the music dips under the voice
"""
import json
import re
import subprocess
import sys
from pathlib import Path

LEAD, TAIL = 0.12, 0.30   # silence before and after each line, seconds


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True, check=True).stdout)


def clips(folder, n):
    c = [folder / "voice" / f"{i + 1:02d}.mp3" for i in range(n)]
    missing = [x.name for x in c if not x.exists()]
    if missing:
        sys.exit(f"missing voice clips: {missing}")
    return c


def split(folder, n):
    """Cut the take at its n-1 longest pauses."""
    take = folder / "voice" / "take.mp3"
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(take), "-af", "silencedetect=n=-38dB:d=0.35", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    total = dur(take)
    gaps = [(a, b) for a, b in zip(st, en + [total] * (len(st) - len(en)))]
    inner = [g for g in gaps if g[0] > 0.3 and g[1] < total - 0.3]
    print("pauses:", [f"{a:.2f}-{b:.2f}" for a, b in inner])
    cuts = sorted(sorted(inner, key=lambda g: g[0] - g[1])[: n - 1])
    if len(cuts) < n - 1 or any(b - a < 0.7 for a, b in cuts):
        sys.exit("can't find the pauses between lines: make one clip per line instead")
    begin = next((b for a, b in gaps if a <= 0.05), 0.0)
    finish = next((a for a, b in gaps if b >= total - 0.05), total)
    edges = [begin] + [x for a, b in cuts for x in (a, b)] + [finish]
    for i in range(n):
        a, b = max(edges[2 * i] - 0.04, 0), min(edges[2 * i + 1] + 0.10, total)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(take), "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-af",
                        f"afade=t=out:st={b - 0.06:.3f}:d=0.06", "-b:a", "192k", str(folder / "voice" / f"{i + 1:02d}.mp3")], check=True)


def clean(folder, n):
    cut = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence={}"
    for i in range(1, n + 1):
        raw, out = folder / "voice" / f"line-{i}.mp3", folder / "voice" / f"{i:02d}.mp3"
        chain = f"{cut.format(0.03)},areverse,{cut.format(0.08)},areverse,atempo=1.08"
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", chain + ",volumedetect", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        gain = -20 - float(re.search(r"mean_volume: (-?[\d.]+)", log)[1])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", f"{chain},volume={gain:.1f}dB",
                        "-b:a", "192k", str(out)], check=True)
        print(out.name, f"{dur(out):.1f}s")


def main():
    folder, cmd = Path(sys.argv[1]), sys.argv[2]
    script = json.loads((folder / "script.json").read_text())
    if cmd == "clean":
        clean(folder, len(script))
        return
    if cmd == "split":
        split(folder, len(script))
        return
    cs = clips(folder, len(script))
    if cmd == "plan":
        t, scenes = 0.0, []
        for s, c in zip(script, cs):
            d = dur(c)
            length = max(s["page_end"] - s["page_start"], LEAD + d + TAIL)
            scenes.append({**s, "video_start": round(t, 3), "voice_at": round(t + LEAD, 3), "voice_len": round(d, 3)})
            print(f"{t:5.1f}s  scene {length:4.1f}s  voice {d:4.1f}s  {s['text']}")
            t += length
        (folder / "timing.json").write_text(json.dumps({"seconds": round(t, 2), "scenes": scenes}, indent=1, ensure_ascii=False))
        print(f"total {t:.1f}s" + ("   TOO LONG: cut words, aim for 20 s or less" if t > 21 else ""))
        return
    timing = json.loads((folder / "timing.json").read_text())
    inputs, flt = ["-i", str(folder / "reel.mp4")], []
    for i, (c, s) in enumerate(zip(cs, timing["scenes"])):
        inputs += ["-i", str(c)]
        ms = int(s["voice_at"] * 1000)
        flt.append(f"[{i + 1}:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=80,adelay={ms}|{ms}[v{i}]")
    n = len(cs)
    flt.append("".join(f"[v{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,apad,loudnorm=I=-15:TP=-1.5:LRA=7,"
               "aresample=44100,asplit=2[vo][key]")
    flt.append("[0:a]aresample=44100,volume=-9dB[m];[m][key]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=280[duck]")
    flt.append("[duck][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.8:level=false[a]")
    tmp = folder / "reel.voice.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(timing["seconds"]), "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(folder / "reel.mp4")
    print(folder / "reel.mp4", "voice added")


if __name__ == "__main__":
    main()
