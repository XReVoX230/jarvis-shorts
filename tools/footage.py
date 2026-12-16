#!/usr/bin/env python3
"""Arşiv görüntüsüyle uzun video bölümü (belgesel modu).

OpenMontage'ın (AGPL-3.0, github.com/OpenMontageInc/OpenMontage) corpus_builder + clip_search
araçlarını AYRI bir klasörden çalıştırır; kodu bu depoya kopyalanmaz. Kaynaklar sadece anahtarsız,
özgür lisanslı arşivler: Archive.org, Wikimedia Commons, Library of Congress, NASA, Openverse.

Kullanım: python3 tools/footage.py <spec.json> <raw.mp4> <credits.json>
spec.json: {beats:[{line, card, dur, q:[...], kind}], year, rank, answer, om_dir}
Çıktı: 1920x1080 sessiz video (sahne başına bir klip/fotoğraf), kullanılan her dosyanın künyesi.
"""
import json, os, re, subprocess, sys, random
from pathlib import Path

spec_path, out_mp4, credits_path = [str(Path(x).resolve()) for x in sys.argv[1:4]]
spec = json.load(open(spec_path))
OM = Path(spec.get("om_dir") or os.environ.get("OM_DIR", "/tmp/om")).resolve()
sys.path.insert(0, str(OM))
os.chdir(OM)
from tools.video.corpus_builder import CorpusBuilder  # noqa: E402
from tools.video.clip_search import ClipSearch  # noqa: E402

WORK = Path(out_mp4).parent / "footage_work"
WORK.mkdir(parents=True, exist_ok=True)
CORPUS = WORK / "corpus"
SOURCES = ["archive_org", "wikimedia", "nasa", "openverse"]  # loc (Library of Congress) sık zaman aşımına düşüyor
W, H, FPS = 1920, 1080, 30

# Sadece serbest lisanslar: kamu malı, CC0, CC BY, CC BY-SA, NASA, LoC "no known restrictions"
def license_ok(rec):
    lic = (rec.get("license") or "").lower()
    src = rec.get("source", "")
    if re.search(r"\bnc\b|non-?commercial|\bnd\b|no-?deriv|all rights reserved|copyright", lic):
        return False
    if src == "nasa":
        return True
    if src == "loc":
        return ("no known" in lic) or ("public domain" in lic) or lic == ""
    if src == "archive_org":
        return bool(re.search(r"publicdomain|public domain|prelinger|cc0|/by/|/by-sa/|creativecommons\.org/licenses/by", lic))
    return bool(re.search(r"public domain|\bpd\b|pd-|cc0|cc[- ]by(?![- ]nc)(?![- ]nd)|cc-by-sa|cc by-sa", lic))

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(" ".join(cmd[:3]) + ": " + r.stderr[-400:])

beats = spec["beats"]
queries, seen = [], set()
for b in beats:
    for q in (b.get("q") or [])[:2]:
        q = q.strip()
        if q and q.lower() not in seen:
            seen.add(q.lower()); queries.append({"query": q, "kind": "any", "per_source": 3})
if not queries:
    raise SystemExit("arama sorgusu yok")
print(f"arşiv araması: {len(queries)} sorgu, kaynaklar {SOURCES}", flush=True)
res = CorpusBuilder().execute({"corpus_dir": str(CORPUS), "queries": queries, "sources": SOURCES,
                               "filters": {"min_width": 640}, "max_new_clips": int(spec.get("max_clips", 90)), "thumbs_per_video": 4})
if not res.success:
    raise SystemExit("corpus_builder: " + str(res.error))
print("corpus:", {k: v for k, v in (res.data or {}).items() if k in ("added", "skipped", "total", "errors_count")}, flush=True)
errs = (res.data or {}).get("errors") or []
if errs:
    print("kaynak hataları (ilk 5):", errs[:5], flush=True)

search = ClipSearch()
used, credits, parts = set(), {}, []
GRADE = "eq=contrast=1.08:saturation=0.85:gamma=0.97,vignette=PI/5,noise=alls=6:allf=t"

def make_part(rec, dur, idx):
    src = CORPUS / rec["local_path"]
    out = WORK / f"p{idx:03d}.mp4"
    fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"
    is_img = rec.get("kind") == "image" or src.suffix.lower() in (".jpg", ".jpeg", ".png", ".gif", ".tif", ".tiff", ".webp", ".bmp")
    if is_img:
        # her biçimi düz PNG'ye çevir (tif/gif/webp ffmpeg'de sorun çıkarmasın)
        from PIL import Image
        png = WORK / f"img{idx:03d}.png"
        im = Image.open(src); im.seek(0); im.convert("RGB").save(png)
        src = png
        # yavaş yakınlaştırma (Ken Burns), yön sahneye göre değişir
        z0, z1 = (1.0, 1.12) if idx % 2 == 0 else (1.12, 1.0)
        n = int(dur * FPS) + 1
        zexpr = f"{z0}+({z1}-{z0})*on/{n}"
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2", "-loop", "1", "-i", str(src), "-t", f"{dur:.3f}",
             "-vf", f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},zoompan=z='{zexpr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},{GRADE},format=yuv420p",
             "-r", str(FPS), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out)])
    else:
        length = float(rec.get("duration") or 0)
        start = max(0.0, (length - dur) / 2) if length > dur + 1 else 0.0
        loop = ["-stream_loop", "-1"] if length and length < dur else []
        run(["ffmpeg", "-y", "-loglevel", "error", *loop, "-ss", f"{start:.2f}", "-i", str(src), "-t", f"{dur:.3f}",
             "-vf", f"{fit},fps={FPS},{GRADE},format=yuv420p", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out)])
    return out

prev = None
for i, b in enumerate(beats):
    text = " ".join((b.get("q") or [])[:2]) or b.get("line", "")
    pick = None
    r = search.execute({"operation": "rank_for_slot", "corpus_dir": str(CORPUS), "query_text": text, "k": 25,
                        "exclude_ids": sorted(used)})
    for cand in ((r.data or {}).get("results") or []) if r.success else []:
        rec = cand["record"]
        if license_ok(rec) and (CORPUS / rec["local_path"]).exists():
            pick = rec; break
    if pick is None and prev is not None:
        pick = prev  # bulunamazsa önceki görüntü devam eder (farklı kısmından)
    if pick is None:
        raise SystemExit(f"sahne {i} için uygun lisanslı görüntü bulunamadı: {text}")
    used.add(pick["clip_id"]); prev = pick
    credits[pick["clip_id"]] = {k: pick.get(k, "") for k in ("source", "source_url", "creator", "license")}
    parts.append(make_part(pick, float(b["dur"]), i))
    print(f"  sahne {i:02d} ({b['dur']:.1f} sn) <- {pick['source']}: {pick['source_url']}", flush=True)

lst = WORK / "list.txt"
lst.write_text("\n".join(f"file '{p}'" for p in parts))
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(Path(out_mp4).resolve())])
json.dump(list(credits.values()), open(credits_path, "w"), indent=1)
print(f"arşiv videosu hazır: {len(parts)} sahne, {len(credits)} farklı kaynak", flush=True)
