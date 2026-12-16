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
SPACE = re.search(r"meteor|asteroid|comet|space|moon|sky|tunguska|eclipse|volcano", json.dumps(spec.get("answer", "")).lower())
SOURCES = ["wikimedia", "archive_org"] + (["nasa"] if SPACE else [])  # openverse rastgele modern fotoğraf getiriyordu; LoC zaman aşımı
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
        if "verify" in lic:
            return False  # "kamu malı / CC olabilir, kontrol et" belirsiz: kullanma
        return bool(re.search(r"publicdomain|prelinger|cc0|creativecommons\.org/licenses/by(-sa)?/", lic))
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
            seen.add(q.lower()); queries.append({"query": q, "kind": "any", "per_source": 5})
if not queries:
    raise SystemExit("arama sorgusu yok")
print(f"arşiv araması: {len(queries)} sorgu, kaynaklar {SOURCES}", flush=True)
res = CorpusBuilder().execute({"corpus_dir": str(CORPUS), "queries": queries, "sources": SOURCES,
                               "filters": {"min_width": 640}, "max_new_clips": int(spec.get("max_clips", 150)), "thumbs_per_video": 4})
if not res.success:
    raise SystemExit("corpus_builder: " + str(res.error))
print("corpus:", {k: v for k, v in (res.data or {}).items() if k in ("added", "skipped", "total", "errors_count")}, flush=True)
errs = (res.data or {}).get("errors") or []
if errs:
    print("kaynak hataları (ilk 5):", errs[:5], flush=True)

search = ClipSearch()
import base64, requests, time

def vl_check(recs):
    """Görüntü-dil modeli (NIM) adayları tek tek değerlendirir; uygun olanların indekslerini döndürür."""
    key = os.environ.get("NVIDIA_API_KEY")
    if not key:
        return list(range(len(recs)))
    content = [{"type": "text", "text": (
        f"These {len(recs)} images are candidates for a documentary about: {spec.get('answer','')} ({spec.get('year','')}, {spec.get('place','')}). "
        "For each image decide if it is USABLE. Usable = clearly related to this event, its place or its era (historical photo, engraving, painting, newspaper page, map, or a landscape/object that fits the story). "
        "NOT usable = company or movie logo, a page or sign that is mostly text, a technical drawing or tool catalogue unrelated to the story, website or app screenshot, chart/infographic, mostly text, modern photo of a recognizable person, modern street or vehicle when the event is historical, gore or dead bodies, unrelated subject. "
        "Answer ONLY with JSON like {\"usable\": [0, 2]} listing the usable image numbers (0-based).")}]
    for r in recs:
        td = CORPUS / (r.get("thumb_dir") or "")
        frames = sorted(td.glob("*.jpg")) if td.exists() else []
        if not frames:
            content.append({"type": "text", "text": "(missing image)"}); continue
        from PIL import Image
        im = Image.open(frames[len(frames) // 2]).convert("RGB"); im.thumbnail((448, 448))
        bio = WORK / "vl.jpg"; im.save(bio, quality=80)
        content.append({"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(bio.read_bytes()).decode()}})
    model = os.environ.get("VL_MODEL", "nvidia/nemotron-3.5-super-vl-120b-a12b")
    for attempt in range(4):
        try:
            resp = requests.post("https://integrate.api.nvidia.com/v1/chat/completions", timeout=120,
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
                                 json={"model": model, "messages": [{"role": "system", "content": "/no_think"}, {"role": "user", "content": content}], "max_tokens": 3000, "temperature": 0.1})
            if resp.status_code == 429:
                time.sleep(8 * (attempt + 1)); continue
            resp.raise_for_status()
            msg = resp.json()["choices"][0]["message"]
            txt = (msg.get("content") or "") or (msg.get("reasoning_content") or "")[-1500:]  # model önce düşünüyor; cevap yoksa düşüncenin sonundaki JSON
            ms = re.findall(r"\{[^{}]*usable[^{}]*\}", txt, re.S)
            m = re.search(r".*", ms[-1]) if ms else None
            if not ms:
                print("  görsel kontrol cevabı anlaşılamadı:", txt[-200:].replace("\n", " "), flush=True)
            ids = json.loads(m.group(0)).get("usable", []) if m else []
            return [int(i) for i in ids if str(i).isdigit() and int(i) < len(recs)]
        except Exception as e:
            print("  görsel kontrol hatası:", str(e)[:160], flush=True); time.sleep(5)
    return []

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


# 1) aday havuzu: olayın adı + tüm sorgular için en benzer görüntüler
pool, pool_ids = [], set()
for qt in [spec.get("answer", "")] + [q["query"] for q in queries]:
    if not qt:
        continue
    r = search.execute({"operation": "rank_for_slot", "corpus_dir": str(CORPUS), "query_text": qt, "k": 12})
    for cand in ((r.data or {}).get("results") or []) if r.success else []:
        rec = cand["record"]
        if rec["clip_id"] in pool_ids or not license_ok(rec) or not (CORPUS / rec["local_path"]).exists():
            continue
        pool_ids.add(rec["clip_id"]); pool.append(rec)
pool = pool[:100]
# 2) görüntü-dil modeli onayı (4'erli gruplar)
approved = []
for k in range(0, len(pool), 4):
    grp = pool[k:k + 4]
    for j in vl_check(grp):
        approved.append(grp[j])
print(f"aday {len(pool)} -> onaylı {len(approved)} görüntü", flush=True)
if len(approved) < 3:
    raise SystemExit(f"yeterli uygun görüntü yok ({len(approved)}); bu bölüm 3D ile yapılmalı")
ok_ids = {r["clip_id"] for r in approved}

# 3) her sahneye onaylı havuzdan en uygun görüntü (son 2 sahnede kullanılanı tekrar etme; havuz küçükse tekrar serbest)
used, credits, parts, recent = {}, {}, [], []
for i, b in enumerate(beats):
    text = " ".join((b.get("q") or [])[:2] + [b.get("line", "")])
    r = search.execute({"operation": "rank_for_slot", "corpus_dir": str(CORPUS), "query_text": text, "k": 60})
    ranked = [c["record"] for c in ((r.data or {}).get("results") or []) if c["record"]["clip_id"] in ok_ids] if r.success else []
    ranked += [x for x in approved if x not in ranked]
    ranked.sort(key=lambda x: used.get(x["clip_id"], 0))  # az kullanılan önce, benzerlik sırası korunur (stabil sıralama)
    pick = next((x for x in ranked if x["clip_id"] not in recent), ranked[0])
    used[pick["clip_id"]] = used.get(pick["clip_id"], 0) + 1
    recent = (recent + [pick["clip_id"]])[-min(4, max(1, len(approved) - 1)):]
    credits[pick["clip_id"]] = {k: pick.get(k, "") for k in ("source", "source_url", "creator", "license")}
    parts.append(make_part(pick, float(b["dur"]), i))
    print(f"  sahne {i:02d} ({b['dur']:.1f} sn) <- {pick['source']}: {pick['source_url']}", flush=True)

lst = WORK / "list.txt"
lst.write_text("\n".join(f"file '{p}'" for p in parts))
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(Path(out_mp4).resolve())])
json.dump(list(credits.values()), open(credits_path, "w"), indent=1)
print(f"arşiv videosu hazır: {len(parts)} sahne, {len(credits)} farklı kaynak", flush=True)
