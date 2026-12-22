from pen import *
from ink import RESULT
def yataro():
    p=Pen("#8fcfcb","#a5324a",7);L=p.L;q=p.q
    # 太陽・雲
    p.C(884,190,64,p.c2,0);p.at(330,214,1.05,p.cloud);p.at(770,96,.62,p.cloud)
    # 積まれた本（カップの台）
    def book(x,y,w,h,f,lines=0):
        L(f"M{x} {y}h{w}q8 {h/2:.0f} 0 {h}h-{w}q-12-{h/2:.0f} 0-{h}z",1.8,f);L(f"M{x+w-2} {y+4}h-{w*.9:.0f}M{x+w} {y+h-4}h-{w*.9:.0f}M{x+w+2} {y+h/2:.0f}h-{w*.9:.0f}",.8) if lines else L(f"M{x+34} {y}v{h}M{x+44} {y}v{h}M{x+w-40} {y}v{h}",1.2,c=PP if f==K else K)
    p.ground(330,960,838);book(326,802,560,30,p.c1);book(380,774,470,28,PP,1)
    # カップ
    CX,RY=600,560
    p.E(CX,RY,254,52,PP,2.4)
    p.o.append(f'<ellipse cx="{CX+6}" cy="{RY+5}" rx="240" ry="44" fill="{p.c1}" opacity=".8"/>')
    p.ripples(CX,RY+4,232,42,46,.3)
    # 島：下の段
    def on(cx,cy,rx,ry,u,v):return cx+rx*u,cy+ry*v
    T1=(604,478,206,38);p.tier(*T1,64,.93)
    L("M424 548q90 40 180 38t176-40",1.1)
    # うしろの物から
    for u,v,h in((-.74,-.5,46),(-.55,-.62,52),(.62,-.6,48),(.8,-.4,42)):p.at(*on(*T1,u,v),1,p.round_tree,h)
    T2=(634,388,152,30);
    p.rail(414,794,488,24);p.at(500,518,.98,p.tram,2,r=2.5)
    p.tier(*T2,62,.94)
    p.at(470,482,.86,p.bookshop);p.at(752,484,.92,p.dome)
    p.at(424,488,1,p.round_tree,38,PP,4);p.at(668,504,1,p.lamp);p.at(790,492,1,p.round_tree,34,PP,3)
    # 段をつなぐ石段と滝
    p.F("M690 418q10 4 20 0l4 66q-14 6-28 1z",p.c1);p.E(705,490,30,8,p.c1,1.2);L("M690 418q-2 34-4 66M710 418q2 34 4 65M697 424v26M703 432v34M699 460v18",1.1)
    T3=(584,302,114,21)
    for u,v,w,h,f in((-.86,-.2,26,26,None),(.42,-.7,26,24,p.c2),(.64,-.55,24,32,None),(.86,-.3,24,24,K)):p.at(*on(*T2,u,v),1,p.house,w,h,f,1)
    p.tier(*T3,64,.94)
    p.at(505,404,.92,p.towers);p.at(566,412,1,p.house,28,22,None,1);p.at(612,414,1,p.tent);p.at(668,412,1,p.house,30,28,p.c2,1);p.at(728,408,1,p.house,24,22,None,0);p.at(757,400,1,p.round_tree,36,PP,5);p.at(640,416,.62,p.cat)
    # 上の段：森・湯けむり・シカ・大きな木
    for u,v,h,d in((-.85,-.2,42,0),(-.68,-.55,50,1),(-.5,-.7,46,0),(-.3,-.8,40,0),(.86,-.1,38,1),(.72,-.4,44,0)):p.at(*on(*T3,u,v),1,p.fir,h,d)
    p.at(622,302,.84,p.big_tree);
    p.E(540,312,26,7,p.c1,1.3);p.at(530,306,.8,p.steam);p.at(552,304,.7,p.steam);[p.at(x,y,.32,p.rock) for x,y in((514,316),(566,318),(538,322))]
    p.at(562,268,.255,p.deer,p.c2);p.at(668,314,1,p.fir,30,0);p.at(684,308,1,p.fir,26,1)
    p.at(596,318,.8,p.grass);p.at(646,320,.8,p.grass)
    # 港の船・タコ・手前の水
    p.at(424,574,1.0,p.sail,p.c2);p.at(764,578,1.12,p.sail);p.at(690,592,.66,p.sail,p.c1);p.at(384,556,.6,p.sail)
    L("M548 596q-2-20 14-20t14 20q-3 5-7 0-3 5-7 0-4 5-7 0-4 4-7 0z",1.3,p.c2);p.C(557,586,1.6,K,0);p.C(567,586,1.6,K,0)
    L("M470 596q8-8 16 0M620 600q8-8 16 0",1)
    # カップの手前の面
    body=f"M346 {RY}A254 52 0 0 0 854 {RY}Q850 700 706 762H494Q350 700 346 {RY}z"
    L(body,3,PP);L(f"M352 {RY+13}A250 52 0 0 0 848 {RY+13}",1.1)
    L("M846 604Q962 566 962 652T790 722",3);L("M842 626Q932 596 934 654T806 706",2)
    p.H(704,748,838,668,44,54,-1.85,.85);p.H(640,756,716,744,24,34,-1.9,.8);p.H(792,712,840,650,18,34,-1.8,.8)
    L("M494 762q-6 8 2 12h208q8-4 2-12",2.2,PP)
    # カップの絵付け：オリーブの枝と、灯りのランタン
    L("M424 672Q500 700 588 668Q640 650 676 662",1.8,c=p.c2)
    for i in range(13):
        x=436+i*18.5;y=672+16*math.sin(i*.52+.3)*(1 if i<8 else .4);p.o.append(f'<path d="M0 0Q15-9 32 0Q15 9 0 0z" transform="translate({x:.0f} {y:.0f}) rotate({(-58 if i%2 else 52)+q.randint(-8,8)})" fill="{p.c2 if i%3 else p.c1}" stroke="{K}" stroke-width="1"/>')
    # カニ（本にとまる）・スプーン・レモン・栗・ミモザ
    p.at(404,772,.95,p.crab)
    def lemon(x,y,r):p.o.append(f'<path d="M-34 0q2-26 32-26t32 24q10 2 4 8q-8 22-36 22t-32-28z" transform="translate({x} {y}) rotate({r})" fill="{PP}" stroke="{K}" stroke-width="1.900"/>')
    lemon(980,808,-14);p.H(984,824,1010,806,9,9,-.9,.8);p.C(1056,812,24,PP,1.9);p.C(1056,812,19,p.c1,1);[L(f"M1056 812L{1056+19*math.cos(a):.0f} {812+19*math.sin(a):.0f}",1.1) for a in[i*math.pi/4 for i in range(8)]]
    L("M60 806Q150 776 268 690M120 788Q126 740 104 700M172 764Q196 720 188 676M214 734Q246 728 268 742",1.8)
    for cx,cy,n,sp in((102,690,22,19),(188,664,24,21),(272,680,22,18),(280,744,12,12),(148,742,9,12)):
        for _ in range(n):p.C(q.gauss(cx,sp*.6),q.gauss(cy,sp*.58),q.uniform(3.6,7),q.choice([PP,PP,p.c2,p.c1]),1.2)
    for x,y,a in((88,796,46),(134,782,-72),(176,760,34),(226,722,-84),(150,776,40)):p.o.append(f'<path d="M0 0Q18-9 42 0Q18 9 0 0zM0 0h34" transform="translate({x} {y}) rotate({a})" fill="{PP}" stroke="{K}" stroke-width="1.300"/>')
    # 青い鳥（オオルリ）と羽根
    p.at(980,330,1.12,p.bird,r=-10);p.at(1050,176,1,p.gulls);p.at(236,330,.8,p.gulls)
    p.at(640,512,.62,p.quokka);p.at(764,773,1.05,p.ball);p.at(884,774,.72,p.candle) if 0 else p.at(822,774,.8,p.candle);p.at(1120,832,.95,p.globe);p.at(286,834,.95,p.chestnut);p.at(252,838,.85,p.chestnut)
    RESULT['svg']=p.svg();RESULT['c']=(p.c1,p.c2)
