# places_curated.py の検索語を OpenStreetMap(Nominatim) で座標にする。結果は scratch に書き、目で確かめてから places.json に入れる
import json,sys,time,urllib.parse,urllib.request,os
sys.path.insert(0,os.path.dirname(__file__))
from places_curated import E
out=sys.argv[1]
res=[]
for idx,name,theme,q in E:
    url="https://nominatim.openstreetmap.org/search?"+urllib.parse.urlencode({"format":"jsonv2","limit":3,"countrycodes":"jp","accept-language":"ja","q":q})
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"sukinamono-map/1.0"}),timeout=20))
    except Exception as e: r=[]
    res.append({"idx":idx,"name":name,"theme":theme,"q":q,"hits":[{"lat":float(h["lat"]),"lng":float(h["lon"]),"d":h["display_name"],"c":h.get("category",""),"t":h.get("type","")} for h in r]})
    time.sleep(1.1)
json.dump(res,open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=0)
print(sum(1 for x in res if x["hits"]),"/",len(res))
