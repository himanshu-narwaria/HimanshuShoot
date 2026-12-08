"""Reference breakdown: cuts, shot keyframes, camera motion, grade, tempo.
Usage: python analyze.py   (reads picks in short120.json, writes ana/<idx>.json + ana/<idx>_<shot>.jpg)"""
import json, os, subprocess, sys
import cv2, numpy as np, librosa
from scenedetect import detect, ContentDetector, AdaptiveDetector

PICKS = [79, 111, 97, 104, 88, 13, 32, 64, 65, 94]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "ana"); os.makedirs(OUT, exist_ok=True)
top = json.load(open(os.path.join(HERE, "short120.json"), encoding="utf-8"))


def shots_of(path, fps, nframes):
    sc = detect(path, AdaptiveDetector(adaptive_threshold=3.0, min_scene_len=6))
    cuts = [(s.get_frames(), e.get_frames()) for s, e in sc]
    if not cuts:
        cuts = [(0, nframes)]
    return cuts


def motion(cap, a, b):
    """median global motion over the shot via sparse LK flow on a 360-px proxy"""
    n = b - a
    if n < 3:
        return dict(kind="hold", dx=0, dy=0, zoom=0, rot=0, shake=0)
    idx = np.linspace(a, b - 1, min(n, 16)).astype(int)
    prev = None; dxs, dys, zs, rs = [], [], [], []
    for i in idx:
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(i)); ok, f = cap.read()
        if not ok:
            continue
        h, w = f.shape[:2]; s = 360 / max(h, w)
        g = cv2.cvtColor(cv2.resize(f, (int(w * s), int(h * s))), cv2.COLOR_BGR2GRAY)
        if prev is not None:
            p0 = cv2.goodFeaturesToTrack(prev, 200, 0.01, 8)
            if p0 is not None and len(p0) > 10:
                p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None)
                good = st.ravel() == 1
                if good.sum() > 8:
                    M, _ = cv2.estimateAffinePartial2D(p0[good], p1[good])
                    if M is not None:
                        step = max(1, (idx[1] - idx[0]))
                        dxs.append(M[0, 2] / step / g.shape[1] * 100)  # % of width per frame
                        dys.append(M[1, 2] / step / g.shape[0] * 100)
                        sc = np.hypot(M[0, 0], M[1, 0]); zs.append((sc - 1) / step * 100)
                        rs.append(np.degrees(np.arctan2(M[1, 0], M[0, 0])) / step)
        prev = g
    if not dxs:
        return dict(kind="hold", dx=0, dy=0, zoom=0, rot=0, shake=0)
    dx, dy, z, r = map(lambda v: float(np.median(v)), (dxs, dys, zs, rs))
    shake = float(np.std(dxs) + np.std(dys))
    kinds = []
    if abs(z) > 0.08: kinds.append("push-in" if z > 0 else "pull-out")
    if abs(dx) > 0.15: kinds.append("pan/truck " + ("L" if dx > 0 else "R"))
    if abs(dy) > 0.15: kinds.append("tilt/ped " + ("up" if dy > 0 else "down"))
    if abs(r) > 0.08: kinds.append("roll")
    if not kinds: kinds.append("locked/slow")
    if shake > 0.35: kinds.append("handheld")
    return dict(kind=", ".join(kinds), dx=round(dx, 3), dy=round(dy, 3), zoom=round(z, 3), rot=round(r, 3), shake=round(shake, 3))


def grade(cap, a, b):
    cap.set(cv2.CAP_PROP_POS_FRAMES, (a + b) // 2); ok, f = cap.read()
    if not ok:
        return {}, None
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
    L = lab[..., 0] / 2.55
    return dict(luma=round(float(L.mean()), 1), contrast=round(float(L.std()), 1),
                black=round(float(np.percentile(L, 2)), 1), white=round(float(np.percentile(L, 98)), 1),
                sat=round(float(hsv[..., 1].mean() / 2.55), 1),
                warm=round(float(lab[..., 2].mean() - 128), 1),  # +yellow / -blue
                tint=round(float(lab[..., 1].mean() - 128), 1)), f


def tempo(path):
    wav = os.path.join(OUT, "_a.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "22050", wav], check=False)
    if not os.path.exists(wav):
        return {}
    y, sr = librosa.load(wav, sr=22050)
    os.remove(wav)
    if len(y) < sr:
        return {}
    bpm, beats = librosa.beat.beat_track(y=y, sr=sr)
    bt = librosa.frames_to_time(beats, sr=sr)
    on = librosa.onset.onset_strength(y=y, sr=sr)
    peaks = librosa.util.peak_pick(on, pre_max=8, post_max=8, pre_avg=20, post_avg=20, delta=np.percentile(on, 90) * 0.5, wait=10)
    pt = librosa.frames_to_time(peaks, sr=sr)
    strong = sorted(pt, key=lambda t: -on[librosa.time_to_frames(t, sr=sr)])[:8]
    rms = librosa.feature.rms(y=y)[0]
    drop = float(librosa.frames_to_time(int(np.argmax(np.diff(np.convolve(rms, np.ones(20) / 20, "same")))), sr=sr))
    return dict(bpm=round(float(np.atleast_1d(bpm)[0]), 1), beats=[round(float(t), 2) for t in bt],
                hits=sorted(round(float(t), 2) for t in strong), energy_jump=round(drop, 2))


for i in PICKS:
    r = top[i]; p = r["file"]
    cap = cv2.VideoCapture(p)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30; nf = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cuts = shots_of(p, fps, nf)
    shots = []
    for k, (a, b) in enumerate(cuts):
        g, f = grade(cap, a, b)
        m = motion(cap, a, b)
        if f is not None:
            h, w = f.shape[:2]; s = 240 / w
            cv2.imwrite(os.path.join(OUT, f"{i}_{k:02d}.jpg"), cv2.resize(f, (240, int(h * s))), [cv2.IMWRITE_JPEG_QUALITY, 82])
        shots.append(dict(n=k, t0=round(a / fps, 2), t1=round(b / fps, 2), dur=round((b - a) / fps, 2), motion=m, grade=g))
    cap.release()
    au = tempo(p)
    d = dict(idx=i, code=r["code"], who=r["who"], fps=round(fps, 2), frames=nf, w=r["w"], h=r["h"], dur=r["dur"],
             n_shots=len(shots), asl=round(r["dur"] / max(1, len(shots)), 2), shots=shots, audio=au)
    json.dump(d, open(os.path.join(OUT, f"{i}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"#{i:<3} {r['who'][:16]:16} shots={len(shots):2} ASL={d['asl']:.2f}s bpm={au.get('bpm')} "
          f"moves={[s['motion']['kind'] for s in shots][:6]}", flush=True)
