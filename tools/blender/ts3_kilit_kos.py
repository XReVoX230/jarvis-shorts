import traceback
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"; import sys
for S in sys.argv[sys.argv.index("--")+1]:
    try: exec(compile(open(B+"ts3_kilit_kart.py", encoding="utf-8").read(), "kart", "exec"), {'__name__': 'x', 'SET': S})
    except Exception: print("SETERR", S, traceback.format_exc()[-1500:], flush=True)
print("ALLDONE", flush=True)
