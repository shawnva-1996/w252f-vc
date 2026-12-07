import os, urllib.request
import re; ks=[("key%d"%i,v) for i,v in enumerate(x for x in re.split(r"[,\s]+",os.environ.get("GEMINI_API_KEYS","")) if x)]
for k,v in sorted(ks):
    r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models?pageSize=1",headers={"x-goog-api-key":v})
    try: c=urllib.request.urlopen(r,timeout=15).status
    except Exception as e: c=getattr(e,'code',type(e).__name__)
    print(k,"len",len(v),"http",c)
