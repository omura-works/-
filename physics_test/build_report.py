import re
t=open('/home/user/-/physics_test/test.html').read()
svgs=re.findall(r'<svg.*?</svg>',t,re.S)
src=open('/home/user/-/physics_test/report_src.html').read()
vecsvg=re.findall(r'<svg.*?</svg>',src,re.S)
q2svg,q3svg=vecsvg[0],vecsvg[1]

def crop(svg,x,y,w,h,mmw):
    s=re.sub(r'viewBox="[^"]*"',f'viewBox="{x} {y} {w} {h}"',svg,count=1)
    s=re.sub(r'width="[\d.]+mm" height="[\d.]+mm"',f'width="{mmw}mm" height="{mmw*h/w:.1f}mm"',s,count=1)
    return s
F=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
V=lambda x:f'<span class="vec">{x}</span>'

Q4=[crop(svgs[0],0,0,460,310,58),crop(svgs[0],460,0,460,300,58),crop(svgs[0],0,320,460,340,58),crop(svgs[0],455,300,465,360,58)]
Q5=[crop(svgs[1],0,0,400,350,50),crop(svgs[1],525,0,395,300,46),crop(svgs[1],0,370,460,330,56),crop(svgs[1],460,360,460,330,56)]
Q6=[crop(svgs[2],0,0,400,200,58),crop(svgs[2],400,0,520,200,58),crop(svgs[2],0,270,460,350,52),crop(svgs[2],455,270,465,350,52)]
Q2=[crop(q2svg,0,0,500,340,42),crop(q2svg,550,0,545,340,44),crop(q2svg,1100,0,400,340,36)]
Q3=crop(q3svg,40,0,880,500,62)

def item(no,prob,eqs,ans,fig=''):
    e=''.join(f'<div class="eq"><span class="k">{"式" if i==0 else ""}</span>{x}</div>' for i,x in enumerate(eqs))
    a=''.join(f'<div class="ans"><span class="k">{"答" if i==0 else ""}</span>{x}</div>' for i,x in enumerate(ans))
    return f'''<div class="row"><div class="txt"><div class="prob"><b>{no}</b> {prob}</div>{e}{a}</div><div class="fig">{fig}</div></div>'''

P=[]
# ---- 大問1
q1=[('(1)','大きさと向きを持つ物理量を何というか。','ベクトル'),('(2)','ピンと張った糸や紐が物体を引く力を何というか。','張力'),
('(3)','体積を持つ物体を液体に沈めたとき、物体に上向きの力がはたらく。これを何というか。','浮力'),
('(4)','静止した物体が床から受ける摩擦力を何と呼ぶか。','静止摩擦力'),
('(5)','静止してる物体が動き出す瞬間床から受けていた摩擦力を何と呼ぶか。','最大静止摩擦力（最大摩擦力）')]
s='<h2>1．以下に答えよ。</h2>'
for n,p,a in q1: s+=f'<div class="q1"><b>{n}</b> {p}<div class="ans"><span class="k">答</span>{a}</div></div>'
# ---- 大問2
s+='<h2>2．空欄を埋めよ。</h2><div class="row"><div class="txt"><div class="prob">'
s+=f'大きさと向きを持つ物理量が２つある。一方は{V("A")}、他方を{V("B")}とする。これの足し算{V("A")}＋{V("B")}は、{V("A")}の（1）に{V("B")}の（2）を重ね{V("A")}の（3）から{V("B")}の（4）に引いた矢印になる。引き算{V("A")}－{V("B")}も足し算と同じ考え方で求められる。{V("A")}－{V("B")}を{V("A")}＋（5）と考えればよい。{V("A")}＋{V("B")}の簡便法として、{V("A")}と{V("B")}を（6）とする（7）形を考えそれの（8）が{V("A")}＋{V("B")}に相当する。この大きさと向きを持つ物理量の特徴として、（9）移動してもその大きさと向きは（１０）ない事が挙げられる。</div>'
s+='<div class="eq"><span class="k">式</span>Aの終点にBの始点をつなぐ → Aの始点からBの終点へ引く</div><div class="eq"><span class="k"></span>A－B＝A＋(－B)　／　2辺の平行四辺形の対角線＝A＋B</div>'
s+='<div class="ans"><span class="k">答</span>(1) 終点　(2) 始点　(3) 始点　(4) 終点　(5) －'+V('B')+'</div><div class="ans"><span class="k"></span>(6) 2辺　(7) 平行四辺　(8) 対角線　(9) 平行　(10) 変わら</div></div>'
s+='<div class="fig col">'+''.join(Q2)+'</div></div>'
P.append(s)

# ---- 大問3
s='<h2>3．図を参考にしながら以下に答えよ。</h2>'
s+=f'<div class="row"><div class="txt"><div class="note">θ₁・θ₂は天井（水平）と糸のなす角。斜めの力は 水平成分＝T cosθ，垂直成分＝T sinθ に分ける。</div></div><div class="fig">{Q3}</div></div>'
q3=[('(1)','T₁ の水平成分を求めよ。',['角の隣の辺 → cos'],['T₁cosθ₁']),
('(2)','T₁ の垂直成分を求めよ。',['角の向かいの辺 → sin'],['T₁sinθ₁']),
('(3)','T₂ の水平成分を求めよ。',['(1)と同じ'],['T₂cosθ₂']),
('(4)','T₂ の垂直成分を求めよ。',['(2)と同じ'],['T₂sinθ₂']),
('(5)','水平の釣り合いの式を書け。',['左向きの力＝右向きの力'],['T₁cosθ₁＝T₂cosθ₂']),
('(6)','垂直の釣り合いの式を書け。',['上向きの力＝下向きの力（mg）'],['T₁sinθ₁＋T₂sinθ₂＝mg']),
('(7)','(5)より T₁＝を導け。',['(5)の両辺を cosθ₁ で割る'],['T₁＝'+F('T₂cosθ₂','cosθ₁')]),
('(8)','(7)で求めた T₁ を(6)に代入して cosθ₁ で通分した mg＝を導け。',[F('T₂cosθ₂','cosθ₁')+'sinθ₁＋T₂sinθ₂＝mg'],['mg＝'+F('T₂(sinθ₁cosθ₂＋cosθ₁sinθ₂)','cosθ₁')]),
('(9)','sin(θ₁＋θ₂)＝sinθ₁cosθ₂＋cosθ₁sinθ₂ を利用して、(7)と(8)を連立させて T₁ を求めよ。',['(8)より T₂＝'+F('mg cosθ₁','sin(θ₁＋θ₂)')+'　これを(7)に代入'],['T₁＝'+F('mg cosθ₂','sin(θ₁＋θ₂)')]),
('(10)','(7)と(8)を連立させて T₂ を求めよ。',['(8)を T₂ について解く'],['T₂＝'+F('mg cosθ₁','sin(θ₁＋θ₂)')])]
s+='<div class="grid">'
for n,p,e,a in q3: s+=f'<div class="q3"><div class="prob"><b>{n}</b> {p}</div><div class="eq"><span class="k">式</span>{e[0]}</div><div class="ans"><span class="k">答</span>{a[0]}</div></div>'
s+='</div>'
P.append(s)

# ---- 大問4
s='<h2>4．それぞれについて未知数を求めよ。（重力加速度は g）</h2><div class="note">角度は天井（水平）と糸のなす角。単位は N。</div>'
s+=item('(1)','20kg の物体。T₁，T₂ を求めよ。',['垂直：T₁sin30°＝20g','水平：T₂＝T₁cos30°'],['T₁＝40g [N]','T₂＝20√3 g [N]'],Q4[0])
s+=item('(2)','10kg の物体。T₁，T₂ を求めよ。',['垂直：T₂sinθ＝10g','水平：T₁＝T₂cosθ'],['T₁＝'+F('10g cosθ','sinθ')+' [N]','T₂＝'+F('10g','sinθ')+' [N]'],Q4[1])
s+=item('(3)','100kg の物体。T₁，T₂ を求めよ。',['3の公式で θ₁＝60°，θ₂＝30°，sin90°＝1','T₁＝100g cos30°，T₂＝100g cos60°'],['T₁＝50√3 g [N]','T₂＝50g [N]'],Q4[2])
s+=item('(4)','20kg の物体。T₁，T₂ を求めよ。',['左(T₂)45°，右(T₁)30°，sin75°＝'+F('√6＋√2','4'),'T₁＝'+F('20g cos45°','sin75°')+'，T₂＝'+F('20g cos30°','sin75°')+' を整理'],['T₁＝'+F('40g','1＋√3')+' [N]','T₂＝'+F('20√6 g','1＋√3')+' [N]'],Q4[3])
P.append(s)

# ---- 大問5
s='<h2>5．それぞれについて未知数を求めよ。（重力加速度は 9.8）</h2><div class="note">浮力＝ρ<sub>液体</sub>×V<sub>沈んだ部分</sub>×g　　重さ＝ρ<sub>物体</sub>×V×g</div>'
s+=item('(1)','ρ＝1200kg/m³，V＝10m³。高さ 1＋5 のうち 5 が沈んで浮いている。ρ′ と物体の浮力を求めよ。',['V<sub>沈</sub>＝10×'+F('5','6'),'重さ＝浮力：ρ′×10×g＝1200×10×'+F('5','6')+'×g','浮力＝重さ＝1000×10×9.8'],['ρ′＝1000 kg/m³','浮力＝98000 N（9.8×10⁴ N）'],Q5[0])
s+=item('(2)','(1)の物体におもり（m kg）をのせると、物体全体がちょうど沈んだ。物体の浮力とおもりの質量を求めよ。',['浮力＝1200×10×9.8','浮力＝物体の重さ＋おもりの重さ','1200×10×g＝1000×10×g＋m×g'],['浮力＝117600 N（1.176×10⁵ N）','m＝2000 kg'],Q5[1])
s+=item('(3)','ρ＝1000kg/m³，V＝1m³，ρ′＝1200kg/m³ の小球を糸でつるし水中に沈めた。小球の重さと張力を求めよ。',['重さ＝1200×1×9.8','浮力＝1000×1×9.8＝9800','張力＋浮力＝重さ'],['重さ＝11760 N','張力＝1960 N'],Q5[2])
s+=item('(4)','ρ＝1000kg/m³，V＝2m³，ρ′＝800kg/m³ の小球を底に糸でつないだ。小球の浮力と張力を求めよ。',['浮力＝1000×2×9.8','重さ＝800×2×9.8＝15680','浮力＝重さ＋張力'],['浮力＝19600 N','張力＝3920 N'],Q5[3])
P.append(s)

# ---- 大問6・7
s='<h2>6．それぞれについて未知数を求めよ。（重力加速度は 9.8）</h2><div class="note">f<sub>max</sub>＝μN　　斜面で滑りだす瞬間：f<sub>max</sub>＝mg sinθ，N＝mg cosθ，μ＝tanθ</div>'
s+=item('(1)','5kg の物体を 10N で引いたが静止している。垂直抗力と f を求めよ。',['N＝5×9.8','静止 → f＝引く力'],['N＝49 N','f＝10 N'],Q6[0])
s+=item('(2)','10kg の物体を 50N で引くと滑りだした。f<sub>max</sub> と μ を求めよ。',['滑りだす瞬間 → f<sub>max</sub>＝引く力','μ＝'+F('50','10×9.8')],['f<sub>max</sub>＝50 N','μ＝'+F('25','49')+'≒0.51'],Q6[1])
s+=item('(3)','1kg の物体が θ＝30° の斜面で滑りだした。f<sub>max</sub> と μ を求めよ。',['f<sub>max</sub>＝1×9.8×sin30°','μ＝tan30°'],['f<sub>max</sub>＝4.9 N','μ＝'+F('1','√3')+'（≒0.58）'],Q6[2])
s+=item('(4)','10kg の物体が辺 3:4:5 の斜面で滑りだした。垂直抗力と μ を求めよ。',['sinθ＝'+F('3','5')+'，cosθ＝'+F('4','5')+'，tanθ＝'+F('3','4'),'N＝10×9.8×'+F('4','5')],['N＝78.4 N','μ＝'+F('3','4')+'＝0.75'],Q6[3])
P.append(s)

s='<h2>7．</h2>'
s+=item('','密度が 1200Kg/m³ の液体に、密度が 900Kg/m³ の固体を浮かべた。液体の上に出ている体積が 1000m³ であるとき固体の全体積はいくらか。',['全体積を V → 沈んだ体積＝V－1000','重さ＝浮力：900×V×g＝1200×(V－1000)×g','300V＝1200000'],['V＝4000 m³'])
ref=open('/tmp/claude-0/-home-user--/d5786526-f30d-596a-bbf5-77076699948a/scratchpad/build.py').read()
ref=re.search(r'ref=\((.*?)\)\n',ref,re.S).group(1)
ref=''.join(re.findall(r'"(.*?)"',ref,re.S))
P[3]+=s
P[4]+=f'<h2>反省</h2><p class="refl">{ref}</p>'

css='''@page { size: A4 portrait; margin: 16mm 16mm 16mm 18mm; }
html,body{margin:0;background:#fff;color:#111}
body{font-family:"IPAGothic","IPAPGothic",sans-serif;font-size:10.5pt;line-height:1.6}
.page{break-after:page}.page:last-child{break-after:auto}
h1{font-size:16pt;margin:0 0 6mm}
h2{font-size:12pt;margin:5mm 0 2.5mm;font-weight:bold}
.page>h2:first-child,.page>h1+h2{margin-top:0}
.row{display:flex;gap:8mm;align-items:flex-start;margin-bottom:4.5mm;break-inside:avoid}
.txt{flex:1}.fig{width:62mm;flex:none;display:flex;justify-content:center}
.fig.col{flex-direction:column;align-items:center;gap:3mm}
.prob{margin-bottom:1mm}
.lab{font-size:9pt;color:#555;margin-top:1.5mm}
.eq,.ans{padding-left:4mm}.k{display:inline-block;width:2.2em;font-size:9pt;color:#555;font-weight:normal}
.ans{font-weight:bold}
.q1{margin-bottom:3.5mm}.grid{display:grid;grid-template-columns:1fr 1fr;column-gap:8mm}.q1 .ans{margin-top:1mm}
.q3{margin-bottom:4.5mm;break-inside:avoid}.q3 .eq,.q3 .ans{margin-top:.8mm}
.note{font-size:9.5pt;color:#333;margin-bottom:3.5mm}
.refl{line-height:2;text-indent:1em;margin:0}
.vec{position:relative;display:inline-block;font-style:italic;text-indent:0}
.vec::before{content:"→";position:absolute;top:-.85em;left:0;right:0;text-align:center;font-size:.7em;font-style:normal}
sub{font-size:.7em;vertical-align:-.25em;line-height:0}
.frac{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.15;margin:0 1px}
.frac>span:first-child{border-bottom:1px solid currentColor;padding:0 2px}
svg text{font-family:"IPAGothic",sans-serif}'''
html=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>物理基礎 2学期末考査 解き直しレポート</title><style>{css}</style></head><body>
'''+''.join(f'<div class="page">{"<h1>物理基礎　2学期末考査　解き直しレポート</h1>" if i==0 else ""}{p}</div>' for i,p in enumerate(P))+'</body></html>'
open('/home/user/-/physics_test/report.html','w').write(html)
