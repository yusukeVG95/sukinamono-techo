# 「好きなものの景色」を描いて data/art/ と data/art.json に書き出す
#   python -X utf8 tools/art/build.py 名前 [名前…]   … その人だけ描き直す（回答数 n と日時も更新）
#   python -X utf8 tools/art/build.py --all            … 全員
#   python -X utf8 tools/art/build.py --check          … 絵がない人・回答が5以上増えた人・主役の部品の被りを表示（書き込まない）
import json,os,re,sys,time,collections,subprocess
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..');sys.path.insert(0,H)
import ink,g1,g2,y,ry,t
# 名前: (描く関数, ファイル名, 器)
WHO={'やたろー':(y.yataro,'a01','カップ'),'たにこ':(t.taniko,'a02','トランク'),'ryoma0701':(ry.ryoma,'a03','どんぶり'),'まこ':(g1.mako,'a04','花束'),'ゆうな':(g1.yuna,'a05','ランタン'),'ショウコ':(g1.shoko,'a06','湯おけ'),'ねね':(g1.nene,'a07','金魚鉢'),'りえ':(g1.rie,'a08','フライパン'),'なおと':(g1.naoto,'a09','リュック'),'みすたー':(g1.mister,'a10','逆さの傘'),'GON':(g1.gon,'a11','宇宙服のヘルメット'),'のぐち':(g1.noguchi,'a12','往診かばん'),'おなち':(g2.onachi,'a13','冷蔵庫'),'サトウモモカ':(g2.momoka,'a14','駅弁箱'),'たく':(g2.taku,'a15','砂時計'),'りょんりょん':(g2.ryon,'a16','ブーツ'),'あらぽん':(g2.arapon,'a17','地球儀'),'じき':(g2.jiki,'a18','インクびん'),'ねね2':(g2.nene2,'a19','シルクハット'),'さとこも':(g2.satoko,'a20','小さな劇場')}
P=os.path.join(R,'data','art.json');art=json.load(open(P,encoding='utf-8')) if os.path.exists(P) else {}
snap={p['name']:p['n'] for p in json.loads(subprocess.run([sys.executable,os.path.join(R,'tools','snapshot.py')],capture_output=True).stdout.decode('utf-8'))['people']}
prof=json.load(open(os.path.join(R,'data','profiles.json'),encoding='utf-8'))
use=collections.defaultdict(set)
def draw(n):
    ink.Ink.used.clear();WHO[n][0]();[use[k].add(n) for k in ink.Ink.used];return ink.RESULT['svg'],ink.RESULT['c']
if '--check' in sys.argv:
    for n in WHO:draw(n)
    print('絵がない人:',[n for n in prof if n not in WHO] or 'なし')
    print('回答が5以上増えた人:',[(n,art[n]['n'],snap.get(n)) for n in art if snap.get(n,0)-art[n]['n']>=5] or 'なし')
    print('主役の部品の被り:',{k:sorted(v) for k,v in use.items() if len(v)>1} or 'なし');sys.exit()
for n in (WHO if '--all' in sys.argv else sys.argv[1:]):
    svg,c=draw(n);f=WHO[n][1]+'.svg'
    open(os.path.join(R,'data','art',f),'w',encoding='utf-8',newline='\n').write('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="850" viewBox="0 0 1200 850">'+svg+'</svg>')
    art[n]={'f':f,'v':WHO[n][2],'c1':c[0],'c2':c[1],'n':snap.get(n,0),'at':int(time.time()*1000)};print(n,f,len(svg))
open(P,'w',encoding='utf-8',newline='\n').write(json.dumps(art,ensure_ascii=False,indent=1)+'\n')
