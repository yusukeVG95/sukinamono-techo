# geocode結果(複数可) + 手入力座標 → data/places.json
import json,sys,os
sys.path.insert(0,os.path.dirname(__file__))
src=json.load(open(sys.argv[1],encoding="utf-8"))
geos=[json.load(open(p,encoding="utf-8")) for p in sys.argv[2:]]
manual=json.load(open(os.path.join(os.path.dirname(__file__),"places_manual.json"),encoding="utf-8"))
BAD={"黒（目黒）","らーめん一信","一刻","三又温泉","パンびより"}
REN={"まつうらゆうすけ":"やたろー"}
out={}
for g in geos:
    for x in g:
        if x["name"] in BAD or not x["hits"]: continue
        h=x["hits"][0]
        if not(20<h["lat"]<46 and 122<h["lng"]<154): continue
        who=[]
        for i in x["idx"]:
            for w in src[i]["who"]:
                w=REN.get(w,w)
                if w not in who: who.append(w)
        out[x["name"]]={"name":x["name"],"theme":x["theme"],"who":who,"lat":round(h["lat"],5),"lng":round(h["lng"],5),"q":x["q"]}
for m in manual:
    out[m["name"]]=m
json.dump(sorted(out.values(),key=lambda p:(p["theme"],p["name"])),open("data/places.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
print(len(out))
