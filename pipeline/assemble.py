#!/usr/bin/env python3
"""Assemble still50_skeptic_hook01_video_pack1_v1 from AI clips + VO lines.

Usage: python3 -I assemble.py <workdir>
workdir holds clips/V01..V11.mp4, vo/*.mp3, vo/words.json; writes out/ and build/.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
WD = sys.argv[1]
B = os.path.join(WD, "build"); O = os.path.join(WD, "out")
os.makedirs(B, exist_ok=True); os.makedirs(O, exist_ok=True)
FONT_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_M = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
NAME = "still50_skeptic_hook01_video_pack1_v1"

# ---- timeline -------------------------------------------------------------
# (clip, start, end) on the master timeline; clip is time-stretched to fit.
SHOTS = [("V01", 0.0, 5.0), ("V02", 5.0, 10.0), ("V03", 10.0, 15.0), ("V04", 15.0, 20.0),
         ("V05", 20.0, 25.0), ("V06", 25.0, 30.0), ("V07", 30.0, 35.0), ("V08", 35.0, 40.0),
         ("V09", 40.0, 44.2), ("V10", 44.2, 49.2), ("V11", 49.2, 54.8)]
TOTAL = SHOTS[-1][2]
# (vo file, src_in, src_out, place_at)
VO = [("F1", 0.0, None, 0.0), ("M1", 0.0, None, 5.3),
      ("F2", 0.0, 1.24, 7.9), ("F2", 1.24, 5.1, 10.2), ("F2", 5.1, None, 15.2),
      ("M2", 0.0, None, 20.0),
      ("F3", 0.0, 4.45, 28.9), ("F3", 4.45, None, 35.0),
      ("M3", 0.0, None, 36.7),
      ("F4", 0.0, 4.2, 40.0), ("F4", 4.2, 8.75, 44.3), ("F4", 8.75, None, 49.3)]
TAGS = [  # text, start, end, style
    ("ANOTHER ONE?", 6.2, 9.6, "tag"),
    ("...A FEW NIGHTS LATER", 35.0, 38.2, "tag"),
    ("BUY 2, GET 1 FREE", 44.6, TOTAL, "offer"),
]
LABEL = "Dramatization. AI-generated."
CAP_HIGH = [(c, a, b) for c, a, b in SHOTS if c in ("V06", "V09")]  # product close-ups

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)
    return r

def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                      "-of", "csv=p=0", p]).stdout.strip())

# ---- 1. normalise + fit each shot ----------------------------------------
parts = []
for clip, a, b in SHOTS:
    src = os.path.join(WD, "clips", clip + ".mp4")
    need = b - a; have = dur(src)
    factor = need / have  # >1 slows down
    outp = os.path.join(B, clip + ".mp4")
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
          f"setpts={factor:.5f}*PTS,fps={FPS},trim=duration={need:.3f},setpts=PTS-STARTPTS,format=yuv420p")
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-an", "-vf", vf, "-c:v", "libx264",
         "-preset", "medium", "-crf", "18", outp])
    parts.append(outp)
    print(f"{clip}: src {have:.2f}s -> {need:.2f}s (x{factor:.2f})")
with open(os.path.join(B, "concat.txt"), "w") as f:
    f.writelines(f"file '{p}'\n" for p in parts)
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(B, "concat.txt"),
     "-c", "copy", os.path.join(B, "video.mp4")])

# ---- 2. voice track ------------------------------------------------------
inputs, filt, labels = [], [], []
for i, (f, si, so, at) in enumerate(VO):
    inputs += ["-i", os.path.join(WD, "vo", f + ".mp3")]
    trim = f"atrim=start={si}" + (f":end={so}" if so else "")
    filt.append(f"[{i}:a]{trim},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse,"
                f"aresample=48000,adelay={int(at*1000)}:all=1[a{i}]")
    labels.append(f"[a{i}]")
filt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,apad,atrim=end={TOTAL},"
            "loudnorm=I=-14:TP=-1.5:LRA=11[vo]")
run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filt), "-map", "[vo]",
     "-ar", "48000", "-c:a", "pcm_s16le", os.path.join(B, "vo.wav")])

# ---- 3. caption chunks from word timings --------------------------------
words = json.load(open(os.path.join(WD, "vo", "words.json")))
glob = []
NO_CAPTION = {"M1"}  # "Another one?" is already the on-screen tag
for f, si, so, at in VO:
    if f in NO_CAPTION: continue
    for w, s, e in words[f]:
        if s >= si - 0.01 and (so is None or e <= so + 0.01):
            glob.append([w, at + s - si, at + e - si])
phrases, cur = [], []
for w in glob:  # split at sentence punctuation
    cur.append(w)
    if w[0][-1] in ".?!,":
        phrases.append(cur); cur = []
if cur: phrases.append(cur)
chunks = []
for ph in phrases:  # balanced pieces of at most 3 words
    n = len(ph); k = -(-n // 3); base, extra = divmod(n, k); i = 0
    for j in range(k):
        m = base + (1 if j < extra else 0); chunks.append(ph[i:i + m]); i += m
caps = []
for i, c in enumerate(chunks):
    s = c[0][1]; e = c[-1][2] + 0.25
    if i + 1 < len(chunks): e = min(e + 0.35, chunks[i + 1][0][1])
    caps.append((" ".join(w[0] for w in c), s, min(e, TOTAL)))

# ---- 4. overlay PNGs -----------------------------------------------------
def box_png(text, path, font, size, fg, bg, pad=(34, 20), radius=22, maxw=900):
    fnt = ImageFont.truetype(font, size)
    tw = fnt.getlength(text)
    while tw > maxw:
        size -= 2; fnt = ImageFont.truetype(font, size); tw = fnt.getlength(text)
    asc, desc = fnt.getmetrics()
    w, h = int(tw + 2 * pad[0]), int(asc + desc + 2 * pad[1])
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=bg)
    d.text((pad[0], pad[1]), text, font=fnt, fill=fg)
    im.save(path); return w, h

ovs = []  # (png, x, y, start, end)
for i, (t, s, e) in enumerate(caps):
    p = os.path.join(B, f"cap{i:02d}.png")
    w, h = box_png(t, p, FONT_B, 66, (0, 0, 0, 255), (255, 255, 255, 240))
    mid = (s + e) / 2
    y = 0.30 if any(a <= mid < b for _, a, b in CAP_HIGH) else 0.62  # keep product labels clear
    ovs.append((p, (W - w) // 2, int(H * y) - h // 2, s, e))
offer_row = None
for i, (t, s, e, style) in enumerate(TAGS):
    p = os.path.join(B, f"tag{i}.png")
    if style == "offer":
        w, h = box_png(t, p, FONT_B, 62, (255, 255, 255, 255), (20, 40, 220, 245), pad=(30, 22))
        offer_row = (p, w, h, s, e)
        continue
    w, h = box_png(t, p, FONT_B, 70, (255, 255, 255, 255), (15, 15, 15, 225))
    ovs.append((p, (W - w) // 2, int(H * 0.20), s, e))
# price badge: $44  ~~$59~~ (sits on the same row as the offer badge)
oh = offer_row[2]
fnt_big = ImageFont.truetype(FONT_B, 76); fnt_old = ImageFont.truetype(FONT_M, 50)
t1, t2 = "$44", "$59"
w1, w2 = fnt_big.getlength(t1), fnt_old.getlength(t2)
pw, ph = int(w1 + w2 + 26 + 56), oh
im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=22, fill=(255, 255, 255, 240))
a1, d1 = fnt_big.getmetrics(); a2, d2 = fnt_old.getmetrics()
y1 = (ph - (a1 + d1)) // 2; d.text((28, y1), t1, font=fnt_big, fill=(0, 0, 0, 255))
x2 = 28 + w1 + 26; y2 = y1 + a1 - a2
d.text((x2, y2), t2, font=fnt_old, fill=(110, 110, 110, 255))
ly = y2 + int(a2 * 0.62); d.line([(x2 - 4, ly), (x2 + w2 + 4, ly)], fill=(200, 30, 30, 255), width=5)
pp = os.path.join(B, "price.png"); im.save(pp)
op, ow, _, os_, oe = offer_row
gap = 18; x0 = (W - (ow + gap + pw)) // 2; y0 = int(H * 0.145)
ovs.append((op, x0, y0, os_, oe))
ovs.append((pp, x0 + ow + gap, y0, 49.3, TOTAL))
# corner label (whole ad)
fl = ImageFont.truetype(FONT_M, 30)
lw = int(fl.getlength(LABEL)) + 28
im = Image.new("RGBA", (lw, 52), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, lw - 1, 51], radius=12, fill=(0, 0, 0, 120))
d.text((14, 8), LABEL, font=fl, fill=(255, 255, 255, 235))
lp = os.path.join(B, "label.png"); im.save(lp)
ovs.append((lp, 40, 150, 0.0, TOTAL))

# ---- 5. composite --------------------------------------------------------
inp = ["-i", os.path.join(B, "video.mp4"), "-i", os.path.join(B, "vo.wav")]
fc, last = [], "[0:v]"
for k, (p, x, y, s, e) in enumerate(ovs):
    inp += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]
    nxt = f"[v{k}]"
    fc.append(f"{last}[{k+2}:v]overlay={x}:{y}:enable='between(t,{s:.3f},{e:.3f})'{nxt}")
    last = nxt
final = os.path.join(O, NAME + ".mp4")
run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(fc), "-map", last, "-map", "1:a",
     "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{TOTAL}", final])
json.dump({"captions": caps, "shots": SHOTS, "vo": VO}, open(os.path.join(O, NAME + "_recipe.json"), "w"), indent=1)
print("wrote", final, f"{dur(final):.2f}s")
for c in caps: print(f"  {c[1]:6.2f}-{c[2]:6.2f}  {c[0]}")
