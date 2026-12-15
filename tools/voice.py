"""Put a voice-over on a tip Reel.

script.json in the post folder, one entry per scene, in order:
  [{"page_start": 0, "page_end": 2.7, "text": "Your Facebook page is not a website."}, ...]
voice/01.mp3, 02.mp3 ... = the spoken line for each scene (ElevenLabs, see RUNBOOK step 4b).

  python3 tools/voice.py posts/<id> plan    measure the clips -> timing.json (scenes hold until their line is finished)
  python3 tools/motion.py posts/<id> ...    film it (picks up timing.json by itself)
  python3 tools/voice.py posts/<id> mix     lay the voice over reel.mp4; the music dips under the voice
"""
import json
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


def main():
    folder, cmd = Path(sys.argv[1]), sys.argv[2]
    script = json.loads((folder / "script.json").read_text())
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
        print(f"total {t:.1f}s" + ("   TOO LONG: cut words, aim for 20 s or less" if t > 20 else ""))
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
    flt.append("[duck][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89[a]")
    tmp = folder / "reel.voice.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(timing["seconds"]), "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(folder / "reel.mp4")
    print(folder / "reel.mp4", "voice added")


if __name__ == "__main__":
    main()
