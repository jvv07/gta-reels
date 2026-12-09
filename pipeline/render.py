#!/usr/bin/env python3
"""Render 9:16 Reels from the source video.

Usage: python3 render.py SOURCE.mp4 ANALYSIS_DIR CLIPS.json OUT_DIR [clip_id ...]

Layout (1080x1920): blurred zoomed background, foreground TV frame zoomed 1.15x and reframed,
hook text on top, word-timed captions below. Visual transformation is deliberate:
Instagram Content Protection matches near-identical uploads.
"""
import glob, json, os, re, subprocess, sys

W, H = 1080, 1920
FG_W = 1242                       # 1.15x zoom of the 16:9 frame, cropped back to 1080 wide
FG_H = int(FG_W * 9 / 16) // 2 * 2
FG_Y = 560
FONT_DIR = "/usr/share/fonts/truetype/google-fonts/ofl"


def load(analysis):
    segs = [s for f in sorted(glob.glob(f"{analysis}/transcript_*.json")) for s in json.load(open(f))]
    cuts = sorted(c for f in glob.glob(f"{analysis}/scenes_*.json") for c in json.load(open(f)))
    return segs, cuts


def snap(clip, segs, cuts):
    inside = [s for s in segs if s["start"] >= clip["start"] - 1.0 and s["start"] < clip["end"]]
    first, last = inside[0], inside[-1]
    near = [c for c in cuts if first["start"] - 1.2 <= c <= first["start"] + 0.1]
    start = max(near) if near else max(first["start"] - 0.3, 0)
    end = last["end"] + 0.6
    words = [w for s in inside for w in s["words"] if w[0] >= start - 0.05 and w[1] <= end + 0.05]
    return start, end, words


def ts(t):
    t = max(t, 0)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def ass(hook, words, start, end):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Anton,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,7,0,8,70,70,230,1
Style: Cap,Archivo Black,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,6,2,2,60,60,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = [f"Dialogue: 0,{ts(0)},{ts(end - start)},Hook,,0,0,0,,{hook.upper()}"]
    # group words into chunks of max 3 words, breaking after punctuation
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or re.search(r"[.,!?]$", w[2].strip()):
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    for ci, ch in enumerate(chunks):
        nxt = chunks[ci + 1][0][0] if ci + 1 < len(chunks) else ch[-1][1] + 0.4
        for wi, w in enumerate(ch):
            a = w[0] - start
            b = (ch[wi + 1][0] if wi + 1 < len(ch) else min(nxt, ch[-1][1] + 0.6)) - start
            txt = " ".join(("{\\c&H00E5FF&}" + x[2].strip().upper() + "{\\c&HFFFFFF&}") if j == wi
                           else x[2].strip().upper() for j, x in enumerate(ch))
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{txt}")
    return head + "\n".join(ev) + "\n"


def render(src, clip, segs, cuts, out_dir):
    start, end, words = snap(clip, segs, cuts)
    os.makedirs(out_dir, exist_ok=True)
    sub = f"{out_dir}/{clip['id']}.ass"
    open(sub, "w").write(ass(clip["hook"], words, start, end))
    vf = (f"[0:v]fps=30,split=2[a][b];"
          f"[a]scale=-2:{H},crop={W}:{H},boxblur=28:2,eq=brightness=-0.18[bg];"
          f"[b]scale={FG_W}:{FG_H},crop={W}:{FG_H}[fg];"
          f"[bg][fg]overlay=0:{FG_Y},subtitles={sub}:fontsdir={FONT_DIR}[v]")
    out = f"{out_dir}/{clip['id']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.2f}", "-t", f"{end - start:.2f}", "-i", src,
                    "-filter_complex", vf, "-map", "[v]", "-map", "0:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                    "-movflags", "+faststart", out], check=True)
    return {"id": clip["id"], "start": round(start, 2), "end": round(end, 2), "len": round(end - start, 1)}


if __name__ == "__main__":
    src, analysis, clips_path, out_dir = sys.argv[1:5]
    only = set(sys.argv[5:])
    segs, cuts = load(analysis)
    for c in json.load(open(clips_path)):
        if only and c["id"] not in only:
            continue
        print(json.dumps(render(src, c, segs, cuts, out_dir)), flush=True)
