import json,subprocess,sys
tag=sys.argv[1]; r=json.loads(subprocess.check_output(['gh','api',f'repos/XReVoX230/jarvis-shorts/releases/tags/{tag}']))
for a in r['assets']: open(a['name'],'wb').write(subprocess.check_output(['gh','api','-H','Accept: application/octet-stream',f"repos/XReVoX230/jarvis-shorts/releases/assets/{a['id']}"]))
J=json.load(open('durs.json')); d=J['durs']; G=J.get('gaps') or []; t=0.2; S=[]
for i,x in enumerate(d): S.append(round(t,3)); t+=x+0.18+(G[i] if i<len(G) else 0)
json.dump({"starts":S,"end":round(t+0.25,3)},open('timing.json','w')); print('END',int((t+0.25)*30))
W=json.load(open('words.json'))['words']
for i,b in enumerate(W): print(i,int(S[i]*30)+1,[(w['w'],int(round((S[i]+w['s'])*30))+1) for w in b])
