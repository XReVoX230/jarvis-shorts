# Görüntü-dil modeli testi: iki basit resim gönderir, ham cevabı yazar
import base64, io, json, os, requests
from PIL import Image, ImageDraw
def img(color, text):
    im = Image.new("RGB", (320, 240), color); d = ImageDraw.Draw(im); d.text((20, 100), text, fill=(255, 255, 255))
    b = io.BytesIO(); im.save(b, "JPEG"); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
for model in ["nvidia/nemotron-3.5-super-vl-120b-a12b"]:
    content = [{"type": "text", "text": 'Two images. Which shows mostly text? Answer ONLY JSON {"usable": [indices of images WITHOUT text]}'},
               {"type": "image_url", "image_url": {"url": img((30, 90, 160), "")}},
               {"type": "image_url", "image_url": {"url": img((10, 10, 10), "COMPANY LOGO SALE 50% OFF")}}]
    r = requests.post("https://integrate.api.nvidia.com/v1/chat/completions", timeout=120,
                      headers={"Authorization": "Bearer " + os.environ["NVIDIA_API_KEY"]},
                      json={"model": model, "messages": [{"role": "system", "content": "/no_think"}, {"role": "user", "content": content}], "max_tokens": 3000, "temperature": 0.1})
    m = r.json()["choices"][0]["message"]; print(model, r.status_code, "CONTENT:", m.get("content"), "| REASON LEN:", len(m.get("reasoning_content") or ""))
