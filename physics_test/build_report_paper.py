import sys, json, re, math
exec(open('/tmp/claude-0/-home-user--/d5786526-f30d-596a-bbf5-77076699948a/scratchpad/build2.py').read().split("P=[]")[0])
ROW=7.0
def fig(svg):
    h=float(re.search(r'height="([\d.]+)mm"',svg).group(1))
    return f'<div class="fig" style="height:{math.ceil((h+2)/ROW)*ROW}mm">{svg}</div>'
A=lambda x:f'<span class="a">{x}</span>'
def L(x,c='ln'): return f'<div class="{c}">{x}</div>'
def blk(lines,f=None,cls='blk'): return f'<div class="{cls}">{fig(f) if f else ""}{"".join(lines)}</div>'
def Q(no,prob,steps,f=None):
    return blk([L(f'<b>{no}</b> {prob}')]+[L('→ '+s,'st') for s in steps],f)
H=lambda x:blk([L(x,'h')])
GAP='GAP'
bl=[]
# 1
bl+= [H('1．以下に答えよ。')]
for n,p,a in [('(1)','大きさと向きを持つ物理量を何というか。','ベクトル'),('(2)','ピンと張った糸や紐が物体を引く力を何というか。','張力'),
('(3)','体積を持つ物体を液体に沈めたとき、物体に上向きの力がはたらく。これを何というか。','浮力'),
('(4)','静止した物体が床から受ける摩擦力を何と呼ぶか。','静止摩擦力'),
('(5)','静止してる物体が動き出す瞬間床から受けていた摩擦力を何と呼ぶか。','最大静止摩擦力')]:
    bl.append(blk([L(f'<b>{n}</b> {p} → {A(a)}')]))
bl+=[GAP,H('2．空欄を埋めよ。')]
bl.append(blk([L(f'大きさと向きを持つ物理量が２つある。一方は{V("A")}、他方を{V("B")}とする。これの足し算{V("A")}＋{V("B")}は、{V("A")}の（1）に{V("B")}の（2）を重ね{V("A")}の（3）から{V("B")}の（4）に引いた矢印になる。引き算{V("A")}－{V("B")}も足し算と同じ考え方で求められる。{V("A")}－{V("B")}を{V("A")}＋（5）と考えればよい。{V("A")}＋{V("B")}の簡便法として、{V("A")}と{V("B")}を（6）とする（7）形を考えそれの（8）が{V("A")}＋{V("B")}に相当する。この大きさと向きを持つ物理量の特徴として、（9）移動してもその大きさと向きは（１０）ない事が挙げられる。','para')]))
bl.append(blk([L('→ 足し算はAの終点にBの始点をつなぐ。引き算は逆向きの－Bを足す。','st'),
 L(f'(1)→{A("終点")}　(2)→{A("始点")}　(3)→{A("始点")}　(4)→{A("終点")}　(5)→{A("(－"+V("B")+")")}'),
 L(f'(6)→{A("2辺")}　(7)→{A("平行四辺")}　(8)→{A("対角線")}　(9)→{A("平行")}　(10)→{A("変わら")}')]))
bl+=[GAP,H('3．図を参考にしながら以下に答えよ。')]
bl.append(blk([L(f'<b>(1)</b> T₁ の水平成分を求めよ。→ 水平＝cos → {A("T₁cosθ₁")}'),
 L(f'<b>(2)</b> T₁ の垂直成分を求めよ。→ 垂直＝sin → {A("T₁sinθ₁")}'),
 L(f'<b>(3)</b> T₂ の水平成分を求めよ。→ 水平＝cos → {A("T₂cosθ₂")}'),
 L(f'<b>(4)</b> T₂ の垂直成分を求めよ。→ 垂直＝sin → {A("T₂sinθ₂")}'),
 L('※ θ は天井（水平）との角。角の隣の辺 → cos，向かいの辺 → sin','note')],Q3))
bl.append(Q('(5)','水平の釣り合いの式を書け。',['水平は横の釣り合い。(1)と(3)の力が左右でつり合う',A('T₁cosθ₁＝T₂cosθ₂')]))
bl.append(Q('(6)','垂直の釣り合いの式を書け。',['垂直は縦の釣り合い。上向きは(2)と(4)，下向きは重力 mg',A('T₁sinθ₁＋T₂sinθ₂＝mg')]))
bl.append(Q('(7)','(5)より T₁＝を導け。',['T₁ を求めるには cosθ₁ がじゃまなので，両辺を cosθ₁ で割る','T₁＝'+A(F('T₂cosθ₂','cosθ₁'))]))
bl.append(Q('(8)','(7)で求めた T₁ を(6)に代入して cosθ₁ で通分した mg＝を導け。',[F('T₂cosθ₂','cosθ₁')+'×sinθ₁＋T₂sinθ₂＝mg　（T₂sinθ₂ に '+F('cosθ₁','cosθ₁')+' をかけて通分）','mg＝'+A(F('T₂(sinθ₁cosθ₂＋cosθ₁sinθ₂)','cosθ₁'))]))
bl.append(Q('(9)','sin(θ₁＋θ₂)＝sinθ₁cosθ₂＋cosθ₁sinθ₂ を利用して，(7)と(8)を連立させて T₁ を求めよ。',['楽に解くため先に T₂ を求める。(8)の分子＝sin(θ₁＋θ₂) より T₂＝'+F('cosθ₁','sin(θ₁＋θ₂)')+'×mg','これを(7)に代入：T₁＝'+F('cosθ₂','cosθ₁')+'×'+F('cosθ₁','sin(θ₁＋θ₂)')+'×mg','T₁＝'+A(F('cosθ₂','sin(θ₁＋θ₂)')+'×mg')]))
bl.append(Q('(10)','(7)と(8)を連立させて T₂ を求めよ。',['(9)で求めたとおり','T₂＝'+A(F('cosθ₁','sin(θ₁＋θ₂)')+'×mg')]))
bl+=[GAP,H('4．それぞれについて未知数を求めよ。（重力加速度は g）')]
bl.append(blk([L('メモ：sin30°＝'+F('1','2')+'　cos30°＝'+F('√3','2')+'　sin60°＝'+F('√3','2')+'　cos60°＝'+F('1','2')+'　sin45°＝cos45°＝'+F('1','√2'),'note')]))
bl.append(Q('(1)','20kg',['垂直：T₁sin30°＝20g → '+F('1','2')+'T₁＝20g → T₁＝'+A('40g'),'水平：T₁cos30°＝T₂ → '+F('√3','2')+'×40g＝T₂ → T₂＝'+A('20√3 g')],Q4[0]))
bl.append(Q('(2)','10kg',['先に T₂ を求めると楽','垂直：T₂sinθ＝10g → T₂＝'+A(F('10g','sinθ')),'水平：T₁＝T₂cosθ に代入','T₁＝'+A(F('cosθ','sinθ')+'×10g')+'（＝'+F('10g','tanθ')+'）'],Q4[1]))
bl.append(Q('(3)','100kg',['水平：T₁cos60°＝T₂cos30° → '+F('1','2')+'T₁＝'+F('√3','2')+'T₂ → T₁＝√3T₂','垂直：T₁sin60°＋T₂sin30°＝100g',F('3','2')+'T₂＋'+F('1','2')+'T₂＝100g','T₂＝'+A('50g')+'，T₁＝√3×50g＝'+A('50√3 g')],Q4[2]))
bl.append(Q('(4)','20kg',['水平：T₁cos30°＝T₂cos45° → T₂＝'+F('cos30°','cos45°')+'T₁＝'+F('√6','2')+'T₁','垂直：T₁sin30°＋T₂sin45°＝20g に代入',F('1','2')+'T₁＋'+F('√3','2')+'T₁＝20g → T₁＝'+A(F('40g','1＋√3')),'T₂＝'+F('√6','2')+'×'+F('40g','1＋√3')+'＝'+A(F('20√6 g','1＋√3'))],Q4[3]))
bl+=[GAP,H('5．それぞれについて未知数を求めよ。（重力加速度は 9.8）')]
bl.append(Q('(1)','ρ＝1200kg/m³，V＝10m³',['『ρ′』：高さ 6 のうち 5 が沈んでいるので ρ′＝'+F('5','6')+'ρ となる','ρ は 1200 なので '+F('5','6')+'×1200＝'+A('1000 kg/m³'),'『物体の浮力』＝ρ′Vg＝1000×10×9.8＝'+A('98000 N')],Q5[0]))
bl.append(Q('(2)','おもり m kg をのせた',['『物体の浮力』：完全に沈んでいるので，アルキメデスの原理より','ρVg となる＝1200×10×9.8＝'+A('117600 N'),'『おもりの質量』：mg＋ρ′Vg＝ρVg → m＝ρV－ρ′V','m＝ρV－'+F('5','6')+'ρV＝'+F('1','6')+'ρV＝'+F('1','6')+'×1200×10＝'+A('2000 kg')],Q5[1]))
bl.append(Q('(3)','ρ＝1000kg/m³，V＝1m³，ρ′＝1200kg/m³',['『小球の重量』＝ρ′Vg＝1200×1×9.8＝'+A('11760 N'),'『小球の張力』：T＋ρVg＝ρ′Vg → T＝ρ′Vg－ρVg','T＝11760－9800＝'+A('1960 N')],Q5[2]))
bl.append(Q('(4)','ρ＝1000kg/m³，V＝2m³，ρ′＝800kg/m³',['『小球の浮力』＝ρVg＝1000×2×9.8＝'+A('19600 N'),'『小球の張力』：T＋ρ′Vg＝ρVg → T＝ρVg－ρ′Vg','T＝19600－15680＝'+A('3920 N')],Q5[3]))
bl+=[GAP,H('6．それぞれについて未知数を求めよ。（重力加速度は 9.8）')]
bl.append(blk([L('メモ：f<sub>max</sub>＝μN，斜面では重力を分解して N＝mg cosθ，滑らせる力＝mg sinθ','note')]))
bl.append(Q('(1)','静止，5kg，10N',['『物体の垂直抗力』＝重力＝mg＝5×9.8＝'+A('49 N'),'『f』＝静止摩擦力。10N と釣り合っているので＝'+A('10 N')],Q6[0]))
bl.append(Q('(2)','滑りだした瞬間，10kg，50N',['『f<sub>max</sub>』は右との 50N が釣り合っているので＝'+A('50 N'),'『μ』：f<sub>max</sub>＝μmg → 50＝98μ（両辺を 98 で割る）','μ＝'+F('50','98')+'＝'+A('0.51')],Q6[1]))
bl.append(Q('(3)','滑りだした瞬間，1kg，θ＝30°',['『f<sub>max</sub>』＝mg×sin30°＝'+F('1','2')+'×1×9.8＝'+A('4.9 N')+'（重力の成分を分解）','『μ』：f<sub>max</sub>＝μN＝μmg cosθ → 4.9＝μ×9.8×'+F('√3','2'),'4.9√3μ＝4.9 → μ＝'+A(F('1','√3'))+'（有理化して '+F('√3','3')+'）'],Q6[2]))
bl.append(Q('(4)','滑りだした瞬間，10kg，3:4:5 の斜面',['『垂直抗力』＝N＝mg cosθ＝10×9.8×'+F('4','5')+'＝'+A('78.4 N'),'『μ』は tanθ だから，そのまま '+F('3','4')+' をとればよい','μ＝'+A(F('3','4'))],Q6[3]))
q7fig='<svg width="44mm" height="34mm" viewBox="0 0 440 340" fill="none" stroke="#111" stroke-width="4"><polyline points="20,40 20,320 420,320 420,40"/><line x1="20" y1="110" x2="420" y2="110"/><rect x="120" y="40" width="200" height="240"/><line x1="320" y1="110" x2="120" y2="110" stroke-width="2"/><path d="M105,44 Q92,76 105,106 M105,114 Q85,195 105,276" stroke-width="2.5"/><g font-size="34" fill="#111" stroke="none"><text x="70" y="88">1</text><text x="62" y="205">3</text><text x="160" y="90">1000</text><text x="160" y="210">3000</text></g></svg>'
bl+=[GAP,H('7．')]
bl.append(Q('','密度が 1200Kg/m³ の液体に、密度が 900Kg/m³ の固体を浮かべた。液体の上に出ている体積が 1000m³ であるとき固体の全体積はいくらか。',['ρ′＝1200kg/m³（液体），ρ＝900kg/m³（固体），上に出ている体積＝1000m³','ρ と ρ′ の関係：ρ＝'+F('3','4')+'ρ′ となる','つまり '+F('1','4')+' が液体の上に出ている体積，'+F('3','4')+' が沈んでいる体積','体積比で 1：3＝1000：x → x＝3000','沈んでいる 3000 と上に出ている 1000 を足す：3000＋1000＝'+A('4000 m³')],q7fig))
ref=("用語を答える大問1は全問正解できたが、得点は知識・理解14点、思考・判断・表現8点（各50点満点）だった。"
"大問2や大問4・5のように値は合っているのに×になった問題があるので、字のていねいさや単位の書き忘れに気をつけたい。"
"また大問3では sin と cos を取り違え、大問4(4)のような計算では代入と値のミスが起きやすかった。"
"次のテストでは、①字をていねいに書き単位を必ず付ける、②角の隣の辺は cos・向かいの辺は sin と図に書き込んでから式を立てる、③代入と値のミスをしないよう見直す、の3点を意識したい。")
bl+=[GAP,H('反省'),blk([L(ref,'para')])]

css=f'''@page{{size:A4 portrait;margin:0}}
html,body{{margin:0;background:#fff;color:#111}}
body{{font-family:"IPAGothic","IPAPGothic",sans-serif;font-size:10.5pt}}
.sheet{{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page}}
.sheet:last-child{{break-after:auto}}
.rule{{position:absolute;left:5mm;right:5mm;border-top:0.25mm solid #b9bfd0}}
.rule.top{{border-top:0.35mm dotted #8890a8}}
.tline{{position:absolute;left:6mm;right:6mm;top:34mm;border-top:0.4mm solid #8890a8}}
.num{{position:absolute;right:1mm;font-size:6pt;color:#99a}}
.nd{{position:absolute;right:10mm;top:17mm;font-size:8pt;color:#667;line-height:6mm;width:42mm}}
.nd div{{border-bottom:0.25mm solid #99a}}
.body{{position:absolute;left:12mm;right:9mm;top:43mm;line-height:{ROW}mm}}
.measure{{position:absolute;left:12mm;width:189mm;top:0;line-height:{ROW}mm}}
.blk{{display:flow-root}}
.blk>div:not(.fig){{min-height:{ROW}mm}}
.fig{{float:right;width:64mm;margin-left:4mm;display:flex;justify-content:center;align-items:center}}
.h{{font-weight:bold;font-size:11pt}}
.ttl{{font-weight:bold}}
.note{{font-size:9.5pt;color:#333}}
.st{{padding-left:6mm;text-indent:-0mm}}
.para{{text-indent:1em}}
.a{{font-weight:bold;text-decoration:underline;text-decoration-thickness:0.3mm;text-underline-offset:0.8mm}}
.vec{{position:relative;display:inline-block;font-style:italic;line-height:1}}
.vec::before{{content:"→";position:absolute;top:-.75em;left:0;right:0;text-align:center;font-size:.7em;font-style:normal}}
sub{{font-size:.7em;vertical-align:-.2em;line-height:0}}
.frac{{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1;font-size:7.5pt;margin:0 1px}}
.frac>span:first-child{{border-bottom:0.25mm solid currentColor;padding:0 1px}}
svg text{{font-family:"IPAGothic",sans-serif}}'''
def doc(b): return f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>解き直しレポート（レポート用紙版）</title><style>{css}</style></head><body>{b}</body></html>'
mode=sys.argv[1]
real=[b for b in bl]
if mode=='measure':
    open('/tmp/claude-0/-home-user--/d5786526-f30d-596a-bbf5-77076699948a/scratchpad/measure.html','w').write(doc('<div class="measure">'+''.join(f'<div class="m" data-i="{i}">{b if b!=GAP else ""}</div>' for i,b in enumerate(bl))+'</div>'))
else:
    h=json.load(open('/tmp/claude-0/-home-user--/d5786526-f30d-596a-bbf5-77076699948a/scratchpad/heights.json'))
    TOT=35
    pages=[];cur=[];used=0
    def title(n): 
        t=f'<div class="blk"><div class="ttl">12/1(火)　2学期末考査　物理基礎{"" if n==1 else f"　{n}枚目"}</div></div>'
        if n==1: t+='<div class="blk"><div class="ttl">西野が判別できない文字は誤答とする。</div></div>'
        return t,(2 if n==1 else 1)
    t,used=title(1);cur=[t]
    i=0
    while i<len(bl):
        b=bl[i]
        if b==GAP:
            hh=1
            if used==(2 if not pages else 1): i+=1;continue
        else: hh=h[i]
        need=hh
        # keep heading with next block
        if b!=GAP and 'class="h"' in b and i+1<len(bl): need+=h[i+1]
        if used+need>TOT:
            pages.append(cur); t,used=title(len(pages)+1); cur=[t]
            if b==GAP: i+=1; continue
        cur.append('<div class="blk"><div></div></div>' if b==GAP else b); used+=hh; i+=1
    pages.append(cur)
    out=[]
    for n,p in enumerate(pages):
        r=''.join(f'<div class="rule{" top" if k==0 else ""}" style="top:{43+k*ROW}mm"></div>'+(f'<div class="num" style="top:{43+k*ROW-2.5}mm">{k}</div>' if k%5==0 and k else '') for k in range(36))
        out.append(f'<div class="sheet">{r}<div class="tline"></div><div class="nd"><div>NO.</div><div>DATE</div></div><div class="body">{"".join(p)}</div></div>')
    open('/home/user/-/physics_test/report_paper.html','w').write(doc(''.join(out)))
    print(len(pages),'pages')
