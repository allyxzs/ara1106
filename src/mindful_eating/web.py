"""Trilingual night-market page for ARA 1106 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1106 — Mindful Eating Guide</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#f7ead9;
background:radial-gradient(900px 480px at 8% -10%,rgba(198,93,58,.55),transparent),
radial-gradient(820px 520px at 112% 108%,rgba(132,204,22,.22),transparent),
linear-gradient(180deg,#241209,#1d100b 55%,#160b07)}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(247,234,217,.09);border:1px solid rgba(247,234,217,.2);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#f3d9bd;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#e4572e,#f2a65a);color:#2a1206}
.lights{display:flex;justify-content:space-between;padding:6px 10px 0}
.lights i{width:11px;height:11px;border-radius:50%;background:#ffd166;box-shadow:0 0 16px 5px rgba(255,209,102,.55)}
.lights i:nth-child(3n){background:#fb7185;box-shadow:0 0 16px 5px rgba(251,113,133,.5)}
.lights i:nth-child(4n){background:#a3e635;box-shadow:0 0 16px 5px rgba(163,230,53,.45)}
h1{font-size:clamp(30px,5vw,54px);margin:16px 0 4px}.sub{color:#e8c39e;max-width:760px;line-height:1.55}
.card{background:rgba(247,234,217,.07);border:1px solid rgba(247,234,217,.16);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
.kpi{background:rgba(247,234,217,.06);border:1px solid rgba(247,234,217,.14);border-radius:20px;padding:16px}
.kpi b{font-size:32px;display:block;color:#ffd9a8}.kpi span{color:#e8c39e;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.stalls{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:16px}
.stall{cursor:pointer;border-radius:20px;overflow:hidden;background:rgba(247,234,217,.07);border:1px solid rgba(247,234,217,.18);text-align:left;color:#f7ead9;padding:0;font:inherit}
.stall .awning{height:34px;background:repeating-linear-gradient(90deg,#c65d3a 0 26px,#f7ead9 26px 52px);border-bottom:4px solid rgba(0,0,0,.25)}
.stall:nth-child(3n) .awning{background:repeating-linear-gradient(90deg,#7c8a3a 0 26px,#f7ead9 26px 52px)}
.stall:nth-child(4n) .awning{background:repeating-linear-gradient(90deg,#b23a48 0 26px,#f7ead9 26px 52px)}
.stall .body{padding:14px 16px 16px}.stall strong{font-size:18px;display:block;overflow-wrap:anywhere}
.stall small{color:#e8c39e;line-height:1.45;display:block;margin-top:5px}
.stall.sel{outline:3px solid #ffd166;box-shadow:0 0 24px rgba(255,209,102,.35)}
.chip{display:inline-block;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:700;margin:8px 6px 0 0;background:rgba(255,209,102,.16);color:#ffd9a8}
.bar{display:flex;height:30px;border-radius:999px;overflow:hidden;margin:10px 0 6px;border:1px solid rgba(247,234,217,.25)}
.bar i{display:block;height:100%}
.legend{display:flex;flex-wrap:wrap;gap:14px;color:#e8c39e;font-size:14px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media(max-width:860px){.two{grid-template-columns:1fr}}
li{line-height:1.55;margin:8px 0}.note{color:#e8c39e;font-size:14px;line-height:1.6}
.limits{border:1px solid rgba(251,113,133,.55);background:rgba(178,58,72,.16);border-radius:20px;padding:16px 20px;margin-top:18px;line-height:1.6}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(247,234,217,.25);background:#170c06;color:#f7ead9;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#e4572e,#f2a65a);color:#2a1206;cursor:pointer;margin-top:12px}
code{color:#ffd166}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1106 · 127.0.0.1:11060</strong></div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<div class="lights" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card"><h2 data-i18n="balance"></h2><div class="kpis">
<div class="kpi"><span data-i18n="foods"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="groups"></span><b id="k-groups">–</b></div>
<div class="kpi"><span data-i18n="colors"></span><b id="k-colors">–</b></div>
<div class="kpi"><span data-i18n="minimal"></span><b id="k-minimal">–</b></div></div>
<p id="summary" class="note"></p><p id="balance-note" class="note"></p>
<h3 data-i18n="processing"></h3><div class="bar" id="proc-bar"></div><div class="legend" id="proc-legend"></div></section>
<section class="card"><h2 data-i18n="stalls"></h2><p class="note" data-i18n="stallshint"></p>
<div class="stalls" id="stalls"></div>
<div id="detail" class="limits" style="border-color:rgba(255,209,102,.5);background:rgba(255,209,102,.08)"></div></section>
<div class="two">
<section class="card"><h2 data-i18n="swaps"></h2><p class="note" data-i18n="swapshint"></p><ul id="swaps"></ul></section>
<section class="card"><h2 data-i18n="nextsteps"></h2><ul id="steps"></ul></section>
</div>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input" aria-label="JSON"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button>
<p id="msg" class="note"></p></section>
<p class="limits" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Mindful Eating Guide",subtitle:"A terracotta night market of food stalls: see the balance of your plate in plain language — groups, colours and processing — with gentle options to explore, never orders.",balance:"Plate balance",foods:"Foods",groups:"Groups of 7",colors:"Colours",minimal:"Minimally processed",processing:"Processing mix",stalls:"Food stalls",stallshint:"Tap a stall to read its plain-language card.",swaps:"Gentle swap options",swapshint:"Options to explore if they feel easy and enjoyable — not prescriptions.",nextsteps:"Next steps to observe",try:"Guide your own foods",tryhint:"Paste JSON with a foods list (name, category, processing, optional color, fiberRich, satiating) and analyse locally.",analyze:"Analyse",limits:"Honest limits: general information only. This does not replace a health or nutrition professional, makes no diagnosis, prescribes no diet and sets no calorie targets. Individual needs vary; if symptoms persist, seek a professional.",vegetable:"vegetable",fruit:"fruit",protein:"protein",grain:"grain",dairy:"dairy",drink:"drink",snack:"snack",proc_minimal:"minimally processed",proc_processed:"processed",proc_ultra:"ultra-processed",fiber:"fibre-rich",satiating:"satiating",ok:"Guide updated.",err:"Invalid JSON or foods — check name, category and processing."},
pt:{title:"Guia de Alimentação Consciente",subtitle:"Um mercado noturno terracota de bancas de alimentos: veja o equilíbrio do seu prato em linguagem simples — grupos, cores e processamento — com opções gentis para explorar, nunca ordens.",balance:"Equilíbrio do prato",foods:"Alimentos",groups:"Grupos de 7",colors:"Cores",minimal:"Minimamente processados",processing:"Mistura de processamento",stalls:"Bancas de alimentos",stallshint:"Toque numa banca para ler seu cartão em linguagem simples.",swaps:"Opções gentis de troca",swapshint:"Opções para explorar se forem fáceis e prazerosas — não são prescrições.",nextsteps:"Próximos passos de observação",try:"Guie seus próprios alimentos",tryhint:"Cole JSON com uma lista foods (name, category, processing, color, fiberRich e satiating opcionais) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: apenas informação geral. Não substitui profissional de saúde ou nutrição, não faz diagnóstico, não prescreve dieta e não define metas calóricas. As necessidades individuais variam; se os sintomas persistirem, procure um profissional.",vegetable:"vegetal",fruit:"fruta",protein:"proteína",grain:"grão/cereal",dairy:"laticínio",drink:"bebida",snack:"lanche",proc_minimal:"minimamente processado",proc_processed:"processado",proc_ultra:"ultraprocessado",fiber:"rico em fibras",satiating:"saciante",ok:"Guia atualizado.",err:"JSON ou alimentos inválidos — confira name, category e processing."},
es:{title:"Guía de Alimentación Consciente",subtitle:"Un mercado nocturno terracota de puestos de alimentos: mira el equilibrio de tu plato en lenguaje sencillo — grupos, colores y procesamiento — con opciones amables para explorar, nunca órdenes.",balance:"Equilibrio del plato",foods:"Alimentos",groups:"Grupos de 7",colors:"Colores",minimal:"Mínimamente procesados",processing:"Mezcla de procesamiento",stalls:"Puestos de alimentos",stallshint:"Toca un puesto para leer su ficha en lenguaje sencillo.",swaps:"Opciones amables de cambio",swapshint:"Opciones para explorar si resultan fáciles y agradables — no son prescripciones.",nextsteps:"Próximos pasos de observación",try:"Guía tus propios alimentos",tryhint:"Pega JSON con una lista foods (name, category, processing, color, fiberRich y satiating opcionales) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: solo información general. No sustituye a un profesional de la salud o la nutrición, no hace diagnósticos, no prescribe dietas y no fija metas calóricas. Las necesidades individuales varían; si los síntomas persisten, busca a un profesional.",vegetable:"verdura",fruit:"fruta",protein:"proteína",grain:"grano/cereal",dairy:"lácteo",drink:"bebida",snack:"aperitivo",proc_minimal:"mínimamente procesado",proc_processed:"procesado",proc_ultra:"ultraprocesado",fiber:"rico en fibra",satiating:"saciante",ok:"Guía actualizada.",err:"JSON o alimentos no válidos — revisa name, category y processing."}};
let lang=localStorage.getItem("ara1106-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0,currentFoods=null;
const PCOL={minimal:"#84cc16",processed:"#fbbf24",ultra:"#e4572e"};
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang],b=d.plate_balance;
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-groups").textContent=b.categories_present.length+"/7";
 document.getElementById("k-colors").textContent=b.color_count;
 document.getElementById("k-minimal").textContent=b.processing_share_pct.minimal+"%";
 document.getElementById("summary").textContent=d.summary;
 document.getElementById("balance-note").textContent=b.balance;
 document.getElementById("proc-bar").innerHTML=["minimal","processed","ultra"].map(p=>
  '<i style="width:'+b.processing_share_pct[p]+"%;background:"+PCOL[p]+'"></i>').join("");
 document.getElementById("proc-legend").innerHTML=["minimal","processed","ultra"].map(p=>
  "<span>● "+esc(t["proc_"+p])+" "+b.processing_share_pct[p]+"%</span>").join("");
 document.getElementById("stalls").innerHTML=d.foods.map((f,i)=>
  '<button class="stall'+(i===sel?" sel":"")+'" data-i="'+i+'"><span class="awning" style="display:block"></span><span class="body" style="display:block"><strong>'+esc(f.name)+"</strong><small>"+
  esc(t[f.category])+" · "+esc(t["proc_"+f.processing])+(f.color?" · "+esc(f.color):"")+"</small>"+
  (f.fiberRich?'<span class="chip">'+esc(t.fiber)+"</span>":"")+
  (f.satiating?'<span class="chip">'+esc(t.satiating)+"</span>":"")+"</span></button>").join("");
 const f=d.foods[Math.min(sel,d.foods.length-1)];
 document.getElementById("detail").innerHTML="<strong>"+esc(f.name)+"</strong> — "+esc(f.card)+
  "<br>"+esc(f.processing_note)+(f.notes.length?"<br>"+f.notes.map(esc).join(" "):"");
 document.getElementById("swaps").innerHTML=d.gentle_swaps.map(s=>"<li><code>"+esc(s.code)+"</code> "+esc(s.text)+"</li>").join("");
 document.getElementById("steps").innerHTML=d.next_steps.map(s=>"<li>"+esc(s.text)+"</li>").join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
async function load(body){const r=await fetch("/api/guide",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 if(!r.ok)throw 0; return r.json();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=async()=>{lang=b.dataset.lang;
 localStorage.setItem("ara1106-lang",lang);apply();
 if(currentFoods){try{data=await load({foods:currentFoods,lang:lang});render();}catch(e){}}});
document.getElementById("run").onclick=async()=>{try{const parsed=JSON.parse(document.getElementById("input").value);
 const foods=parsed.foods||parsed.alimentos; data=await load({foods:foods,lang:lang});
 currentFoods=foods; sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo?lang="+lang).then(r=>r.json()).then(d=>{data=d;
 currentFoods=d.foods.map(f=>({name:f.name,category:f.category,processing:f.processing,color:f.color,fiberRich:f.fiberRich,satiating:f.satiating}));
 document.getElementById("input").value=JSON.stringify({foods:currentFoods},null,2);apply();});
apply();
</script></body></html>
"""
