# 好きなものの景色（data/scenes.json・parts.json）の点検と下見
#   python tools/scene_check.py            … 重複・欠け・モチーフ数を点検
#   python tools/scene_check.py 名前 出力.html … その人の絵をHTMLに書き出す（ブラウザやヘッドレスChromeで見る）
import json,os,re,sys,collections
sys.stdout.reconfigure(encoding="utf-8")
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","data")
L=lambda f:json.load(open(os.path.join(D,f),encoding="utf-8"))
sc,pt,pr=L("scenes.json"),L("parts.json"),L("profiles.json")
want=lambda n:round(min(34,3+n*.6)) if n<34 else round(min(36,23+(n-34)*.55))
c=collections.Counter(x[0] for s in sc.values() for x in s["layers"] if isinstance(x,list));ng=0
for k,v in c.items():
    if v>1:print("NG 2回以上使われている部品:",k);ng=1
    if k not in pt:print("NG parts.jsonにない部品:",k);ng=1
for n in pr:
    if n not in sc:print("絵がまだない人:",n);continue
    q=sum(isinstance(x,list) for x in sc[n]["layers"]);print(n,"回答",sc[n]["n"],"モチーフ",q,"目安",want(sc[n]["n"]))
for k,v in pt.items():
    if re.search(r"<(script|image|a|foreignObject)|on\w+=|href",v):print("NG 使えない要素:",k);ng=1
if len(sys.argv)>2:
    s=sc[sys.argv[1]]["layers"]
    g="".join(x if isinstance(x,str) else f'<g transform="translate({x[1]} {x[2]}) scale({x[3]})">{pt[x[0]]}</g>' for x in s)
    open(sys.argv[2],"w",encoding="utf-8").write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="900" height="640" viewBox="0 0 900 640" stroke-linejoin="round">{g}</svg>')
print("NGあり" if ng else "OK");sys.exit(ng)
