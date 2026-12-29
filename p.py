s=open('index.html',encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
rep('نسخه ۱۰','نسخه ۱۱')
# progressive previous glasses
rep('<input type="checkbox" id="near"> نزدیک</label>','<input type="checkbox" id="near"> نزدیک</label><label><input type="checkbox" id="gpro"> تدریجی</label>')
rep("$(a).checked=!!r?.[a];$(b).checked=!!r?.[b]}syncSub();","$(a).checked=!!r?.[a];$(b).checked=!!r?.[b]}$('gpro').checked=!!r?.gpro;syncSub();drawQueue();")
rep("r[b]=h===true&&$(b).checked}","r[b]=h===true&&$(b).checked}r.gpro=$('gl1').checked&&$('gpro').checked;if(!r.no)r.no=nextNo(r.day);if(r.st===undefined)r.st=stOf(r);")
rep("l=[r[a]&&an,r[b]&&bn]","l=[r[a]&&an,r[b]&&bn,g==='gl'&&r.gpro&&'تدریجی']")
rep("['نزدیک','near'],['عادی','nor'],['تدریجی','pro']","['نزدیک','near'],['عینک تدریجی','gpro'],['پرونده عادی','nor'],['پرونده تدریجی','pro']")
# numbers + status
rep("function draw(){","""const ST=['در انتظار','در حال معاینه','پایان معاینه'];
const stOf=r=>r.st??(r.day<iso(new Date())?2:0);
const nextNo=d=>Math.max(0,...data.filter(x=>x.day===d).map(x=>x.no||0))+1;
function numberOld(){for(const r of data)if(!r.no)r.no=nextNo(r.day)}
function setSt(r,v){r.st=v;store();draw()}
function drawQueue(){const d=edit?edit.day:iso(day),rows=data.filter(r=>r.day===d).sort((a,b)=>a.no-b.no);
 $('qTitle').textContent='پذیرش‌شدگان این روز ('+fa(rows.length)+' نفر)';$('qNo').textContent='شماره نوبت: '+fa(edit?edit.no:nextNo(d));
 $('queue').replaceChildren(...rows.map(r=>{const li=document.createElement('li'),n=document.createElement('b'),m=document.createElement('span'),t=document.createElement('em');
  n.textContent=fa(r.no);m.textContent=r.name;t.textContent=ST[stOf(r)];t.className='s'+stOf(r);li.append(n,m,t);return li}))}
function draw(){
 numberOld();""")
rep("r.day===iso(day));","r.day===iso(day)).sort((a,b)=>a.day.localeCompare(b.day)||a.no-b.no);")
rep("$('list').replaceChildren(...rows.map((r,i)=>{","const cards=rows.map(r=>{")
rep("n.textContent=fa(i+1);","n.textContent=fa(r.no);")
rep("li.onkeydown=e=>{if(e.key==='Enter')open(r)};return li}));","""li.onkeydown=e=>{if(e.key==='Enter'&&e.target===li)open(r)};
  const v=stOf(r),acts=document.createElement('div');acts.className='acts';
  for(const[to,label]of[[[1,'شروع معاینه']],[[0,'برگشت به انتظار'],[2,'پایان معاینه']],[[1,'برگشت به معاینه']]][v]){const b=document.createElement('button');b.textContent=label;b.className='s'+to;b.onclick=e=>{e.stopPropagation();setSt(r,to)};acts.append(b)}
  li.append(acts);return[v,li]});
 $('list').replaceChildren(...ST.map((name,v)=>{const col=document.createElement('section'),h=document.createElement('h2'),ol=document.createElement('ol'),mine=cards.filter(c=>c[0]===v).map(c=>c[1]);
  col.className='col c'+v;h.textContent=name+' ('+fa(mine.length)+')';ol.append(...mine);col.append(h,ol);return col}));""")
rep(" if(!rows.length){const li=document.createElement('li');li.textContent=q?'نامی پیدا نشد.':'برای این روز هنوز کسی ثبت نشده.';$('list').append(li)}"," if(!rows.length){const p=document.createElement('p');p.textContent=q?'نامی پیدا نشد.':'برای این روز هنوز کسی ثبت نشده.';$('list').prepend(p)}")
rep('<ol id="list"></ol>','<div id="list"></div>')
rep('<h3 id="ftitle"></h3>','<h3 id="ftitle"></h3><p id="qNo"></p>')
rep('<p id="err" class="del" role="alert"></p>','<div class="card" id="qCard"><b id="qTitle"></b><ol id="queue"></ol></div><p id="err" class="del" role="alert"></p>')
rep("</style>","""#list{display:grid!important;grid-template-columns:1fr!important;gap:12px;align-items:start}#list>p{grid-column:1/-1;margin:0;text-align:center}
.col{border-radius:16px;padding:8px;border-top:5px solid var(--c);background:color-mix(in srgb,var(--c) 10%,transparent)}
.col h2{margin:0 4px 8px;color:var(--c)}.col ol{margin:0}#list .col li{margin:0 0 8px;flex-wrap:wrap}.col li>span{font-size:.85em}
.acts{display:flex;gap:6px}#list .acts{flex-basis:100%;flex:1 0 100%}.acts button{flex:1;min-height:38px;padding:4px;font-size:13px}
.c0,.s0{--c:#b45309}.c1,.s1{--c:#2563eb}.c2,.s2{--c:#15803d}
.acts button{border-color:var(--c);color:var(--c)}
#qNo{margin:0 0 8px;font-weight:700;color:var(--pen)}#queue{max-height:240px;overflow:auto;border-radius:0}#queue li{box-shadow:none;margin:4px 0;padding:6px;cursor:default;background:var(--bg)}#queue li>span{flex:1;font-weight:400}#queue em{background:var(--c)}
@media(min-width:700px){#list{grid-template-columns:repeat(3,minmax(0,1fr))!important}#dlg #qCard{grid-column:1/-1}}
</style>""")
open('index.html','w',encoding='utf-8').write(s)
