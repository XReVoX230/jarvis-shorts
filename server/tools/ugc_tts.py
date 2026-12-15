# Seslendirme + kelime zamanlamaları (altyazı için)
# Kullanım: python3 ugc_tts.py <voice> <rate> <text_file> <out.mp3> <out.json>
import asyncio, json, sys
import edge_tts

async def main(voice, rate, text_file, out_mp3, out_json):
    text = open(text_file, encoding='utf-8').read().strip()
    com = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary')
    words = []
    with open(out_mp3, 'wb') as f:
        async for ch in com.stream():
            if ch['type'] == 'audio':
                f.write(ch['data'])
            elif ch['type'] == 'WordBoundary':
                words.append({'t': ch['offset'] / 1e7, 'd': ch['duration'] / 1e7, 'w': ch['text']})
    json.dump(words, open(out_json, 'w'))

asyncio.run(main(*sys.argv[1:6]))
