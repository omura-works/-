exec(open('/tmp/claude-0/-home-user--/d5786526-f30d-596a-bbf5-77076699948a/scratchpad/build2.py').read().split("P=[]")[0])
import re, math
ref=open('/tmp/claude-0/-home-user--/d5786526-f30d-596a-bbf5-77076699948a/scratchpad/build.py').read()
ref=''.join(re.findall(r'"(.*?)"',re.search(r'ref=\((.*?)\)\n',ref,re.S).group(1),re.S))
ROW=7.0
def fig(svg):
    m=re.search(r'height="([\d.]+)mm"',svg); h=float(m.group(1))
    rows=math.ceil((h+2)/ROW)
    return f'<div class="fig" style="height:{rows*ROW}mm">{svg}</div>'
def L(cls,x): return f'<div class="{cls}">{x}</div>'
def item(no,prob,eqs,ans,f=None):
    e=''.join(L('eq',f'<span class="k">{"式" if i==0 else ""}</span>{x}') for i,x in enumerate(eqs))
    a=''.join(L('ans',f'<span class="k">{"答" if i==0 else ""}</span>{x}') for i,x in enumerate(ans))
    return f'<div class="blk">{fig(f) if f else ""}{L("prob",f"<b>{no}</b> "+prob)}{e}{a}</div>'
H=lambda x:L('h',x)
N=lambda x:L('note',x)
B='<div class="gap"></div>'
pages=[]
# P1
s=H('1．以下に答えよ。')
for n,p,a in [('(1)','大きさと向きを持つ物理量を何というか。','ベクトル'),('(2)','ピンと張った糸や紐が物体を引く力を何というか。','張力'),
('(3)','体積を持つ物体を液体に沈めたとき、物体に上向きの力がはたらく。これを何というか。','浮力'),
('(4)','静止した物体が床から受ける摩擦力を何と呼ぶか。','静止摩擦力'),
('(5)','静止してる物体が動き出す瞬間床から受けていた摩擦力を何と呼ぶか。','最大静止摩擦力（最大摩擦力）')]:
    s+=L('prob',f'<b>{n}</b> {p}')+L('ans',f'<span class="k">答</span>{a}')
s+=B+H('2．空欄を埋めよ。')
q2fig='<div class="fig col" style="height:{}mm">'.format(13*ROW)+''.join(Q2)+'</div>'
s+='<div class="blk">'+q2fig+L('prob',f'大きさと向きを持つ物理量が２つある。一方は{V("A")}、他方を{V("B")}とする。これの足し算{V("A")}＋{V("B")}は、{V("A")}の（1）に{V("B")}の（2）を重ね{V("A")}の（3）から{V("B")}の（4）に引いた矢印になる。引き算{V("A")}－{V("B")}も足し算と同じ考え方で求められる。{V("A")}－{V("B")}を{V("A")}＋（5）と考えればよい。{V("A")}＋{V("B")}の簡便法として、{V("A")}と{V("B")}を（6）とする（7）形を考えそれの（8）が{V("A")}＋{V("B")}に相当する。この大きさと向きを持つ物理量の特徴として、（9）移動してもその大きさと向きは（１０）ない事が挙げられる。')
s+=L('eq','<span class="k">式</span>Aの終点にBの始点 → Aの始点からBの終点へ')+L('eq','<span class="k"></span>A－B＝A＋(－B)，平行四辺形の対角線＝A＋B')
s+=L('ans','<span class="k">答</span>(1) 終点　(2) 始点　(3) 始点　(4) 終点')+L('ans','<span class="k"></span>(5) －'+V('B')+'　(6) 2辺　(7) 平行四辺')+L('ans','<span class="k"></span>(8) 対角線　(9) 平行　(10) 変わら')+'</div>'
pages.append(s)
# P2
s=H('3．図を参考にしながら以下に答えよ。')
s+='<div class="blk">'+fig(Q3)+N('θ₁・θ₂ は天井（水平）と糸のなす角。')+N('斜めの力は')+N('　水平成分＝T cosθ')+N('　垂直成分＝T sinθ')+N('に分ける。')+'</div>'
q3=[('(1)','T₁ の水平成分を求めよ。','角の隣の辺 → cos','T₁cosθ₁'),('(2)','T₁ の垂直成分を求めよ。','角の向かいの辺 → sin','T₁sinθ₁'),
('(3)','T₂ の水平成分を求めよ。','(1)と同じ','T₂cosθ₂'),('(4)','T₂ の垂直成分を求めよ。','(2)と同じ','T₂sinθ₂'),
('(5)','水平の釣り合いの式を書け。','左向きの力＝右向きの力','T₁cosθ₁＝T₂cosθ₂'),('(6)','垂直の釣り合いの式を書け。','上向き＝下向き（mg）','T₁sinθ₁＋T₂sinθ₂＝mg'),
('(7)','(5)より T₁＝を導け。','(5)を cosθ₁ で割る','T₁＝'+F('T₂cosθ₂','cosθ₁')),
('(8)','(7)の T₁ を(6)に代入して cosθ₁ で通分した mg＝を導け。',F('T₂cosθ₂','cosθ₁')+'sinθ₁＋T₂sinθ₂＝mg','mg＝'+F('T₂(sinθ₁cosθ₂＋cosθ₁sinθ₂)','cosθ₁')),
('(9)','sin(θ₁＋θ₂)＝sinθ₁cosθ₂＋cosθ₁sinθ₂ を利用して、(7)と(8)を連立させて T₁ を求めよ。','(8)の T₂ を(7)に代入','T₁＝'+F('mg cosθ₂','sin(θ₁＋θ₂)')),
('(10)','(7)と(8)を連立させて T₂ を求めよ。','(8)を T₂ について解く','T₂＝'+F('mg cosθ₁','sin(θ₁＋θ₂)'))]
s+=B+'<div class="grid">'+''.join(f'<div>{L("prob","<b>"+n+"</b> "+p)}{L("eq","<span class=k>式</span>"+e)}{L("ans","<span class=k>答</span>"+a)}</div>' for n,p,e,a in q3)+'</div>'
pages.append(s)
# P3
s=H('4．それぞれについて未知数を求めよ。（重力加速度は g）')+N('角度は天井（水平）と糸のなす角。単位は N。')
s+=item('(1)','20kg の物体。T₁，T₂ を求めよ。',['垂直：T₁sin30°＝20g','水平：T₂＝T₁cos30°'],['T₁＝40g [N]','T₂＝20√3 g [N]'],Q4[0])
s+=item('(2)','10kg の物体。T₁，T₂ を求めよ。',['垂直：T₂sinθ＝10g','水平：T₁＝T₂cosθ'],['T₁＝'+F('10g cosθ','sinθ')+' [N]','T₂＝'+F('10g','sinθ')+' [N]'],Q4[1])
s+=item('(3)','100kg の物体。T₁，T₂ を求めよ。',['3の公式：θ₁＝60°，θ₂＝30°','sin90°＝1 より','T₁＝100g cos30°，T₂＝100g cos60°'],['T₁＝50√3 g [N]','T₂＝50g [N]'],Q4[2])
s+=item('(4)','20kg の物体。T₁，T₂ を求めよ。',['左(T₂)45°，右(T₁)30°','sin75°＝'+F('√6＋√2','4'),'T₁＝'+F('20g cos45°','sin75°')+'，T₂＝'+F('20g cos30°','sin75°'),'分母分子を整理'],['T₁＝'+F('40g','1＋√3')+' [N]','T₂＝'+F('20√6 g','1＋√3')+' [N]'],Q4[3])
pages.append(s)
# P4
s=H('5．それぞれについて未知数を求めよ。（重力加速度は 9.8）')+N('浮力＝ρ<sub>液体</sub>×V<sub>沈んだ部分</sub>×g　重さ＝ρ<sub>物体</sub>×V×g')
s+=item('(1)','ρ＝1200kg/m³，V＝10m³。高さ 1＋5 のうち 5 が沈んで浮いている。ρ′ と物体の浮力を求めよ。',['V<sub>沈</sub>＝10×'+F('5','6'),'ρ′×10×g＝1200×10×'+F('5','6')+'×g','浮力＝重さ＝1000×10×9.8'],['ρ′＝1000 kg/m³','浮力＝98000 N'],Q5[0])
s+=item('(2)','(1)におもり m kg をのせると全体がちょうど沈んだ。物体の浮力とおもりの質量を求めよ。',['浮力＝1200×10×9.8','1200×10×g＝1000×10×g＋m×g'],['浮力＝117600 N','m＝2000 kg'],Q5[1])
s+=item('(3)','ρ＝1000kg/m³，V＝1m³，ρ′＝1200kg/m³ の小球を糸でつるした。重さと張力を求めよ。',['重さ＝1200×1×9.8','浮力＝1000×1×9.8＝9800','張力＝重さ－浮力'],['重さ＝11760 N','張力＝1960 N'],Q5[2])
s+=item('(4)','ρ＝1000kg/m³，V＝2m³，ρ′＝800kg/m³ の小球を底に糸でつないだ。浮力と張力を求めよ。',['浮力＝1000×2×9.8','重さ＝800×2×9.8＝15680','張力＝浮力－重さ'],['浮力＝19600 N','張力＝3920 N'],Q5[3])
pages.append(s)
# P5
s=H('6．それぞれについて未知数を求めよ。（重力加速度は 9.8）')+N('f<sub>max</sub>＝μN　斜面：f<sub>max</sub>＝mg sinθ，N＝mg cosθ，μ＝tanθ')
s+=item('(1)','5kg を 10N で引いたが静止。垂直抗力と f を求めよ。',['N＝5×9.8','静止 → f＝引く力'],['N＝49 N','f＝10 N'],Q6[0])
s+=item('(2)','10kg を 50N で引くと滑りだした。f<sub>max</sub> と μ を求めよ。',['f<sub>max</sub>＝引く力','μ＝'+F('50','10×9.8')],['f<sub>max</sub>＝50 N','μ＝'+F('25','49')+'≒0.51'],Q6[1])
s+=item('(3)','1kg が 30° の斜面で滑りだした。f<sub>max</sub> と μ を求めよ。',['f<sub>max</sub>＝1×9.8×sin30°','μ＝tan30°'],['f<sub>max</sub>＝4.9 N','μ＝'+F('1','√3')+'≒0.58'],Q6[2])
s+=item('(4)','10kg が辺 3:4:5 の斜面で滑りだした。垂直抗力と μ を求めよ。',['cosθ＝'+F('4','5')+'，tanθ＝'+F('3','4'),'N＝10×9.8×'+F('4','5')],['N＝78.4 N','μ＝'+F('3','4')+'＝0.75'],Q6[3])
pages.append(s)
# P6
s=H('7．')+item('','密度が 1200Kg/m³ の液体に、密度が 900Kg/m³ の固体を浮かべた。液体の上に出ている体積が 1000m³ であるとき固体の全体積はいくらか。',['全体積 V → 沈んだ体積＝V－1000','900×V×g＝1200×(V－1000)×g','300V＝1200000'],['V＝4000 m³'])
s+=B+H('反省')+L('refl',ref)
pages.append(s)

css=f'''@page{{size:A4 portrait;margin:0}}
html,body{{margin:0;background:#fff;color:#111}}
body{{font-family:"IPAGothic","IPAPGothic",sans-serif;font-size:10.5pt}}
.sheet{{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page}}
.sheet:last-child{{break-after:auto}}
.rule{{position:absolute;left:5mm;right:5mm;border-top:0.25mm solid #b9bfd0}}
.rule.top{{border-top:0.35mm dotted #8890a8}}
.tline{{position:absolute;left:6mm;right:6mm;top:34mm;border-top:0.4mm solid #8890a8}}
.num{{position:absolute;right:1mm;font-size:6pt;color:#99a}}
.title{{position:absolute;left:12mm;top:22mm;font-size:14pt;font-weight:bold}}
.nd{{position:absolute;right:10mm;top:17mm;font-size:8pt;color:#667;line-height:6mm;width:42mm}}
.nd div{{border-bottom:0.25mm solid #99a}}
.body{{position:absolute;left:12mm;right:9mm;top:43mm;height:{35*ROW}mm;line-height:{ROW}mm}}
.body>*,.blk>*,.grid>div>*{{min-height:{ROW}mm}}
.blk{{display:flow-root;margin-bottom:{ROW}mm}}
.fig{{float:right;width:64mm;margin-left:4mm;display:flex;justify-content:center;align-items:center}}
.fig.col{{flex-direction:column;gap:0;justify-content:space-around}}
.h{{font-weight:bold;font-size:11pt}}
.note{{font-size:9.5pt;color:#333}}
.eq,.ans{{padding-left:3mm}}.ans{{font-weight:bold}}
.k{{display:inline-block;width:2em;font-size:9pt;color:#666;font-weight:normal}}
.gap{{height:{ROW}mm}}
.grid{{display:grid;grid-template-columns:1fr 1fr;column-gap:6mm;row-gap:{ROW}mm}}
.refl{{text-indent:1em}}
.vec{{position:relative;display:inline-block;font-style:italic;line-height:1}}
.vec::before{{content:"→";position:absolute;top:-.75em;left:0;right:0;text-align:center;font-size:.7em;font-style:normal}}
sub{{font-size:.7em;vertical-align:-.2em;line-height:0}}
.frac{{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1;font-size:7.5pt;margin:0 1px}}
.frac>span:first-child{{border-bottom:0.25mm solid currentColor;padding:0 1px}}
svg text{{font-family:"IPAGothic",sans-serif}}'''
out=[]
for i,p in enumerate(pages):
    r=''.join(f'<div class="rule{" top" if k==0 else ""}" style="top:{43+k*ROW}mm"></div>'+(f'<div class="num" style="top:{43+k*ROW-2.5}mm">{k}</div>' if k%5==0 and k else '') for k in range(36))
    hdr=(f'<div class="title">物理基礎　2学期末考査　解き直しレポート</div>' if i==0 else '')
    out.append(f'<div class="sheet">{r}<div class="tline"></div>{hdr}<div class="nd"><div>NO. {i+1}</div><div>DATE</div></div><div class="body">{p}</div></div>')
html=f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>解き直しレポート（レポート用紙版）</title><style>{css}</style></head><body>{"".join(out)}</body></html>'
open('/home/user/-/physics_test/report_paper.html','w').write(html)
