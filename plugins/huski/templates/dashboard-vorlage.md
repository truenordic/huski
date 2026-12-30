# Dashboard-Vorlage (HTML)

Diese Datei enthält die feste HTML-Vorlage des HusKI-Dashboards. Verwendung: den gesamten Inhalt des Codeblocks unten **unverändert** übernehmen (ohne die Zeilen mit den Zäunen), nur den JSON-Inhalt im Block `<script id="data">` ersetzen und das Ergebnis als `HusKI/dashboard.html` speichern. Einzelheiten im Skill `huski-dashboard`.

~~~~html
<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="huski-vorlage" content="0.9.51">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HusKI · Übersicht</title>
<meta name="claude:search" content="Vermieter-Dashboard von HusKI für mehrere Immobilien. Zeigt Quellen, acht Helfer und deren Ergebnisse als animierten Fluss, eine Monatsbilanz, ein Live-Protokoll, offene Punkte, WEG-Beschlüsse und Mieteingänge, mit Auswahl nach Objekt und Mietvertrag und einem Knopf Frag HusKI. Im True-Nordic-Design.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500&family=Schibsted+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --paper:#f3f7f9;--surface:#fff;--ink:#0c1029;--muted:#545a6f;--faint:#666c83;--line:#e2e7ed;--panel:#eef4f7;
  --fjord:#006b54;--fjord-soft:#e1f6ef;--nord:#04d9a6;--violet:#7a68e6;--sky2:#2f9fd6;
  --good:#006b54;--warn:#8a5a10;--crit:#c2453b;--good-soft:#e1f6ef;--warn-soft:#f8ecd8;--crit-soft:#f8e2df;
  --shadow:0 1px 2px rgba(12,16,41,.04),0 10px 30px -16px rgba(12,16,41,.22);
  --display:"Schibsted Grotesk","Helvetica Neue",Arial,sans-serif;--serif:Fraunces,Georgia,serif;
  --ui:"Schibsted Grotesk","Helvetica Neue",Arial,sans-serif;--r:18px;
  --sky:radial-gradient(60% 55% at 15% 10%,rgba(4,217,166,.22),transparent 70%),radial-gradient(55% 50% at 90% 90%,rgba(122,104,230,.14),transparent 70%),radial-gradient(50% 50% at 85% 15%,rgba(47,159,214,.16),transparent 70%),linear-gradient(180deg,#eaf2f6,#f6f9fb)}
*{box-sizing:border-box}html,body{margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--ui);font-size:15px;line-height:1.45;-webkit-font-smoothing:antialiased}
button,select{font:inherit;color:inherit}button{cursor:pointer}
.wrap{max-width:1180px;margin:0 auto;padding:30px 18px 60px;display:flex;flex-direction:column;gap:30px}
@media(min-width:1000px){.wrap{padding:44px 36px 70px;gap:36px}}
.eyebrow,h2,.cap,.tile .k{font-size:14px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:600;margin:0}
h1{font-family:var(--display);font-weight:500;font-size:clamp(38px,6vw,72px);line-height:.98;margin:14px 0 0;letter-spacing:-.05em}
h1 em{font-style:normal;color:var(--muted)}
.brand{font-family:var(--ui);font-weight:600;letter-spacing:-.01em;font-size:15px;color:var(--ink)}.brand b{color:var(--fjord)}
header{position:relative;overflow:hidden;border-radius:24px;background:var(--sky);padding:24px clamp(20px,3vw,36px) 64px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}header>*{position:relative;z-index:1}header .mtn{position:absolute;left:0;right:0;bottom:0;width:100%;height:70px;z-index:0}header .aur{position:absolute;inset:0;z-index:0;opacity:.55;background:repeating-linear-gradient(90deg,rgba(4,217,166,.0) 0 6px,rgba(4,217,166,.16) 7px 9px);-webkit-mask-image:linear-gradient(transparent,#000 30%,transparent 80%);mask-image:linear-gradient(transparent,#000 30%,transparent 80%)}.top{display:flex;align-items:center;gap:10px}.top svg{width:34px;height:18px}.top .tn{font-weight:600;letter-spacing:.18em;font-size:14px}.top .sep{width:1px;height:16px;background:var(--line)}
.brief{color:var(--muted);margin:12px 0 0;max-width:60ch}
.hright{display:flex;flex-direction:column;align-items:flex-end;gap:12px}
.picker{display:flex;align-items:center;gap:10px}
.picker select{font-weight:500;appearance:none;-webkit-appearance:none;background:var(--surface) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%235A6B75' stroke-width='1.6'/%3E%3C/svg%3E") right 14px center no-repeat;border:1px solid var(--line);border-radius:999px;padding:10px 40px 10px 16px;font-weight:600;font-size:14px;box-shadow:var(--shadow);min-width:230px}
.big{text-align:right}.big small{display:block;font-size:14px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:600}
.big b{display:block;font-family:var(--display);font-weight:500;letter-spacing:-.04em;font-size:clamp(34px,5vw,52px);line-height:1.02;color:var(--fjord);margin-top:6px}
.big span{font-size:14px;color:var(--muted)}
@media(max-width:760px){.hright{align-items:stretch;width:100%}.big{text-align:left}.picker select{font-weight:500;width:100%}}
.sec{display:flex;flex-direction:column;gap:14px;min-width:0}
.sechead{display:flex;align-items:baseline;justify-content:space-between;gap:12px}.sechead small{color:var(--muted);font-size:14px}
.card{background:var(--surface);border-radius:var(--r);box-shadow:var(--shadow)}
.home{display:flex;flex-direction:column;gap:30px}
@media(min-width:1000px){.home{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:40px;align-items:start}.col{display:flex;flex-direction:column;gap:36px;min-width:0}}
@media(max-width:999px){.col{display:contents}}
/* Systembild */
.flow{position:relative;padding:22px 16px 10px;overflow:hidden}
.flow .cols{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.25fr) minmax(0,.85fr);column-gap:clamp(24px,7vw,72px);align-items:center;position:relative;z-index:1}
.flow .colm{display:flex;flex-direction:column;gap:10px}
.node{display:flex;align-items:center;gap:7px;border:1px solid var(--line);background:var(--surface);border-radius:11px;padding:8px 9px;font-size:14px;font-weight:500;line-height:1.2;text-align:left;width:100%;transition:border-color .18s,transform .18s,opacity .2s}
.node:hover{border-color:var(--fjord);transform:translateY(-1px)}
.node.off{opacity:.55;border-style:dashed}
.node.agent{display:block;border:0;color:#fff;padding:11px 12px;border-radius:14px;background:linear-gradient(150deg,#1f2654,#0c1029);box-shadow:0 12px 24px -14px rgba(12,16,41,.8)}
.node.agent .an{font-weight:600;font-size:14px}.node.agent .as{font-size:14px;opacity:.75;margin-top:2px}
.node.agent .ar{display:flex;align-items:center;gap:6px;font-size:14px;margin-top:7px;padding-top:7px;border-top:1px solid rgba(255,255,255,.2)}
.node.agent.idle{background:var(--surface);color:var(--ink);box-shadow:none;border:1px dashed var(--muted)}
.node.agent.idle .ar{border-top-color:var(--line)}
.dot{width:8px;height:8px;border-radius:50%;display:inline-block;flex:none}
.dot.good{background:var(--good)}.dot.warn{background:var(--warn)}.dot.crit{background:var(--crit)}.dot.off{background:var(--line)}
.node.agent .dot.good{background:var(--nord);box-shadow:0 0 0 3px rgba(4,217,166,.25);animation:pulse 2.4s ease-in-out infinite}
@keyframes pulse{0%,100%{box-shadow:0 0 0 3px rgba(143,227,188,.22)}50%{box-shadow:0 0 0 6px rgba(143,227,188,.05)}}
.ic{flex:none;width:15px;height:15px;color:var(--fjord)}.ic svg{width:15px;height:15px;stroke:currentColor;fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.flow svg.net{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.flow svg.net path{fill:none;stroke:var(--line);stroke-width:1.4}
.flow svg.net path.live{stroke:var(--nord);opacity:.55;stroke-width:1.5}
.flow svg.net circle{fill:var(--nord)}.flow svg.net circle.halo{opacity:.18}
.cols.dim .node:not(.hl){opacity:.35}.flow svg.net.dim path:not(.hl){opacity:.12}.flow svg.net.dim path.hl{stroke:var(--fjord);opacity:1;stroke-width:2}
.flowhint{font-size:14px;color:var(--muted);margin:12px 2px 0;position:relative;z-index:1}
@media(max-width:520px){.flow .cols{column-gap:18px}.node{font-size:14px;padding:7px 6px}.node.agent .an{font-size:14px}}
/* Kacheln */
.tml{padding:4px 16px}.tm{border-top:1px solid var(--line,#e6ebef)}.tm:first-child{border-top:0}.tm summary{list-style:none;display:flex;align-items:center;gap:14px;padding:12px 0;cursor:pointer}.tm summary::-webkit-details-marker{display:none}.td{display:flex;flex-direction:column;align-items:center;min-width:42px;font-size:14px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}.td b{font-size:20px;line-height:1.1;color:var(--ink,#0c1029);letter-spacing:0}.tt2{flex:1;font-size:14px}.tt2 small{display:block;color:var(--muted);font-size:14px;margin-top:2px}.tm p{margin:0 0 10px 56px;font-size:14px;color:var(--muted)}.tm p b{color:var(--ink,#0c1029);font-weight:600}.tm p.q{font-size:14px}
.tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.tile{position:relative;text-align:left;border:0;padding:16px 16px 14px;display:flex;flex-direction:column;gap:4px;min-height:118px;transition:transform .2s,box-shadow .2s}
.tile:hover{transform:translateY(-2px)}
.tile .k{display:flex;justify-content:space-between;align-items:center}
.tile .v{font-family:var(--display);font-weight:500;font-size:48px;line-height:1;letter-spacing:-.04em;margin-top:2px}
.tile .h{font-size:14px;color:var(--muted);margin-top:auto}
.tile.att::after{content:"";position:absolute;left:16px;right:16px;top:0;height:2px;border-radius:2px;background:var(--warn)}.tile.att.crit::after{background:var(--crit)}
/* Ergebnis-Tabs */
.tabs{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:7px 14px;font-size:14px;font-weight:600;color:var(--muted);transition:all .18s}
.tab[aria-selected=true]{background:var(--ink);border-color:var(--ink);color:#fff}
.tab i{font-style:normal;opacity:.7;margin-left:6px}
.list{display:flex;flex-direction:column;border-top:1px solid var(--line)}
.row{border-bottom:1px solid var(--line);padding:13px 2px;display:flex;gap:14px;align-items:flex-start}
.row .body{flex:1;min-width:0}.row .title{font-weight:500;font-size:15px;overflow-wrap:anywhere}
.row .meta{font-size:14px;color:var(--muted);margin-top:3px}
.row .side{flex:none;font-size:14px;color:var(--muted);text-align:right;white-space:nowrap}
.chip{display:inline-block;font-size:14px;padding:2px 9px;border-radius:999px;background:var(--fjord-soft);color:var(--fjord);font-weight:500;white-space:nowrap;margin-right:6px}
.chip.warn{background:var(--warn-soft);color:var(--warn)}.chip.crit{background:var(--crit-soft);color:var(--crit)}.chip.good{background:var(--good-soft);color:var(--good)}
.empty{padding:18px 4px;color:var(--muted);font-size:14px}
/* Objekte */
.objs{display:flex;flex-direction:column;border-top:1px solid var(--line)}
.obj{text-align:left;border:0;border-bottom:1px solid var(--line);background:transparent;padding:16px 4px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 14px;width:100%;transition:background .18s,padding .18s}
.obj:hover{background:color-mix(in srgb,var(--surface) 70%,transparent);padding-left:10px;padding-right:10px}
.obj .name{font-weight:600;font-size:16.5px;display:flex;align-items:center;gap:9px}
.obj .sub{grid-column:1/2;font-size:14px;color:var(--muted)}
.obj .cnt{font-size:14px;color:var(--muted);text-align:right;white-space:nowrap}
.obj .bar{grid-column:1/3;height:3px;border-radius:2px;background:var(--line);overflow:hidden}.obj .bar i{display:block;height:100%;background:var(--good)}
.obj .bar i.warn{background:var(--warn)}.obj .bar i.crit{background:var(--crit)}
/* Zahlungen */
.pay{padding:6px 18px}
.pay .r{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;padding:11px 0;border-top:1px solid var(--line);font-size:14px}
.pay .r:first-child{border-top:0}.pay .r small{color:var(--muted);font-size:14px;display:block}
.pay .r .bar{grid-column:1/3;height:4px;border-radius:2px;background:var(--line);overflow:hidden}.pay .r .bar i{display:block;height:100%;background:var(--good)}
.foot{font-size:14px;color:var(--muted);border-top:1px solid var(--line);padding-top:16px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
.enter>*{animation:rise .42s cubic-bezier(.2,.7,.2,1) both}
@keyframes rise{from{opacity:.25;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.flow svg.net circle{display:none}}
.qst{margin-left:auto;display:inline-flex;align-items:center;gap:5px;font-size:14px;font-weight:600;color:var(--good);white-space:nowrap}
.qst.pend{color:var(--crit)}.lat{width:9px;height:12px;flex:none}
.node .nl{display:flex;flex-direction:column;min-width:0}.node .nl small{font-size:14px;color:var(--muted);font-weight:500;margin-top:2px}
.node.out .cnt{margin-left:auto;font-weight:600;font-size:18px;line-height:1;color:var(--fjord);letter-spacing:-.03em}
.node.agent{padding:9px 11px}.node.agent .an{display:flex;justify-content:space-between;gap:8px}.node.agent .an i{font-style:normal;font-weight:500;font-size:14px;opacity:.75}
.node.sel{outline:2px solid var(--fjord);outline-offset:2px}
.pickers{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.det{padding:20px 20px 14px}.det h3{font-family:var(--display);font-weight:500;letter-spacing:-.03em;font-size:30px;line-height:1.1;margin:6px 0 4px}
.det .lead{color:var(--muted);font-size:14px;margin:0 0 12px}
.kv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:8px 0 14px}
.kv div{background:var(--panel);border-radius:12px;padding:10px 12px}.kv small{display:block;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:600}
.kv b{display:block;font-family:var(--display);font-weight:500;letter-spacing:-.03em;font-size:24px;margin-top:2px}
.tb{width:100%;border-collapse:collapse;font-size:14px}
.tb td{padding:9px 2px;border-top:1px solid var(--line)}.tb td:last-child{text-align:right;white-space:nowrap}.tb td small{color:var(--muted);display:block;font-size:14px}
.tb tr.sum td{border-top:1.5px solid var(--ink);font-weight:600}
.steps{margin:6px 0 0;padding:0;list-style:none;display:grid;gap:8px}.steps li{display:flex;gap:10px;font-size:14px}.steps li:before{content:"✓";color:var(--good);font-weight:700}
@media(max-width:600px){.kv{grid-template-columns:1fr 1fr}}
.ro{font-size:14px;letter-spacing:.14em;text-transform:uppercase;opacity:.6;font-weight:600;margin-top:1px}
.flow{padding:26px clamp(16px,3vw,32px) 12px}
@media(min-width:1000px){.flow .cols{grid-template-columns:minmax(0,.8fr) minmax(0,2fr) minmax(0,1fr);column-gap:80px}.flow .colm.ag{display:grid;grid-template-columns:1fr 1fr;gap:10px}.flow .colm.ag .cap{grid-column:1/-1}}
.node.out{padding:10px 12px}.node .nl{font-weight:600}
@media(max-width:700px){
.flow .cols{display:flex;flex-direction:column;gap:20px;align-items:stretch}
.flow .colm{display:grid;grid-template-columns:1fr 1fr;gap:8px}.flow .colm .cap{grid-column:1/-1}
.flow .colm.ag{grid-template-columns:1fr}
.flow svg.net{display:none}.node{font-size:14px}
.node.agent .as{display:none}
.top{flex-wrap:wrap}.top .tn{font-size:14px}.top .eyebrow{flex-basis:100%;margin:2px 0 0!important}
}
.bil{background:var(--ink);color:#fff;border-radius:22px;padding:22px clamp(20px,3vw,32px);display:grid;grid-template-columns:minmax(0,1.3fr) repeat(4,minmax(0,1fr));gap:18px;align-items:center;position:relative;overflow:hidden}
.bil:before{content:"";position:absolute;inset:0;background:radial-gradient(40% 120% at 0% 0%,rgba(4,217,166,.28),transparent 70%),radial-gradient(40% 120% at 100% 100%,rgba(122,104,230,.22),transparent 70%)}
.bil>*{position:relative}.bil h2{color:#9aa3c0}.bil .t{font-size:clamp(20px,2.4vw,26px);font-weight:500;letter-spacing:-.03em;line-height:1.15;margin-top:6px}
.bil .s b{display:block;font-size:clamp(30px,3.6vw,44px);font-weight:500;letter-spacing:-.05em;line-height:1;color:var(--nord)}.bil .s span{font-size:14px;color:#c9cfe0}
@media(max-width:900px){.bil{grid-template-columns:1fr 1fr}.bil .h{grid-column:1/-1}}
.av{flex:none;width:30px;height:30px;border-radius:50%;background:var(--nord);color:var(--ink);display:grid;place-items:center;font-weight:700;font-size:14px}
.node.agent.idle .av{background:var(--panel);color:var(--muted)}
.node.agent .hd{display:flex;align-items:center;gap:9px}.node.agent .hd .an{font-size:15px}
.feed .row{align-items:center}.feed .av{width:34px;height:34px}
.feed .row:first-child .dot{animation:ping 2s ease-out infinite}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(4,217,166,.55)}100%{box-shadow:0 0 0 12px rgba(4,217,166,0)}}
.live{display:inline-flex;align-items:center;gap:6px;font-size:14px;color:var(--fjord);font-weight:600}.live:before{content:"";width:7px;height:7px;border-radius:50%;background:var(--nord);animation:pulse 2s infinite}
.chip.plain{background:transparent;border:1px solid var(--line);color:var(--muted)}
.node.agent .rn{font-weight:400;opacity:.65}.node.agent .ar{margin-top:8px}
/* Ton-in-Ton statt Nachtblau */
h1{font-size:clamp(28px,3.4vw,42px)!important;letter-spacing:-.035em!important;margin-top:10px!important}
.big b{font-size:clamp(28px,3.2vw,40px)!important;font-variant-numeric:normal!important;letter-spacing:-.01em!important}
.tile .v,.kv b,.bil .s b{font-variant-numeric:normal!important}
.bil{background:linear-gradient(100deg,#e3f6ef,#eef4f7 60%,#ece9fb)!important;color:var(--ink)!important;border:1px solid #d5ece4;grid-template-columns:auto repeat(4,minmax(0,1fr))!important;padding:18px clamp(20px,3vw,32px)!important}
.bil:before{display:none}.bil h2{color:var(--muted)!important;white-space:nowrap}
.bil .s b{font-size:clamp(24px,2.6vw,32px)!important;color:var(--fjord)!important;letter-spacing:-.01em!important}.bil .s span{color:var(--muted)!important}
@media(max-width:900px){.bil{grid-template-columns:1fr 1fr!important}}
.node.agent{background:linear-gradient(150deg,#eaf8f3,#f4f8fb)!important;color:var(--ink)!important;border:1px solid #cfe9df!important;box-shadow:0 6px 18px -14px rgba(0,135,106,.6)!important}
.node.agent .ar{border-top-color:#d5ece4!important}
.node.agent .dot.good{background:var(--fjord)!important;box-shadow:0 0 0 3px rgba(4,217,166,.25)!important}
.node.agent.idle{background:var(--surface)!important;border:1px dashed #b9c3cc!important;box-shadow:none!important}
.node.agent:hover{border-color:var(--fjord)!important}
.aic{flex:none;width:28px;height:28px;border-radius:9px;background:#fff;border:1px solid #cfe9df;display:inline-grid;place-items:center;color:var(--fjord)}
.aic svg{width:60%;height:60%;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.node.agent .an{display:flex;align-items:center;gap:9px;justify-content:flex-start!important}.node.agent.idle .aic{color:var(--muted);border-color:var(--line)}
.feed .row:first-child .aic{animation:ping 2s ease-out infinite}
.tile .v{letter-spacing:-.02em!important}
.pcb{display:inline-grid;place-items:center;margin-left:auto;color:var(--muted)}.flowhint .pcb{margin:0 2px;vertical-align:-3px}.pc{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round}
header{display:grid!important;grid-template-columns:minmax(0,1fr) auto;align-items:end}
.hright{align-items:flex-end}.pickers{flex-direction:column;align-items:stretch;gap:8px}
.picker select{min-width:240px;width:100%}header{align-items:start!important}.hright{align-self:start}
@media(max-width:760px){header{grid-template-columns:1fr}.hright{align-items:stretch}.pickers{flex-direction:column}}
/* Kontrast angehoben */
:root{--muted:#464c62;--line:#d6dee6;--fjord:#00775d}
header{background:radial-gradient(60% 70% at 12% 0%,rgba(4,217,166,.42),transparent 70%),radial-gradient(50% 70% at 92% 100%,rgba(122,104,230,.28),transparent 70%),radial-gradient(45% 60% at 80% 0%,rgba(47,159,214,.30),transparent 70%),linear-gradient(180deg,#e2eef4,#f3f8fa)!important}
header .mtn path:first-child{fill:#cfdbe4}
.bil{background:linear-gradient(100deg,#c9efe1,#e3f1f4 55%,#e2ddfa)!important;border-color:#a9dcc9!important}
.bil .s b{color:#006a52!important}.bil h2{color:#3b4157!important}
.node.agent{background:linear-gradient(150deg,#d9f3e9,#eef7fa)!important;border-color:#a9dcc9!important;box-shadow:0 8px 20px -14px rgba(0,119,93,.7)!important}
.aic{border-color:#a9dcc9}
.flow svg.net path.live{stroke:#04c497;opacity:.75}
.node{border-color:#cfd8e1}
.tile .v{color:var(--ink)}
.bil{grid-template-columns:repeat(4,minmax(0,1fr))!important}@media(max-width:700px){.bil{grid-template-columns:1fr 1fr!important}}
.kv.sm b{font-size:16px;letter-spacing:-.01em;line-height:1.3;margin-top:4px}
.det h3{font-size:22px!important;margin:4px 0 2px!important}.det h3 .aic{width:30px!important;height:30px!important}.kv.sm b{font-size:14px!important;font-weight:500}.kv.sm div{padding:8px 10px}
.fab{position:fixed;right:max(22px,calc((100vw - 1180px)/2 + 36px));bottom:22px;z-index:20;display:flex;align-items:center;gap:10px;border:0;border-radius:999px;padding:8px 18px 8px 8px;background:var(--ink);color:#fff;font-weight:600;font-size:14px;box-shadow:0 14px 30px -12px rgba(12,16,41,.55);transition:transform .15s}
.fab:hover{transform:translateY(-2px)}.fab .mic{width:40px;height:40px;border-radius:50%;background:var(--nord);display:grid;place-items:center;position:relative}
.fab .mic:after{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid var(--nord);opacity:.5;animation:fabp 2.4s ease-out infinite}
@keyframes fabp{from{transform:scale(.9);opacity:.6}to{transform:scale(1.3);opacity:0}}
.fab svg{width:20px;height:20px;fill:none;stroke:var(--ink);stroke-width:2;stroke-linecap:round}
.ask{position:fixed;right:max(22px,calc((100vw - 1180px)/2 + 36px));bottom:90px;z-index:21;width:min(380px,calc(100vw - 44px));background:var(--surface);border:1px solid var(--line);border-radius:20px;box-shadow:0 24px 60px -20px rgba(12,16,41,.45);padding:18px 18px 16px}
.ask[hidden]{display:none}.ask h3{margin:0 0 4px;font-size:18px;letter-spacing:-.02em}.ask p{margin:0 0 12px;font-size:14px;color:var(--muted)}
.ask .q{display:block;width:100%;text-align:left;border:1px solid var(--line);background:var(--paper);border-radius:12px;padding:10px 12px;margin-bottom:8px;font-size:14px;color:var(--ink);text-decoration:none}
.ask .q:hover{border-color:var(--fjord)}.ask .go{display:flex;justify-content:center;align-items:center;gap:8px;background:var(--fjord);color:#fff;border-radius:999px;padding:11px;font-weight:600;text-decoration:none;margin-top:4px}
.ask textarea{width:100%;min-height:64px;border:1px solid var(--line);border-radius:12px;padding:10px 12px;font:inherit;font-size:16px;resize:vertical;margin-bottom:8px;background:var(--surface);color:var(--ink)}
.ask .x{position:absolute;top:10px;right:12px;border:0;background:none;font-size:20px;color:var(--muted)}
.ask small{display:block;margin-top:10px;font-size:14px;color:var(--muted)}
.ask .log{max-height:min(46vh,360px);overflow:auto;display:flex;flex-direction:column;gap:8px;margin:0 0 10px}.ask .log:empty{display:none}
.ask .b{padding:9px 12px;border-radius:14px;font-size:14px;line-height:1.5;white-space:pre-wrap;max-width:92%}
.ask .b.u{align-self:flex-end;background:var(--fjord);color:#fff;border-bottom-right-radius:4px}
.ask .b.a{align-self:flex-start;background:var(--paper);border:1px solid var(--line);border-bottom-left-radius:4px}
.ask .b.e{align-self:flex-start;background:none;color:var(--muted);font-size:14px;padding:0 2px}
.ask .row{display:flex;gap:8px;align-items:flex-end}.ask .row textarea{margin:0;min-height:46px;flex:1}
.ask .ib{flex:none;width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:var(--surface);display:grid;place-items:center;cursor:pointer}
.ask .ib svg{width:20px;height:20px;fill:none;stroke:var(--ink);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ask .ib.send{background:var(--fjord);border-color:var(--fjord)}.ask .ib.send svg{stroke:#fff}
.ask .ib.on{background:var(--nord);border-color:var(--nord);animation:fabp2 1.2s ease-in-out infinite}
@keyframes fabp2{50%{box-shadow:0 0 0 6px rgba(4,217,166,.25)}}
.ask [hidden]{display:none!important}.ask .opts{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:10px;font-size:14px;color:var(--muted)}
.ask .opts label{display:flex;align-items:center;gap:6px;cursor:pointer}.ask .opts a{color:var(--muted)}
.ask .chips{display:flex;flex-direction:column}.ask .q{cursor:pointer;font:inherit}
@media(max-width:600px){.fab span.t{display:none}.fab{padding:6px}}
.bil .s{text-align:center}
.flow .cap{text-align:center}
a.row{color:inherit;text-decoration:none;cursor:pointer}a.row:hover{background:var(--panel)}
.row.op{cursor:pointer}.row.op:hover{background:var(--panel)}.row.op .chev{color:var(--faint);font-size:14px;margin-left:8px}
.row.op.done .title{text-decoration:line-through;color:var(--faint)}.row.op.done{opacity:.75}
.opd{margin-top:12px;padding:14px 16px;border-radius:14px;background:var(--panel);display:grid;gap:10px;cursor:default}
.opd b{display:block;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);font-weight:600}.opd p{margin:3px 0 0;font-size:14px;line-height:1.5}.opd .mut,.opb .mut{color:var(--muted)}
.opb{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:4px}.opb .mut{font-size:14px}
.ob{display:inline-flex;align-items:center;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:8px 14px;font-size:14px;font-weight:600;text-decoration:none;color:var(--ink)}
.ob{cursor:pointer;font-family:inherit}button.cb{cursor:pointer}.laterf{display:inline-flex;flex-wrap:wrap;gap:8px;align-items:center}.laterf input{font:inherit;padding:6px 8px;border:1px solid var(--line);border-radius:10px;margin-left:6px}
#fbm{position:fixed;inset:0;z-index:9998;display:flex;align-items:center;justify-content:center}#fbm .fbbg{position:absolute;inset:0;background:rgba(12,16,41,.45)}#fbm .fbbox{position:relative;background:#fff;border-radius:20px;padding:24px;width:min(520px,92vw);max-height:90vh;overflow:auto;box-shadow:0 20px 60px rgba(12,16,41,.3)}#fbm h3{margin:0 0 6px;font-size:20px}#fbm label{display:block;font-weight:600;font-size:14px;margin-top:14px}#fbm textarea,#fbm input,#fbm select{display:block;width:100%;box-sizing:border-box;margin-top:6px;font:inherit;font-weight:400;padding:8px 10px;border:1px solid var(--line);border-radius:10px}#fbm .fbact{display:flex;justify-content:flex-end;gap:10px;margin-top:18px}
.ob:hover{border-color:var(--fjord)}.ob.pri{background:var(--fjord);border-color:var(--fjord);color:#fff}
.runwrap{display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:flex-end}.ob.runall{padding:9px 18px;font-size:14px;white-space:nowrap;box-shadow:0 6px 16px -8px rgba(0,135,106,.7)}.ob.runall:hover{filter:brightness(1.08)}
.node.agent .an{display:flex;align-items:center;justify-content:flex-start;gap:8px}
.node.agent .an .anm{white-space:nowrap}
.node.agent .ast{display:inline-flex;align-items:center;gap:5px;font-size:14px;font-weight:600;white-space:nowrap}
.node.agent .ast .lvt:empty{display:none}
.node.agent .an .pcb{margin-left:auto}
.node.agent .ar{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;line-height:1.35}.ob[role=button]{cursor:pointer;user-select:none}
@keyframes lvb{0%,100%{opacity:1}50%{opacity:.25}}
.node.agent.lv-run .dot{background:#f5b301!important;box-shadow:0 0 0 4px rgba(245,179,1,.3)!important;animation:lvb 1s ease-in-out infinite!important}
.node.agent.lv-wait .dot{background:#f07c00!important;box-shadow:0 0 0 4px rgba(240,124,0,.3)!important;animation:lvb .7s ease-in-out infinite!important}
.node.agent.lv-err .dot{background:#d64545!important;animation:none!important}
.node.agent.lv-run,.node.agent.lv-wait{border-color:#f5b301!important}
.node.agent .lvt{font-weight:600}.node.agent.lv-wait .lvt{color:#b35900}.node.agent.lv-err .lvt{color:#b32d2d}
.ob.runall.lv-run{background:#f5b301;border-color:#f5b301;color:#0c1029;animation:lvb 1.6s ease-in-out infinite}
#livebar{position:fixed;left:50%;transform:translateX(-50%);top:12px;z-index:60;max-width:min(94vw,640px);padding:9px 16px;border-radius:12px;cursor:pointer;font:600 14px/1.35 'Schibsted Grotesk',system-ui,sans-serif;color:#0c1029;background:#fff6d6;border:1px solid #f5b301;box-shadow:0 10px 30px -12px rgba(12,16,41,.45)}
.mteam,.mres,.mback{display:none}@media(max-width:700px){.flow,.runwrap .runall,.runwrap small{display:none!important}.mteam,.mres{display:block}.mback{display:inline-block;border:0;background:none;color:var(--fjord);font:600 14px/1 inherit;padding:4px 0;cursor:pointer}.wrap{padding-bottom:110px}.mteam{padding:14px 14px 16px}.mtsum{list-style:none;display:flex;align-items:center;gap:10px;font-size:15px;padding:4px 2px 12px;border-bottom:1px solid var(--line);cursor:pointer}.mtsum::-webkit-details-marker{display:none}.mts{flex:1;display:flex;flex-direction:column;gap:2px}.mts small{color:var(--warn);font-size:14px;font-weight:600}.chev{color:var(--muted);transition:transform .2s}.mtall[open] .chev{transform:rotate(180deg)}.mta{border-bottom:1px solid var(--line)}.mta summary{list-style:none;display:flex;align-items:center;gap:10px;padding:10px 2px;cursor:pointer}.mta summary::-webkit-details-marker{display:none}.mtn{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}.mtn b{font-size:15px}.mtn small{color:var(--muted);font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mtd{padding:0 2px 12px 38px;font-size:14px;line-height:1.45}.mtd p{margin:0 0 8px}.mtd .q{color:var(--muted);font-size:14px}.mtq{display:flex;flex-wrap:wrap;gap:6px 14px;padding:12px 2px;font-size:14px;color:var(--muted)}.mtq span{display:inline-flex;align-items:center;gap:5px}.mrun{display:block!important;text-align:center;margin-top:4px}.mres{padding:2px 0;margin-top:12px}.mr{display:flex;width:100%;align-items:center;gap:10px;padding:13px 16px;background:none;border:0;border-bottom:1px solid var(--line);font:inherit;font-size:15px;text-align:left;color:var(--ink);cursor:pointer}.mr:last-child{border-bottom:0}.mr span{flex:1}.mr b{color:var(--fjord);font-weight:700;white-space:nowrap}.mr i{font-style:normal;color:var(--muted)}.ford div{flex-direction:column!important;gap:2px}.ford span{white-space:normal!important}#livebar{top:8px;font-size:14px}}.ford2{margin:14px 0 4px;border-radius:12px;background:var(--fjord-soft);padding:12px 14px}.ford2 .fh{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px}.ford2 .fh b{font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:var(--fjord)}.ford2 .fh span{font-weight:700;color:var(--fjord)}.frh,.fr summary{display:grid;grid-template-columns:minmax(0,1fr) 98px 78px 170px 104px;gap:10px;align-items:center}.frh{font-size:14px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);padding:6px 0;border-bottom:1px solid rgba(0,0,0,.08)}.frh span:last-child,.frb{text-align:right}.fr{border-bottom:1px solid rgba(0,0,0,.08)}.fr summary{list-style:none;cursor:pointer;padding:9px 0;font-size:14px}.fr summary::-webkit-details-marker{display:none}.frn{display:flex;flex-direction:column;min-width:0}.frn b{white-space:nowrap}.frn small{color:var(--muted);font-size:14px}.frs{white-space:nowrap}.frv i,.frf i{display:none;font-style:normal}.frs{font-size:14px;color:var(--muted)}.frs.warn{color:var(--warn);font-weight:600}.frs.crit{color:var(--crit);font-weight:600}.frb{font-weight:600;white-space:nowrap}.frp{padding:2px 0 10px 14px;font-size:14px;color:var(--muted)}.frp div{display:flex;justify-content:space-between;gap:10px;padding:2px 0}.frsum{display:flex;justify-content:space-between;font-weight:700;padding:9px 0 2px}.fr[open] summary .frn b::after{content:' ▴';color:var(--muted)}.fr summary .frn b::after{content:' ▾';color:var(--muted);font-weight:400}.xlink{border:0;background:none;padding:0;color:var(--fjord);font:inherit;font-weight:600;cursor:pointer;text-decoration:underline}.frm{display:none}@media(max-width:700px){.frh{display:none}.fr summary{grid-template-columns:minmax(0,1fr) auto;row-gap:3px}.frv,.frf,.frs{display:none}.frm{display:block;grid-column:1/-1;font-size:14px;color:var(--muted)}.frm.warn{color:var(--warn);font-weight:600}.frm.crit{color:var(--crit);font-weight:600}}#livebar.wait{background:#ffe9d1;border-color:#f07c00}#livebar.ok{background:#e3f8f0;border-color:#04d9a6}#livebar.err{background:#fde3e3;border-color:#d64545}
.chip.good{background:var(--good-soft);color:var(--good)}
.big em.off{font-style:normal;color:var(--crit);font-weight:600}.big .lz{display:block;font-size:14px;color:var(--muted);margin-top:4px}
.tasks{padding:4px 16px}.tk{display:flex;align-items:center;gap:12px;padding:11px 0;border-top:1px solid var(--line)}.tasks .tk:first-child{border-top:0}
.cb{flex:none;width:22px;height:22px;border-radius:50%;border:2px solid #b8c3cc;background:var(--surface);display:grid;place-items:center;padding:0;text-decoration:none;color:#fff;font-size:14px;font-weight:700;transition:.15s}
.cb:hover{border-color:var(--fjord);background:var(--fjord-soft)}.cb.on{background:var(--fjord);border-color:var(--fjord)}
.tt{flex:1;min-width:0;border:0;background:none;padding:0;text-align:left;color:inherit;text-decoration:none;cursor:pointer}
.tt span{display:block;font-weight:500;font-size:15px;white-space:normal;line-height:1.35}.tt small{display:block;color:var(--muted);font-size:14px;margin-top:2px;white-space:normal}
.tt:hover span{color:var(--fjord)}
.due{flex:none;font-size:14px;font-weight:600;color:var(--muted)}.due.crit{color:var(--crit)}.due.warn{color:var(--warn)}.due.good{color:var(--good)}
.tk.done .tt span{text-decoration:line-through;color:var(--faint)}
.more{align-self:flex-start;border:0;background:none;color:var(--fjord);font-weight:600;font-size:14px;padding:2px 0}
#opm{display:none}#opm.on{display:block;position:fixed;inset:0;z-index:60}
.opbg{position:absolute;inset:0;background:rgba(12,16,41,.38);backdrop-filter:blur(2px)}
.opwin{position:absolute;right:0;top:0;bottom:0;width:min(520px,100%);background:var(--paper);padding:28px 24px 32px;overflow:auto;box-shadow:-20px 0 60px -20px rgba(12,16,41,.4)}
.opwin h3{font-family:var(--display);font-weight:500;font-size:24px;letter-spacing:-.02em;margin:8px 0 14px;line-height:1.15}
.opwin .tasks{background:var(--surface);border-radius:14px}
.opx{position:absolute;top:14px;right:16px;border:0;background:var(--surface);width:34px;height:34px;border-radius:50%;font-size:20px;line-height:1;box-shadow:var(--shadow)}
.opwin .opd{background:var(--surface)}
.klar{margin:14px 0 4px;padding:12px 14px;border-radius:12px;background:var(--warn-soft)}.klar b{display:block;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:var(--warn);margin-bottom:4px}.klar div{display:flex;justify-content:space-between;gap:10px;font-size:14px;padding:3px 0}.klar span{color:var(--muted);white-space:nowrap}
.mbars{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:4px;margin:16px 0 4px;height:120px;align-items:end}
.mb{border:0;background:none;padding:4px 0 0;border-radius:8px;display:flex;flex-direction:column;align-items:center;gap:4px;height:100%}.mb:hover,.mb.on{background:var(--panel)}
.mb .bb{flex:1;width:100%;display:flex;align-items:flex-end;justify-content:center;gap:2px}.mb i{display:block;width:34%;border-radius:3px 3px 0 0;min-height:2px}
.mb i.in,.mleg i.in{background:var(--fjord)}.mb i.out,.mleg i.out{background:#b8c3cc}.mb.erw i{opacity:.45}
.mb small{font-size:14px;color:var(--muted)}.mb.on small{color:var(--ink);font-weight:600}
.mleg{display:flex;gap:14px;flex-wrap:wrap;font-size:14px;color:var(--muted);margin-bottom:10px}.mleg span{display:flex;align-items:center;gap:5px}.mleg i{display:inline-block;width:10px;height:10px;border-radius:2px}
.seg{display:inline-flex;background:var(--panel);border-radius:999px;padding:3px;margin:12px 0 4px}.seg button{border:0;background:none;border-radius:999px;padding:6px 14px;font-size:14px;font-weight:600;color:var(--muted)}.seg button.on{background:var(--surface);color:var(--ink);box-shadow:var(--shadow)}
.nkr{padding:14px 0;border-top:1px solid var(--line)}.nkr:first-of-type{margin-top:12px}.nkh{display:flex;justify-content:space-between;align-items:center;gap:10px}.nkh b{font-weight:600}.nkr>small{display:block;color:var(--muted);font-size:14px;margin-top:3px}
.nkm{display:grid;grid-template-columns:repeat(12,1fr);gap:3px;margin-top:8px}.nkm i{height:8px;border-radius:2px;background:var(--line)}.nkm i.ok{background:var(--fjord)}.nkm i.no{background:var(--warn)}
.nkw{margin-top:8px;padding:9px 12px;border-radius:10px;background:var(--warn-soft);font-size:14px;line-height:1.45}
details.calc{margin:14px 0 8px;padding:10px 14px;border:1px solid var(--line);border-radius:12px;background:var(--surface)}details.calc summary{cursor:pointer;font-weight:600;font-size:14px;color:var(--fjord)}details.calc ul{margin:10px 0 2px;padding-left:18px;font-size:14px;line-height:1.5;color:var(--muted)}details.calc li{margin:4px 0}details.calc b{color:var(--ink);font-weight:600}
.ausb{margin-top:10px;padding:10px 14px;border-radius:12px;background:var(--fjord-soft)}.ausb b{display:block;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:var(--fjord);margin-bottom:4px}.ausb div{display:flex;justify-content:space-between;gap:10px;font-size:14px;padding:3px 0}.ausb small{display:block;color:var(--muted);font-size:14px}
.ktx{margin-top:6px;font-size:14px;line-height:1.45;color:var(--ink)}.ktx.ans{color:var(--muted)}.ktx.ans::before{content:"↩ ";color:var(--fjord)}
details.donebox{margin-top:10px}details.donebox summary{cursor:pointer;font-size:14px;font-weight:600;color:var(--muted);padding:6px 0}
.ford{margin:14px 0 4px;padding:12px 14px;border-radius:12px;background:var(--fjord-soft)}.ford b{display:block;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:var(--fjord);margin-bottom:4px}.ford div{display:flex;justify-content:space-between;gap:10px;font-size:14px;padding:3px 0}.ford span{color:var(--muted);white-space:nowrap}
.kv4 .kv{grid-template-columns:repeat(4,minmax(0,1fr))}@media(max-width:600px){.kv4 .kv{grid-template-columns:1fr 1fr}}
.eq{margin-top:6px;font-size:14px;color:var(--ink)}.eq b{font-weight:600}
.tkw.open{background:var(--panel);margin:0 -16px;padding:0 16px;border-radius:12px}.tkw+.tkw .tk{border-top:1px solid var(--line)}.tasks .tkw:first-child .tk{border-top:0}
.chev2{flex:none;color:var(--faint);font-size:14px;width:12px;text-align:center}.opd.inl{margin:0 0 12px 34px;background:var(--surface)}
.allv{display:flex;flex-direction:column;gap:18px}.back{align-self:flex-start;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:8px 16px;font-weight:600;font-size:14px;box-shadow:var(--shadow)}.allv .tasks{padding:4px 16px}
.tt em.dl{display:inline-block;margin-top:4px;font-style:normal;font-size:14px;font-weight:600;color:var(--fjord)}.tt:hover em.dl{text-decoration:underline}

.eyebrow,.cap,.tile .k{letter-spacing:.08em}
.sechead h2,.sec>h2{font-size:19px!important;letter-spacing:-.01em!important;text-transform:none!important;color:var(--ink)!important;font-weight:650!important}
.bil h2{font-size:19px!important;text-transform:none!important;letter-spacing:-.01em!important}
.stack{display:flex;flex-direction:column;gap:36px;max-width:920px;width:100%;margin:0 auto}
.stack>section{min-width:0}
.mteam,.mres{display:block!important}.mback{display:inline-flex}
.runwrap .runall,.runwrap small{display:none!important}
.mrun{display:block!important;text-align:center;margin-top:4px}
.flowwrap{margin-top:12px}.flowwrap>summary{cursor:pointer;list-style:none;color:var(--fjord);font-weight:600;padding:12px 0;min-height:44px}.flowwrap>summary::-webkit-details-marker{display:none}.flowwrap>summary::before{content:'▸ '}.flowwrap[open]>summary::before{content:'▾ '}
@media(max-width:700px){.flowwrap{display:none}}
.mres{padding:2px 0}
.mr{display:flex;width:100%;align-items:center;gap:10px;padding:14px 18px;min-height:52px;background:none;border:0;border-bottom:1px solid var(--line);font:inherit;font-size:16px;text-align:left;color:var(--ink);cursor:pointer}.mr:last-child{border-bottom:0}.mr span{flex:1}.mr b{color:var(--fjord);font-weight:700;white-space:nowrap}.mr i{font-style:normal;color:var(--muted)}
.mteam{padding:16px 18px 18px}
.mtsum{list-style:none;display:flex;align-items:center;gap:10px;font-size:16px;padding:4px 2px 12px;border-bottom:1px solid var(--line);cursor:pointer;min-height:44px}.mtsum::-webkit-details-marker{display:none}.mts{flex:1;display:flex;flex-direction:column;gap:2px}.mts small{color:var(--warn);font-size:14px;font-weight:600}.chev{color:var(--muted)}.mtall[open] .chev{transform:rotate(180deg)}
.mta{border-bottom:1px solid var(--line)}.mta summary{list-style:none;display:flex;align-items:center;gap:10px;padding:10px 2px;cursor:pointer;min-height:44px}.mta summary::-webkit-details-marker{display:none}
.mtn{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}.mtn b{font-size:16px}.mtn small{color:var(--muted);font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mtd{padding:0 2px 12px 38px;font-size:15px;line-height:1.5}.mtd p{margin:0 0 8px}.mtd .q{color:var(--muted);font-size:14px}
.mtq{display:flex;flex-wrap:wrap;gap:8px 16px;padding:12px 2px;font-size:15px;color:var(--muted)}.mtq span{display:inline-flex;align-items:center;gap:6px}
.dot{width:16px!important;height:16px!important;border-radius:50%;display:inline-flex!important;align-items:center;justify-content:center;flex:none;color:#fff;font:700 11px/1 system-ui,sans-serif!important}
.dot.good::after{content:'✓'}.dot.warn::after{content:'!'}.dot.crit::after{content:'×'}
.tm summary .dot{order:-1}
.cb{width:28px!important;height:28px!important;position:relative}.cb::before{content:'';position:absolute;inset:-9px}
.mback{border:0;background:none;color:var(--fjord);font:600 15px/1 'Schibsted Grotesk',system-ui,sans-serif;cursor:pointer;padding:0 4px}.mback,.xlink{min-height:44px;align-items:center}.tm .dot{width:10px!important;height:10px!important}.tm .dot::after{content:none!important}
a.tel{color:var(--fjord);font-weight:600;text-decoration:underline}
.lz.fo{color:var(--warn);font-weight:600}
details.more>summary{cursor:pointer;color:var(--fjord);font-weight:600;padding:12px 0;list-style:none;min-height:44px}details.more>summary::-webkit-details-marker{display:none}
.home{display:none}@media(max-width:700px){.sechead{flex-wrap:wrap;row-gap:2px}.sechead small{flex-basis:100%}}
.bil .s i{font-style:normal}.bil .s .sh,.bil .bilh{display:none}@media(max-width:700px){.bil{align-items:start!important;row-gap:16px!important}.bil .s{text-align:left!important}.bil .s b{margin-bottom:4px}.bil .s .lg{display:none}.bil .s .sh{display:inline;white-space:nowrap}.bil .bilh{display:block;grid-column:1/-1;font-size:14px;color:var(--muted);margin-top:-4px}}header{max-width:920px;width:100%;margin-left:auto;margin-right:auto;box-sizing:border-box}.fodet{background:var(--fjord-soft);border-radius:14px;margin:14px 0}.fodet>summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:14px 16px;min-height:44px;box-sizing:border-box}.fodet>summary::-webkit-details-marker{display:none}.fodet>summary .fot{color:var(--fjord);font-weight:600;font-size:14px}.fodet>summary .fot:after{content:" ▾"}.fodet[open]>summary .fot:after{content:" ▴"}.fodet[open]>summary{border-bottom:1px solid #cfe9df}.fodet .ford2{margin:0;background:transparent}.fodet .ford2>.fh{display:none}.fodet .ford2{padding-top:4px}header{padding-bottom:68px!important;align-items:start!important}.lage{font-size:16px!important;color:var(--ink)!important;margin-top:8px}.lage .fo{color:var(--ink)}.lage .off{color:var(--warn);font-style:normal;font-weight:600}.lage .fo,.lage .fd{display:block;margin-top:2px}.lage .fd{color:var(--warn);font-weight:600;font-size:14px;margin-top:3px}header h1{font-size:clamp(26px,2.6vw,32px)!important;line-height:1.15!important;letter-spacing:-.02em!important;margin:8px 0 2px!important}header .lage{max-width:none!important}@media(min-width:701px){header .hright,header .pickers,header .picker{min-width:0!important;width:auto!important}header .picker select{width:210px!important;min-width:0!important}}@media(min-width:701px){.flowwrap{margin-top:14px}#mteam .mta,#mteam .mtq,#mteam .chev{display:none!important}#mteam .mtsum{pointer-events:none;cursor:default;border-bottom:0!important}#mteam .mtall{display:inline}}@media(min-width:701px){.node.out .nl small{display:none!important}#mteam{display:flex!important;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}#mteam .mtall{flex:1 1 auto}#mteam .mrun,#mteam .mrunw{width:auto!important;flex:0 0 auto;margin:0!important}#mteam .mrun{padding-left:28px!important;padding-right:28px!important}}.stack{max-width:1100px!important}header{max-width:1100px!important}
/* 0.9.35 Dashboard-Aufbau */
.dash{gap:34px}
.dash .row1{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:24px;align-items:stretch}
.dash .row1>.sec{display:flex;flex-direction:column;min-width:0}
.dash .row1>.sec>.bil,.dash .row1>.sec>.tteam{flex:1}
.dash .row2{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:28px;align-items:start}
.dash .colL,.dash .colR{display:flex;flex-direction:column;gap:34px;min-width:0}
.dash .colR .mres{padding:4px 0}
.tteam{display:flex;flex-direction:column;justify-content:space-between;gap:14px;padding:18px 20px!important}
.tth{display:flex;gap:10px;align-items:flex-start}.tth b{display:block;font-size:16px}.tth small{display:block;color:var(--warn);font-weight:600;font-size:14px;margin-top:2px}
.tth .dot{margin-top:3px}
.trun{width:100%!important;justify-content:center;text-align:center;display:flex!important;min-height:44px;align-items:center}
.tlink{background:none;border:0;padding:6px 0;color:var(--fjord);font-weight:600;font-size:14px;text-align:left;cursor:pointer;min-height:36px}
.tlink:hover,.lage[data-dv]:hover{text-decoration:underline}
.lage[data-dv]{cursor:pointer}
.fold{background:transparent}.fold>summary{list-style:none;cursor:pointer;display:flex;align-items:baseline;gap:12px;padding:12px 0;border-top:1px solid var(--line);min-height:44px}
.fold>summary::-webkit-details-marker{display:none}.fold>summary span{font-size:19px;font-weight:600}.fold>summary span:before{content:"▸ ";color:var(--fjord)}.fold[open]>summary span:before{content:"▾ "}
.fold>summary small{color:var(--muted);font-size:14px}
.isdv header:not(.dvh){display:none!important}
.dv{gap:22px;padding-top:4px}
.dvbar{position:sticky;top:0;margin-top:-8px;z-index:5;background:var(--paper);padding:10px 0 12px;display:flex;flex-direction:column;gap:10px;border-bottom:1px solid var(--line)}
.dvback{align-self:flex-start;background:none;border:0;color:var(--fjord);font-weight:600;font-size:16px;padding:6px 0;cursor:pointer;min-height:40px}
.dvtabs{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}.dvtabs::-webkit-scrollbar{display:none}
.dvt{flex:0 0 auto;border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;font-size:14px;font-weight:500;color:var(--ink);cursor:pointer;min-height:38px}
.dvt.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.dv .det{padding:22px clamp(18px,3vw,30px)!important}
.dv .tteam.tv1{flex-direction:row;align-items:center;flex-wrap:wrap}.dv .tteam.tv1 .tth{flex:1}.dv .tteam.tv1 .trun{width:auto!important;padding:0 26px!important}
.dv .dvflow{margin:18px 0}
.mteam.tv .mtsum{display:none!important}.mteam.tv .mta{display:block!important}.mteam.tv .mtq{display:flex!important}
.dv .sechead{margin-top:10px}
@media(max-width:900px){.dash .row1,.dash .row2{grid-template-columns:1fr}}
@media(max-width:700px){.dv .dvflow{display:none}.dv .tteam.tv1 .trun{width:100%!important}}

/* 0.9.35 Desktop: ein Blatt statt vieler Karten */
.dsk{display:none!important}
@media(min-width:901px){
 .dsk{display:block!important}.mob{display:none!important}
 .dash{gap:22px}
 .sline{display:flex;align-items:center;justify-content:space-between;gap:32px;padding:2px 4px}
 .sline .sum{margin:0;font-size:16px;line-height:1.5;color:var(--muted);max-width:60ch}
 .sline .sum b{color:var(--ink);font-weight:600}
 .steam{display:flex;align-items:center;gap:18px;flex:0 0 auto}
 .steam .tth b{font-size:15px}.steam .tth small{font-size:14px}
 .steam .trun{width:auto!important;padding:0 22px!important;min-height:42px}
 .steam .tlink{padding:0}
 .grid2{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);grid-template-rows:auto 1fr auto;column-gap:0;row-gap:0;background:#fff;border:1px solid #e2e7ed;border-radius:20px;padding:8px 0}
 .grid2>#auf{grid-column:1;grid-row:1 / span 2;padding:24px 32px}
 .grid2>#erg{grid-column:2;grid-row:1;padding:24px 32px 8px;border-left:1px solid #e2e7ed}
 .grid2>#termine{grid-column:2;grid-row:2;padding:16px 32px 24px;border-left:1px solid #e2e7ed}
 .grid2>.feedwrap{grid-column:1 / -1;grid-row:3;border-top:1px solid #e2e7ed;padding:0 32px}
 .grid2>.sec{margin:0;min-width:0}
 .grid2 .card{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;border-radius:0!important}
 .grid2 .sechead{margin:0 0 6px}.grid2 .sechead small{display:none!important}
 .grid2 .sechead h2{font-size:18px!important;font-weight:600!important;text-transform:none!important;letter-spacing:-.01em!important}
 .grid2 .hc{display:inline-block;margin-left:6px;font-size:13px;font-weight:600;color:var(--muted);background:#eef2f5;border-radius:10px;padding:1px 8px;vertical-align:2px}
 .grid2 .tkw{border-bottom:1px solid #dde3e9}.grid2 .tkw:last-of-type{border-bottom:0}
 .grid2 .tk{padding:14px 0!important}
 .grid2 .tasks .dl{display:none!important}
 .grid2 .tt span{font-size:15px!important}
 .grid2 .due{color:var(--muted);font-weight:500;font-size:14px}.grid2 .due.warn{color:var(--warn);font-weight:600}.grid2 .due.crit{color:var(--crit);font-weight:600}
 .grid2 .tasks .more{display:block;margin:10px 0 0;padding:8px 0;border:0;background:none;color:var(--fjord);font-weight:600;font-size:15px;text-align:left}
 .grid2 .mr{padding:13px 0!important;border-bottom:1px solid #dde3e9!important;background:none!important}.grid2 .mr:last-child{border-bottom:0!important}
 .grid2 .mr b{color:var(--ink)!important;font-weight:600}.grid2 .mr i{color:var(--muted)}
 .grid2 .tml .tm{border-bottom:1px solid #dde3e9}.grid2 .tml .tm:last-child{border-bottom:0}
 .grid2 .tml .dot{display:none!important}
 .grid2 .fold>summary{border-top:0;padding:16px 0}
 .grid2 .fold>summary span{font-size:16px}
 .grid2 .fold .list{padding:0 0 12px}
 .fab{width:52px!important;height:52px!important;padding:0!important;border-radius:50%!important;justify-content:center;right:20px!important;bottom:20px!important}.fab .t{display:none!important}
 .foot{border-top:0!important}
}
@media(max-width:900px){.hc{display:none}}@media(min-width:901px){.dv .det{border:1px solid #e2e7ed!important;box-shadow:none!important;border-radius:20px!important;padding:28px 32px!important}.dv .det>.eyebrow:first-child{display:none}.dv .det h3{font-size:24px;font-weight:600;letter-spacing:-.01em}.dv .kv small{text-transform:none!important;letter-spacing:0!important;font-size:14px!important}.dv .dvbar{border-bottom:0}}
/* 0.9.35 Flussdiagramm ruhig */
.dvflow .flow{background:#fff!important;border:1px solid #e2e7ed!important;box-shadow:none!important;border-radius:20px!important;padding:26px 30px 18px!important}
.dvflow .cols{grid-template-columns:minmax(0,.85fr) minmax(0,1.6fr) minmax(0,.9fr)!important;column-gap:64px!important;align-items:start!important}
.dvflow .colm{display:flex!important;flex-direction:column;gap:8px}
.dvflow .colm.ag{display:flex!important;grid-template-columns:none!important}
.dvflow .cap{text-transform:none!important;letter-spacing:0!important;font-size:15px!important;font-weight:600!important;color:var(--ink)!important;margin:0 0 6px!important;text-align:left!important}
.dvflow .node{background:#fff!important;border:1px solid #e2e7ed!important;box-shadow:none!important;border-radius:10px!important;padding:10px 12px!important;min-height:48px;gap:10px!important;align-items:center}
.dvflow .node svg:first-child{flex:0 0 auto;opacity:.75}
.dvflow .node .nl{flex:1;font-weight:500}
.dvflow .node .qw{display:block;color:var(--warn);font-weight:600;font-size:13px;margin-top:2px}
.dvflow .node.agent{display:flex!important;flex-direction:row!important;align-items:flex-start!important;padding:10px 12px!important}
.dvflow .node.agent .anm{flex:1;min-width:0}.dvflow .node.agent .anm b{display:block;font-weight:600;font-size:14.5px}
.dvflow .node.agent .anm small{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;color:var(--muted);font-size:13.5px;font-weight:400;line-height:1.35;margin-top:2px}
.dvflow .node.agent .awh{flex:0 0 auto;color:var(--muted);font-size:13px;white-space:nowrap;margin-left:6px}
.dvflow .node .dot{flex:0 0 auto}
.dvflow .node.out .cnt{color:var(--ink)!important;font-size:15px!important;font-weight:600!important}
.dvflow .node.out .nl small{display:none!important}
.dvflow svg.net path{stroke:#8f9dab!important;stroke-width:1.2!important;opacity:1!important;fill:none}
.dvflow svg.net circle{display:none!important}
.dvflow svg.net path.hl{stroke:var(--fjord)!important;stroke-width:2!important;opacity:1!important}
.dvflow svg.net.dim path:not(.hl){opacity:.35!important}
.dvflow .cols.dim .node:not(.hl){opacity:.45}
.dvflow .node.hl{border-color:var(--fjord)!important}.dvflow .node.sel{box-shadow:0 0 0 2px var(--fjord) inset!important}
.dvflow .flowhint{color:var(--muted);font-size:14px;margin-top:16px}

/* Flussdiagramm: Listen statt Kästchen */
.dvflow .cols{align-items:stretch!important;column-gap:72px!important}
.dvflow .colm{gap:0!important}
.dvflow .colm:not(.ag)>.node:first-of-type{margin-top:auto}
.dvflow .colm:not(.ag)>.node:last-of-type{margin-bottom:auto}
.dvflow .node{background:transparent!important;border:0!important;border-bottom:1px solid #dde3e9!important;border-radius:0!important;padding:12px 6px!important;min-height:46px;transition:background .2s,opacity .2s}
.dvflow .colm>.node:last-of-type{border-bottom:0!important}
.dvflow .node.out svg{display:none!important}
.dvflow .node.agent .anm small{-webkit-line-clamp:3!important}
.dvflow .node.hl{background:#f1f8f5!important;box-shadow:inset 3px 0 0 var(--fjord)!important}
.dvflow .node.sel,.dvflow .node:focus{outline:none!important}.dvflow .node.sel{border:0!important;border-bottom:1px solid #dde3e9!important;background:#e6f3ee!important;box-shadow:inset 3px 0 0 var(--fjord)!important}

@keyframes huskiLn{to{stroke-dashoffset:0}}
@media(prefers-reduced-motion:reduce){.dvflow svg.net path.hl{animation:none;stroke-dasharray:none;stroke-dashoffset:0}}

.bh{font-size:16px;font-weight:600;margin:26px 0 10px;color:var(--ink)}
.bka{display:flex;flex-direction:column;gap:2px}
.bk{display:grid;grid-template-columns:minmax(140px,200px) minmax(0,1fr) 96px;align-items:center;gap:16px;border:0;background:none;padding:9px 6px;border-radius:8px;text-align:left;cursor:pointer;font:inherit;color:var(--ink)}
.bk:hover{background:#f3f7f9}.bk.on{background:#eef6f2}.bk.off{opacity:.45}
.bkn{font-size:15px;font-weight:500}.bkn small{display:block;font-size:13px;color:var(--muted);font-weight:400}
.bkb{display:flex;height:14px;background:#f1f4f6;border-radius:7px;overflow:hidden}
.bkb i,.bkl i{display:block;height:100%}.bkb .u,.bkl .u{background:var(--fjord)}.bkb .w,.bkl .w{background:#e3b65c}.btab .bkc em.we{color:#3d7f6c}.bkb .r,.bkl .r{background:#b9c4cd}
.bk b{text-align:right;font-weight:600}
.bkl{display:flex;flex-wrap:wrap;gap:18px;align-items:center;font-size:13.5px;color:var(--muted);padding:8px 6px 0}
.bkl span{display:flex;align-items:center;gap:6px}.bkl i{width:12px;height:12px;border-radius:3px}
.bkx{border:0;background:none;color:var(--fjord);font-weight:600;font-size:14px;cursor:pointer;padding:0}
.btab{width:100%;border-collapse:collapse;font-size:15px}
.btab th{text-align:left;font-weight:500;color:var(--muted);font-size:13.5px;padding:6px 8px;border-bottom:1px solid #e2e7ed}
.btab th:last-child,.btab td:last-child{text-align:right}
.btab td{padding:10px 8px;border-bottom:1px solid #dde3e9;vertical-align:top}
.btab .bm td{font-weight:600;padding-top:18px;border-bottom:1px solid #e2e7ed}
.btab .bd{color:var(--muted);white-space:nowrap;width:70px}
.btab .bkc{color:var(--muted);white-space:nowrap}.btab .bkc em{display:block;font-style:normal;font-size:13px;color:var(--fjord)}
.btab .ba{white-space:nowrap;font-weight:500}
.btab td small{display:block;color:var(--muted);font-size:13px}
@media(max-width:700px){.bk{grid-template-columns:1fr 80px;gap:4px 10px}.bk .bkb{grid-column:1/-1;grid-row:2}.btab thead{display:none}.btab .bkc{display:none}.btab .bd{width:52px}}
.dv .det>.eyebrow:first-child{display:none}.dv .kv small{text-transform:none!important;letter-spacing:0!important;font-size:14px!important}
.dvh{padding:22px clamp(20px,3vw,36px) 58px!important;max-width:1100px;margin:0 auto;width:100%}
.dvh .dvback{display:block;margin:14px 0 2px;padding:0;color:var(--fjord);font-weight:600;font-size:15px;background:none;border:0;cursor:pointer;min-height:32px;text-align:left}
.dvh h1{margin:2px 0 0!important}
.dv .dvbar{padding-top:0}
.dv .det>h3:first-of-type{display:none}.dv .det>.lead:first-of-type,.dv .det>p:first-of-type{margin-top:0}.dv .tteam{box-shadow:none!important;border:1px solid #e2e7ed!important;border-radius:20px!important}.btab .bu{text-align:right;color:var(--muted);white-space:nowrap;width:110px}.btab .bm .bu{font-weight:500}.btab th.bu{text-align:right}@media(max-width:700px){.btab .bu{display:none}}.dvh h1{margin:10px 0 0!important}.dvh{padding-bottom:64px!important}.dv .dvbar .dvback{display:block;align-self:flex-start;margin:0;padding:4px 0;color:var(--fjord);font-weight:600;font-size:15px;background:none;border:0;cursor:pointer;min-height:32px}.dvh{grid-template-columns:minmax(0,1fr) auto!important}.dvh .hright{align-self:start}.dvh .pickers{display:flex;gap:10px;flex-wrap:wrap;justify-content:flex-end}.jnote{background:#fff7e6;border:1px solid #f1dfb8;color:#6b4a0e;border-radius:12px;padding:10px 14px;font-size:14px}@media(max-width:700px){.dvh{grid-template-columns:1fr!important}.dvh .pickers{justify-content:flex-start}}
.bmon{border-top:1px solid #e2e7ed}
.bhd{display:grid;grid-template-columns:minmax(0,1fr) 140px 100px;gap:12px;padding:8px 6px;font-size:13.5px;color:var(--muted);border-bottom:1px solid #e2e7ed}
.bhd span:not(:first-child){text-align:right}
.bmd{border-bottom:1px solid #dde3e9}
.bmd>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) 140px 100px;gap:12px;align-items:baseline;padding:11px 6px;font-weight:600}
.bmd>summary::-webkit-details-marker{display:none}
.bmn small{font-weight:400;color:var(--muted);font-size:13.5px;margin-left:8px}
.bmn:before{content:"▸";display:inline-block;width:16px;color:var(--muted);font-size:12px;transition:transform .15s}
.bmd[open] .bmn:before{transform:rotate(90deg)}
.bmm,.bms{text-align:right;white-space:nowrap}.bmd>summary .bmm{color:var(--muted);font-weight:500}
.bri{display:grid;grid-template-columns:48px minmax(0,1fr) 140px 100px;gap:12px;align-items:baseline;padding:6px 6px 6px 22px;font-size:14.5px}
.bri:last-child{padding-bottom:12px}
.bri .bd{color:var(--muted)}.bri .bt small{color:var(--muted);font-size:13px;margin-left:8px}.bri .bmm{color:var(--muted)}
@media(max-width:700px){.bhd{grid-template-columns:minmax(0,1fr) 86px}.bhd span:nth-child(2){display:none}.bmd>summary{grid-template-columns:minmax(0,1fr) 86px}.bmd>summary .bmm{display:none}.bri{grid-template-columns:40px minmax(0,1fr) 76px;padding-left:16px}.bri .bmm{display:none}.bri .bt small{display:block;margin:0}}
.kv4b .kv{grid-template-columns:repeat(4,minmax(0,1fr))!important}@media(max-width:700px){.kv4b .kv{grid-template-columns:1fr 1fr!important}}
.bh .bhs{font-weight:600;margin-left:8px}.bh .bhs2{font-weight:400;font-size:14px;color:var(--muted);margin-left:8px}
.fplain .ford2{background:none!important;border:0!important;border-radius:0!important;padding:0!important;margin:0!important}
.fplain .ford2>.fh{display:none!important}
.fplain .frh{text-transform:none!important;letter-spacing:0!important;font-size:13.5px!important;color:var(--muted)!important;border-bottom:1px solid #e2e7ed!important}
.fplain .fr{border-bottom:1px solid #dde3e9!important}
.fplain .frsum{border-top:1px solid #e2e7ed!important}
.dv .mbars{height:200px!important;gap:10px!important;margin:8px 0 6px!important}
.dv .mb .bb{gap:3px}
.dv .mleg{margin-bottom:4px}
.dv .mtab{margin-top:0}.dv .mtab tr:first-child td{border-top:1px solid #e2e7ed}
@media(max-width:700px){.dv .mbars{height:150px!important;gap:3px!important}.dv .mb small{font-size:12px!important}}.mbj{margin-left:auto;border:1px solid #e2e7ed;background:#fff;border-radius:999px;padding:6px 14px;font-size:14px;font-weight:500;color:var(--ink);cursor:pointer}.mbj.on{background:var(--ink);color:#fff;border-color:var(--ink)}.mleg{display:flex;align-items:center;flex-wrap:wrap;gap:14px}.mtab td small{display:block;color:var(--muted);font-size:13px}.bh:has(.mbj){display:flex;align-items:baseline;flex-wrap:wrap;gap:0 8px}.bh .mbj{margin-left:auto;align-self:center}.plk{border:0;background:none;padding:0;font:inherit;color:var(--ink);cursor:pointer;text-align:left}.plk span{margin-left:10px;color:var(--fjord);font-weight:600;font-size:13.5px}.plk:hover span{text-decoration:underline}.steam .tth .tl2{display:block;padding:2px 0 0;min-height:0;font-size:14px}
.dv .nkm i.inv{background:#e3b65c}.dv .nkm i.no{background:#b9c4cd}.dv .nkm i.ok{background:var(--fjord)}
.dv .nkres{font-weight:600;color:var(--ink)}.dv .nkres.warn{color:var(--warn)}
.dv .nkw{background:none!important;padding:0!important;margin:10px 0 0!important;color:var(--muted);font-size:14.5px;line-height:1.5;border:0!important}
.dv .calc{border:0!important;background:none!important;padding:0!important;margin:16px 0 8px!important}
.dv .calc>summary{color:var(--fjord);font-weight:600;cursor:pointer}
.dv .nkr{border-bottom:0!important}
.dv .nkw .xlink{min-height:0!important;padding:0!important;display:inline!important;vertical-align:baseline}
.nkr2{padding:18px 0 4px;border-top:1px solid #e2e7ed;margin-top:18px}
.nkr2 .nkh{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}
.nkr2 .nkh b{font-size:16px}
.nkt{width:100%;max-width:560px;border-collapse:collapse;font-size:15px;margin-bottom:16px}
.nkt td{padding:7px 0;border-bottom:1px solid #dde3e9}.nkt td:last-child{text-align:right;white-space:nowrap}
.nkt tr.sum td{border-bottom:0;border-top:1px solid var(--ink);font-weight:600;padding-top:9px}
.nkt .xlink{margin-left:8px;min-height:0;padding:0;font-size:14px}
.nkr2 .mleg{margin-top:6px}
.nkn{color:var(--muted);font-size:14px;margin:10px 0 0}.nkn.warn{color:var(--warn)}
.nkt tr.nkx td{padding:0 0 10px;border-bottom:1px solid #dde3e9}.nkxd{background:none;border-left:2px solid #e2e7ed;padding:2px 0 2px 14px;margin-left:2px;font-size:14px;color:var(--muted)}.nkxm{color:var(--muted);margin-bottom:4px;text-align:left}.nkxp span:last-child{color:var(--ink)}.nkxs span{color:var(--ink)}.nkxp{display:flex;justify-content:space-between;gap:16px;padding:3px 0}.nkxs{border-top:1px solid #e2e7ed;margin-top:4px;padding-top:6px;font-weight:600}.nkxb{text-decoration:none!important}.avt2 tr.avc{cursor:pointer}.avt2 tr.avc:hover td{background:#f7f9fb}.avt2 .avt{margin-left:8px;color:var(--fjord);font-size:13px;font-weight:600}.avt2 td small{display:block;color:var(--muted);font-size:13px}.avt2 tr.sub td{font-weight:600;border-top:1px solid #e2e7ed}.avt2 tr.nkx td{padding:0 0 10px}.avt2 .nkxd{white-space:normal;line-height:1.5}
.avt2 .nkxd{text-indent:0!important;text-align:left!important}.avt2 tr.nkx td{text-align:left!important}
.dv .bh{font-size:17px!important;font-weight:700!important;margin:30px 0 10px!important;letter-spacing:-.01em}
.dv .row .title{font-weight:600!important;font-size:15px!important;color:var(--ink)}
.dv .row .ktx{color:var(--muted)}
.dv .avh{margin-top:18px!important}.dv .avh .nkn{margin:8px 0 0}
.dvflow .node.out .nl{white-space:nowrap}.dvflow .cols{grid-template-columns:minmax(0,.8fr) minmax(0,1.55fr) minmax(0,1fr)!important}.dvflow .node svg:first-child{opacity:1!important}.dvflow .node .ai,.dvflow .node.agent>span:first-child,.dvflow .node.agent svg{border-color:#b9c4cd!important}.dvflow .aic{border-color:#9fc9b9!important;color:var(--fjord)!important}.dvflow .aic svg{stroke-width:1.9}.dvflow .node>svg{color:#4f6070}
.dvflow svg.net path{stroke:#d3dbe2!important;stroke-width:1!important;opacity:.55!important}
.dvflow svg.net path.warnp{stroke:#d9a441!important;stroke-width:2!important;opacity:1!important}
.dvflow svg.net path.hl{stroke:var(--fjord)!important;stroke-width:2!important;opacity:1!important}
.dvflow svg.net.dim path:not(.hl){opacity:.18!important}
.dvflow .node{border-bottom-color:#cfd7df!important}

/* Angleichung: Aufgaben-Details, Alle offenen Punkte */
.opd.inl{background:none!important;border-left:2px solid #dde3e9;border-radius:0!important;padding:4px 0 4px 14px!important;margin:0 0 14px 34px!important;gap:8px!important}
.opd b{text-transform:none!important;letter-spacing:0!important;font-size:14px!important;color:var(--ink)!important;font-weight:600!important}
.opd p{color:var(--muted)}
.allv2 .card.tasks{background:#fff!important;border:1px solid #e2e7ed!important;box-shadow:none!important;border-radius:20px!important;padding:6px 24px!important}
.allv2 .tasks .dl,.dash .tasks .dl{display:none!important}
.allv2 .sechead h2{font-size:17px!important;font-weight:700!important;text-transform:none!important;letter-spacing:-.01em!important}
.allv2 .tkw{border-bottom:1px solid #dde3e9}.allv2 .tkw:last-child{border-bottom:0}
.allv2 .due{color:var(--muted);font-weight:500}.allv2 .due.warn{color:var(--warn);font-weight:600}.allv2 .due.crit{color:var(--crit);font-weight:600}
.dv .chip.good{background:#e6f3ee;color:#0d5c47}.dv .chip.plain{background:#fff;border:1px solid #dde3e9;color:var(--ink)}
.tkw.open{background:none!important;margin:0!important;padding:0!important}
#livebar .frg{display:block;margin:10px 0 2px;padding:9px 16px;border-radius:999px;border:0;background:#00876A;color:#fff;font:inherit;font-weight:600;cursor:pointer}#livebar .frg:disabled{opacity:.6}
@media(max-width:900px){.grid2{display:flex!important;flex-direction:column;gap:32px!important}.grid2 .card.mres{margin-top:0!important}.grid2 .tasks .more,.grid2 .tasks .allbtn{margin-bottom:6px}}

/* Klick-Zeichen einheitlich (0.9.36): ▾ klappt an Ort und Stelle auf (offen ▴), › führt in eine andere Ansicht, ohne Zeichen = nicht klickbar */
details>summary{list-style:none}details>summary::-webkit-details-marker{display:none}
.car,.avt,.fr summary .frn b::after{display:inline!important;margin-left:6px!important;font-style:normal!important;font-size:13px!important;font-weight:600!important;color:var(--fjord)!important;text-decoration:none!important;letter-spacing:0!important}
.car:empty::before{content:'▾'}
details[open]>summary .car:empty::before{content:'▴'}
.fold>summary span:before,.flowwrap>summary::before{content:none!important}
.chev,.chev2{display:none!important}
.nkxb{color:var(--fjord)!important;font-size:13px!important;font-weight:600!important;text-decoration:none!important;margin-left:6px!important}
.tlink::after,.more[data-all]::after,.lage[data-dv]>:last-child::after{content:' ›';font-weight:600;color:var(--fjord)}

/* Angleichung 0.9.36 */
.bmn:before{content:none!important}
.td{text-transform:none!important;letter-spacing:0!important}
.feed .row:first-child .aic{animation:none!important}
.fr .frs:not(.crit){color:var(--warn)!important;font-weight:600}
small.okk{color:var(--muted)!important}
@media(max-width:900px){.mr b{color:var(--ink)!important;font-weight:600}}

/* Typografie- und Kartenraster (0.9.36): Schriftgrößen 12 · 13 · 14 · 15 · 18 · 20 · 24 · H1; Karten Radius 20 mit Linie */
small.q{font-size:13px!important}
.bmn small,.anm small,.frh span,.frh,.bkl span,.bhd span,.bhd,.plk{font-size:13px!important}
.bd,.bt,.bms,.bmm,.anm b{font-size:14px!important}
.tt span,.list .title,.row .title{font-size:15px!important}
.mtn b,.mr span,.mr b,.sum b{font-size:15px!important}
.mb small{font-size:12px!important}
.sechead h2,h4.bh,.dv .bh,.allv2 .sechead h2{font-size:18px!important;font-weight:700!important;letter-spacing:-.01em!important}
.fold>summary span,.grid2 .fold>summary span{font-size:18px!important;font-weight:700!important}
.card,.card.det,.card.flow,.card.tasks,.card.tml,.card.mres,.card.tteam,.card.mteam{border-radius:20px!important}
.card.flow{padding:28px 32px 20px!important}
@media(max-width:900px){.card.tasks,.card.tml,.card.mres,.card.det,.card.tteam,.card.mteam{border:1px solid #e2e7ed!important;box-shadow:none!important}.bil .s b,.s b{color:var(--fjord)!important}}

body .tt span,body .row .title,body .det .row .title{font-size:15px!important}
body .plk,body .plk span{font-size:13px!important}
body .mb small,body .mbars small{font-size:12px!important}
body .nkh b,body .tth b,body .mts b,body .ttb b{font-size:15px!important}
body .grid2 .sechead h2,body .sec .sechead h2{font-size:18px!important;font-weight:700!important}

/* Eine Fluchtlinie (0.9.36): Inhalte außerhalb und innerhalb der Karten beginnen am Computer 32 px, auf dem Handy 20 px innerhalb der Kartenkante */
@media(min-width:901px){
 body header,body header.dvh{padding-left:32px!important;padding-right:32px!important}
 body .sline{padding-left:32px!important;padding-right:32px!important}
 body .dvbar{padding-left:32px!important;padding-right:32px!important;box-sizing:border-box}
 body .dvbar .dvtabs{padding-left:0!important;padding-right:0!important}
 body .foot{padding-left:36px!important;padding-right:36px!important}
 body .card.tteam.tv1{padding:18px 32px!important}
 body .allv2 .card.tasks{padding:6px 32px!important}
}
@media(max-width:900px){body .card.det{padding:22px 20px!important}}
</style>
</head>
<body>
<!-- HusKI-Dashboard im Corporate Design von True Nordic. Feste Darstellung; Claude ersetzt nur den JSON-Inhalt im Daten-Block. -->
<script id="data" type="application/json">{
 "stand": "2026-12-16",
 "vermieter": "Frau Sommer",
 "testphase": {
  "feedback_faellig": "2026-12-30",
  "erledigt": false
 },
 "objekte": [
  {
   "id": "linden5",
   "kurzname": "Lindenstraße 5",
   "ort": "Aachen",
   "nutzung": "Eigentumswohnung",
   "einheiten": 1,
   "mieter": [
    {
     "id": "berg",
     "name": "Familie Berg",
     "einheit": "Whg. 2. OG",
     "miete": 820,
     "nk": 160,
     "beginn": "2019-04-01",
     "ende": "unbefristet",
     "naechste_anpassung": "2027-02-01"
    }
   ],
   "zahlungen": {
    "monat": "2026-12",
    "je_mieter": [
     {
      "mieter": "berg",
      "soll": 980,
      "ist": 980,
      "status": "bezahlt",
      "jahr_soll": 11760,
      "jahr_ist": 11760,
      "letzte_zahlung": {
       "datum": "2026-11-28",
       "betrag": 980,
       "fuer": "2026-12"
      }
     }
    ],
    "kumuliert_seit": "2026-01-01"
   },
   "aufgaben": [
    {
     "id": "a-therme-2027",
     "titel": "Gastherme: Wartungstermin vereinbaren",
     "faellig": "2027-01-15",
     "status": "offen",
     "prioritaet": "normal",
     "mieter": "berg",
     "agent": "Hausmeister",
     "zustaendig": "ich",
     "beschreibung": "Die jährliche Wartung der Gastherme ist im Januar fällig. Die letzte Wartung war im Januar 2026.",
     "warum": "Ohne regelmäßige Wartung drohen Ausfälle im Winter, und der Versicherungsschutz kann leiden. Die Kosten sind als Betriebskosten umlagefähig.",
     "quelle": {
      "art": "Rechnung",
      "titel": "Wartungsrechnung Heizungsbau, Januar 2026",
      "datum": "2026-01-20"
     },
     "naechster_schritt": "Entwurf einer Terminanfrage an den Heizungsbauer liegt bereit, mit zwei Terminvorschlägen der Mieterin."
    },
    {
     "id": "a-hausgeld-2026",
     "titel": "Hausgeld-Abrechnung 2026 der WEG prüfen",
     "faellig": "2027-03-31",
     "status": "offen",
     "prioritaet": "normal",
     "agent": "Buchhalter",
     "zustaendig": "ich",
     "beschreibung": "Die Verwaltung schickt die Jahresabrechnung 2026 für das Hausgeld. HusKI gleicht sie mit Ihren Zahlungen ab und markiert, welche Posten auf die Mieter umlegbar sind.",
     "warum": "Sie ist die Grundlage für Ihre Betriebskostenabrechnung an die Mieter. Fehler fallen sonst erst auf, wenn es zu spät ist.",
     "quelle": {
      "art": "Protokoll",
      "titel": "Eigentümerversammlung 2026, TOP 3",
      "datum": "2026-06-12"
     },
     "naechster_schritt": "Abwarten, bis die Abrechnung kommt. HusKI meldet sich dann mit dem Prüfergebnis."
    },
    {
     "titel": "Rauchwarnmelder: jährliche Funktionsprüfung",
     "faellig": "2027-03-15",
     "status": "offen",
     "prioritaet": "normal",
     "agent": "Fristenwächter",
     "zustaendig": "ich"
    },
    {
     "id": "a-l5-2026-01",
     "titel": "Rechnung L5-2026-01 Strom/Gas an Familie Berg freigeben (412,30 €)",
     "faellig": "2027-01-10",
     "status": "offen",
     "prioritaet": "normal",
     "agent": "Mieterbetreuer",
     "zustaendig": "ich",
     "mieter": "berg",
     "vorgang": "L5-2026-01",
     "beschreibung": "Sie haben die Stadtwerke-Abrechnung für Strom und Gas (412,30 €) bezahlt. Laut Mietvertrag trägt Familie Berg diese Kosten. Die Rechnung an Familie Berg liegt als Entwurf bereit.",
     "warum": "Ohne Rechnung bleibt das Geld bei Ihnen hängen, und in der Anlage V fehlt die Erstattung.",
     "quelle": {
      "art": "Kontoauszug",
      "titel": "Zahlung Stadtwerke, August 2026",
      "datum": "2026-08-14"
     },
     "naechster_schritt": "Entwurf prüfen und versenden. Danach steht die Forderung überall auf „in Rechnung gestellt“."
    }
   ],
   "fristen": [
    {
     "titel": "Indexmiete prüfbar",
     "datum": "2027-02-01",
     "mieter": "berg",
     "beschreibung": "Die letzte Anpassung der Indexmiete liegt dann zwölf Monate zurück. Eine neue Erhöhung ist ab diesem Tag möglich.",
     "warum": "Jeder Monat ohne Anpassung ist entgangene Miete, denn rückwirkend darf man nicht erhöhen.",
     "quelle": {
      "art": "Mietvertrag",
      "titel": "Mietvertrag, § 4 Indexmiete",
      "datum": ""
     },
     "naechster_schritt": "HusKI rechnet mit dem aktuellen Verbraucherpreisindex nach und entwirft das Erhöhungsschreiben."
    }
   ],
   "neue_belege": 2,
   "beteiligte": [
    {
     "rolle": "WEG-Verwaltung",
     "name": "Hausverwaltung Kramer",
     "kontakt": "info@hv-kramer.example",
     "zuletzt": "vor 3 Tagen: Wirtschaftsplan 2027"
    },
    {
     "rolle": "Mieter",
     "name": "Familie Berg",
     "zuletzt": "12. Dez.: Frage zur Heizung"
    },
    {
     "rolle": "Heizungsfirma",
     "name": "Wärmetechnik Lux",
     "zuletzt": "Wartung Jan. 2026"
    },
    {
     "rolle": "Steuerberater",
     "name": "Kanzlei Roth",
     "zuletzt": "März: Anlage V 2025"
    }
   ],
   "weg": {
    "verwaltung": "Hausverwaltung Kramer",
    "letzte_versammlung": "2026-06-12",
    "protokoll": "01_Objekt/WEG/Protokoll_ETV_2026-06-12.pdf",
    "beschluesse": [
     {
      "top": "TOP 4",
      "titel": "Angebote für Fassadenanstrich einholen",
      "zustaendig": "verwaltung",
      "frist": "2026-09-30",
      "status": "offen"
     },
     {
      "top": "TOP 6",
      "titel": "Fahrradkeller: Beleuchtung erneuern",
      "zustaendig": "verwaltung",
      "frist": "2026-11-30",
      "status": "offen"
     },
     {
      "top": "TOP 7",
      "titel": "Rauchwarnmelder-Wartung beauftragen",
      "zustaendig": "verwaltung",
      "frist": "2026-08-31",
      "status": "erledigt"
     },
     {
      "top": "TOP 9",
      "titel": "Sonderumlage Dach: Zahlung Eigentümer",
      "zustaendig": "ich",
      "frist": "2027-01-15",
      "status": "offen"
     }
    ]
   }
  },
  {
   "id": "markt12",
   "kurzname": "Am Markt 12",
   "ort": "Hannover",
   "nutzung": "Gewerbe",
   "einheiten": 3,
   "mieter": [
    {
     "id": "cafe",
     "name": "Café Nord",
     "einheit": "EG links",
     "miete": 1800,
     "nk": 300,
     "beginn": "2021-01-01",
     "ende": "2031-12-31",
     "naechste_anpassung": "2027-01-01"
    },
    {
     "id": "lenz",
     "name": "Praxis Dr. Lenz",
     "einheit": "1. OG",
     "miete": 3100,
     "nk": 500,
     "beginn": "2017-02-01",
     "ende": "2027-01-31",
     "naechste_anpassung": "–"
    },
    {
     "id": "weber",
     "name": "Optik Weber",
     "einheit": "EG rechts",
     "miete": 1500,
     "nk": 250,
     "beginn": "2023-07-01",
     "ende": "2028-06-30",
     "naechste_anpassung": "2027-07-01"
    }
   ],
   "zahlungen": {
    "monat": "2026-12",
    "je_mieter": [
     {
      "mieter": "cafe",
      "soll": 2100,
      "ist": 2100,
      "status": "bezahlt",
      "jahr_soll": 25200,
      "jahr_ist": 25200,
      "letzte_zahlung": {
       "datum": "2026-12-01",
       "betrag": 2100,
       "fuer": "2026-12"
      }
     },
     {
      "mieter": "lenz",
      "soll": 3600,
      "ist": 3600,
      "status": "bezahlt",
      "jahr_soll": 43200,
      "jahr_ist": 43200,
      "letzte_zahlung": {
       "datum": "2026-11-30",
       "betrag": 3600,
       "fuer": "2026-12"
      }
     },
     {
      "mieter": "weber",
      "soll": 1750,
      "ist": 500,
      "status": "teilweise",
      "jahr_soll": 21000,
      "jahr_ist": 19750,
      "letzte_zahlung": {
       "datum": "2026-12-02",
       "betrag": 500,
       "fuer": "2026-12"
      }
     }
    ],
    "kumuliert_seit": "2026-01-01"
   },
   "aufgaben": [
    {
     "titel": "Zahlungserinnerung Optik Weber freigeben",
     "faellig": "2026-12-18",
     "status": "offen",
     "prioritaet": "hoch",
     "mieter": "weber",
     "agent": "Kassenwart",
     "zustaendig": "ich"
    },
    {
     "titel": "Dachdecker Krause: zweites Angebot Dachrinne",
     "faellig": "2026-12-22",
     "status": "offen",
     "prioritaet": "normal",
     "agent": "Hausmeister",
     "zustaendig": "handwerker"
    },
    {
     "titel": "USt-Option im Mietvertrag Café Nord klären",
     "faellig": "2027-01-10",
     "status": "wartet",
     "prioritaet": "normal",
     "mieter": "cafe",
     "agent": "Buchhalter",
     "zustaendig": "ich"
    }
   ],
   "fristen": [
    {
     "titel": "Zinsbindung Darlehen endet",
     "datum": "2027-06-30"
    },
    {
     "titel": "Mietvertrag Praxis: Verlängerungsoption",
     "datum": "2027-01-31",
     "mieter": "lenz"
    }
   ],
   "neue_belege": 4,
   "beteiligte": [
    {
     "rolle": "Mieter",
     "name": "Café Nord, Praxis Dr. Lenz, Optik Weber",
     "zuletzt": "6. Dez.: Teilzahlung Optik Weber"
    },
    {
     "rolle": "Dachdecker",
     "name": "Dachdecker Krause",
     "zuletzt": "10. Dez.: Rechnung Rinne"
    },
    {
     "rolle": "Bank",
     "name": "Darlehen Hausbank",
     "zuletzt": "Zinsbindung bis Juni 2027"
    },
    {
     "rolle": "Steuerberater",
     "name": "Kanzlei Roth",
     "zuletzt": "März: Anlage V 2025"
    }
   ]
  }
 ],
 "quellen": [
  {
   "name": "E-Mail",
   "art": "mail",
   "status": "aktiv",
   "info": "E-Mail · Gmail, neue Mails täglich"
  },
  {
   "name": "Fotos & Scans",
   "art": "foto",
   "status": "aktiv",
   "info": "Handy-Fotos und Scan-App · landen in HusKI/_Eingang"
  },
  {
   "name": "Ablage",
   "art": "ordner",
   "status": "aktiv",
   "info": "Google Drive (Ordner HusKI/) für die dauerhafte Akte · einzelne Dateien können Sie auch direkt in den Chat ziehen, HusKI legt sie dann hier ab"
  },
  {
   "name": "Kontoauszüge",
   "art": "bank",
   "status": "aktiv",
   "info": "CSV-Export der Bank im Ordner auf Ihrem Computer"
  },
  {
   "name": "Kalender",
   "art": "kalender",
   "status": "ausstehend",
   "info": "noch nicht verbunden: Fristen als Termine"
  }
 ],
 "agenten": [
  {
   "name": "Postbote",
   "rolle": "Posteingang",
   "aufgaben": [
    "liest täglich neue Mails, Scans und Fotos",
    "erkennt Rechnungen, Bescheide und Mieterpost",
    "legt alles im richtigen Objektordner ab"
   ],
   "rhythmus": "täglich",
   "status": "aktiv",
   "letzter_lauf": "2026-12-16",
   "ergebnis": "6 Dokumente zugeordnet",
   "quellen": [
    "E-Mail",
    "Fotos & Scans",
    "Ablage"
   ],
   "liefert": [
    "belege"
   ],
   "zuletzt": "vor 12 Min.",
   "icon": "post",
   "braucht_computer": false,
   "je_objekt": {
    "linden5": {
     "zuletzt": "vor 1 Std.",
     "ergebnis": "2 Dokumente zugeordnet"
    },
    "markt12": {
     "zuletzt": "vor 12 Min.",
     "ergebnis": "4 Dokumente zugeordnet"
    }
   },
   "zeitplan": "täglich um 7:40 Uhr",
   "naechster_lauf": "2026-12-17T07:40"
  },
  {
   "name": "Buchhalter",
   "rolle": "Belege, Finanzen & Umsatzsteuer",
   "aufgaben": [
    "erfasst Belege mit Betrag, Kostenart und Objekt",
    "erstellt am 8. den Monatsabschluss und verfolgt Darlehen und Zinsbindung",
    "bereitet bei Gewerbe mit Option die Umsatzsteuer-Voranmeldung vor"
   ],
   "rhythmus": "laufend · am 8.",
   "status": "aktiv",
   "letzter_lauf": "2026-12-08",
   "ergebnis": "November abgeschlossen",
   "quellen": [
    "Ablage",
    "Kontoauszüge"
   ],
   "liefert": [
    "belege",
    "monat"
   ],
   "zuletzt": "vor 40 Min.",
   "icon": "buch",
   "braucht_computer": true,
   "je_objekt": {
    "linden5": {
     "zuletzt": "vor 2 Tagen",
     "ergebnis": "2 Belege erfasst"
    },
    "markt12": {
     "zuletzt": "vor 40 Min.",
     "ergebnis": "Voranmeldung bis 10. Jan., Zinsbindung Juni 2027"
    }
   },
   "zeitplan": "laufend nach dem Postboten, Abschluss am 8. um 8:10 Uhr",
   "naechster_lauf": "2027-01-08T08:10"
  },
  {
   "name": "Kassenwart",
   "rolle": "Mieteingänge",
   "aufgaben": [
    "prüft am 6. Soll und Ist je Mieter",
    "erkennt Rückstände und Teilzahlungen",
    "entwirft freundliche Zahlungserinnerungen"
   ],
   "rhythmus": "monatlich am 6.",
   "status": "aktiv",
   "letzter_lauf": "2026-12-06",
   "ergebnis": "1 Rückstand",
   "quellen": [
    "Kontoauszüge"
   ],
   "liefert": [
    "entwuerfe",
    "monat"
   ],
   "zuletzt": "am 6. Dez.",
   "icon": "kasse",
   "braucht_computer": true,
   "je_objekt": {
    "linden5": {
     "zuletzt": "am 6. Dez.",
     "ergebnis": "alle Mieten da"
    },
    "markt12": {
     "zuletzt": "am 6. Dez.",
     "ergebnis": "1 Rückstand"
    }
   },
   "zeitplan": "monatlich am 6. um 8:20 Uhr",
   "naechster_lauf": "2027-01-06T08:20"
  },
  {
   "name": "Fristenwächter",
   "rolle": "Fristen, Pflichten & Mietrecht",
   "aufgaben": [
    "überwacht Vertragsenden, Kündigungsfristen und WEG-Beschlüsse",
    "prüft Rauchmelder, Heizkosten, CO₂-Aufteilung und Verkehrssicherung",
    "meldet Neuerungen im Mietrecht, die Ihre Verträge betreffen"
   ],
   "rhythmus": "montags",
   "status": "aktiv",
   "letzter_lauf": "2026-12-14",
   "ergebnis": "4 Fristen im Blick",
   "quellen": [
    "Ablage",
    "Kalender"
   ],
   "liefert": [
    "entwuerfe",
    "instand"
   ],
   "zuletzt": "am Montag",
   "icon": "frist",
   "braucht_computer": false,
   "je_objekt": {
    "linden5": {
     "zuletzt": "am Montag",
     "ergebnis": "2 WEG-Beschlüsse überfällig"
    },
    "markt12": {
     "zuletzt": "am Montag",
     "ergebnis": "2 Fristen im Blick"
    }
   },
   "zeitplan": "montags um 7:50 Uhr",
   "naechster_lauf": "2026-12-21T07:50"
  },
  {
   "name": "Hausmeister",
   "rolle": "Instandhaltung",
   "aufgaben": [
    "nimmt Schadensmeldungen auf",
    "plant Wartungen und Prüftermine",
    "vergleicht Angebote von Handwerkern"
   ],
   "rhythmus": "bei Meldung",
   "status": "aktiv",
   "letzter_lauf": "2026-12-11",
   "ergebnis": "2 Vorgänge offen",
   "quellen": [
    "E-Mail",
    "Fotos & Scans"
   ],
   "liefert": [
    "instand"
   ],
   "zuletzt": "gestern",
   "icon": "werkzeug",
   "braucht_computer": false,
   "je_objekt": {
    "linden5": {
     "zuletzt": "vor 7 Tagen",
     "ergebnis": "1 Vorgang offen"
    },
    "markt12": {
     "zuletzt": "gestern",
     "ergebnis": "1 Vorgang offen"
    }
   },
   "zeitplan": "bei neuer Meldung, sonst am 1. um 9:10 Uhr",
   "naechster_lauf": "2027-01-01T09:10"
  },
  {
   "name": "Mieterbetreuer",
   "rolle": "Korrespondenz",
   "aufgaben": [
    "entwirft Antworten auf Mieterpost",
    "achtet auf Ton und Mietrecht",
    "nichts geht ohne Ihre Freigabe raus"
   ],
   "rhythmus": "bei Bedarf",
   "status": "aktiv",
   "letzter_lauf": "2026-12-12",
   "ergebnis": "1 Entwurf freigegeben",
   "quellen": [
    "E-Mail"
   ],
   "liefert": [
    "entwuerfe"
   ],
   "zuletzt": "vor 4 Tagen",
   "icon": "dialog",
   "braucht_computer": false,
   "je_objekt": {
    "linden5": {
     "zuletzt": "vor 4 Tagen",
     "ergebnis": "1 Entwurf freigegeben"
    },
    "markt12": {
     "zuletzt": "vor 2 Tagen",
     "ergebnis": "2 Entwürfe offen"
    }
   },
   "zeitplan": "bei neuer Mieterpost (nach dem Postboten)",
   "naechster_lauf": "2026-12-17T07:55"
  },
  {
   "name": "Mieterwechsel",
   "rolle": "Kündigung bis Neuvermietung",
   "icon": "schluessel",
   "aufgaben": [
    "prüft Kündigungen und berechnet das Vertragsende",
    "bereitet Inserat, Mieterauswahl und Übergabeprotokoll vor",
    "erstellt die Kautionsabrechnung"
   ],
   "rhythmus": "bei Bedarf",
   "status": "aktiv",
   "letzter_lauf": "2026-12-14",
   "zuletzt": "vor 2 Tagen",
   "ergebnis": "1 Vertragsende in 46 Tagen",
   "quellen": [
    "E-Mail",
    "Fotos & Scans",
    "Ablage"
   ],
   "liefert": [
    "entwuerfe"
   ],
   "braucht_computer": false,
   "je_objekt": {
    "linden5": {
     "zuletzt": "",
     "ergebnis": "bereit · kein Wechsel geplant"
    },
    "markt12": {
     "zuletzt": "vor 2 Tagen",
     "ergebnis": "Praxis Dr. Lenz: Vertragsende in 46 Tagen"
    }
   },
   "zeitplan": "wöchentlich mittwochs um 8:30 Uhr, solange ein Wechsel läuft",
   "naechster_lauf": "2026-12-23T08:30"
  },
  {
   "name": "Steuerfuchs",
   "rolle": "Jahresabschluss",
   "aufgaben": [
    "bereitet die Betriebskostenabrechnung vor",
    "stellt die Anlage V je Objekt zusammen",
    "übergibt das Paket an Ihren Steuerberater"
   ],
   "rhythmus": "jährlich ab 1. März",
   "status": "geplant",
   "letzter_lauf": "2026-03-22",
   "ergebnis": "startet am 1. März",
   "quellen": [
    "Ablage",
    "Kontoauszüge"
   ],
   "liefert": [
    "nk",
    "anlagev"
   ],
   "zuletzt": "im März",
   "icon": "steuer",
   "braucht_computer": false,
   "je_objekt": {
    "linden5": {
     "zuletzt": "",
     "ergebnis": "startet am 1. März"
    },
    "markt12": {
     "zuletzt": "",
     "ergebnis": "startet am 1. März"
    }
   },
   "zeitplan": "jährlich ab 1. März um 8:50 Uhr",
   "naechster_lauf": "2027-03-01T08:50"
  }
 ],
 "ergebnisse": {
  "entwuerfe": {
   "name": "Korrespondenz",
   "unter": "was auf Sie oder eine Antwort wartet",
   "eintraege": [
    {
     "objekt": "linden5",
     "mieter": "berg",
     "datum": "2026-12-16",
     "vorgang": "L5-2026-01",
     "titel": "Rechnung L5-2026-01 Strom/Gas an Familie Berg (412,30 €)",
     "status": "Entwurf",
     "kontext": "Vorgestreckte Stadtwerke-Abrechnung, laut Mietvertrag von Familie Berg zu tragen. Der Entwurf mit PDF wartet auf Ihre Freigabe."
    },
    {
     "objekt": "linden5",
     "datum": "2026-12-16",
     "titel": "Erinnerung an Hausverwaltung Kramer: TOP 4 und TOP 6 überfällig",
     "status": "Entwurf",
     "kontext": "Beide Beschlüsse sind seit Wochen überfällig. Der Entwurf erinnert die Verwaltung freundlich, mit Frist 15. Januar."
    },
    {
     "objekt": "markt12",
     "mieter": "weber",
     "datum": "2026-12-16",
     "titel": "Zahlungserinnerung Optik Weber",
     "status": "Entwurf",
     "kontext": "Dezembermiete nur teilweise bezahlt (500 von 1.750 €). Entwurf mit Bitte um Ausgleich bis 23. Dezember."
    },
    {
     "objekt": "markt12",
     "mieter": "lenz",
     "datum": "2026-12-14",
     "titel": "Hinweis Verlängerungsoption an Praxis Dr. Lenz",
     "status": "Entwurf",
     "kontext": "Der Mietvertrag endet am 31. Januar. Der Entwurf weist auf die Verlängerungsoption hin."
    },
    {
     "objekt": "linden5",
     "datum": "2026-12-15",
     "titel": "Anfrage Fernwärme an Stadtwerke",
     "status": "nicht zugestellt",
     "hinweis": "",
     "kontext": "Die Mail kam nicht an: Die Adresse leitet an eine andere Firma weiter, deren Server sie abgelehnt hat. Am besten anrufen und die richtige Adresse erfragen."
    },
    {
     "objekt": "markt12",
     "datum": "2026-12-08",
     "titel": "Nachfrage Angebot Dachrinne an Dachdecker Krause",
     "status": "von Ihnen versendet",
     "kontext": "Zweites Angebot für die Dachrinne angefragt. Ohne Antwort erinnert HusKI Sie nach 14 Tagen."
    },
    {
     "objekt": "linden5",
     "mieter": "berg",
     "datum": "2026-12-12",
     "titel": "Antwort an Familie Berg: Heizung",
     "status": "von Ihnen versendet",
     "antwort": "Familie Berg: Termin für den Heizungsbauer passt am 8. Januar"
    }
   ]
  },
  "belege": {
   "name": "Belege",
   "unter": "erfasst und zugeordnet",
   "eintraege": [
    {
     "objekt": "markt12",
     "datum": "2026-12-15",
     "titel": "Stadtwerke Hannover · Abschlag",
     "betrag": 640,
     "kostenart": "Versorgung (umlagefähig)",
     "status": "zugeordnet"
    },
    {
     "objekt": "markt12",
     "datum": "2026-12-10",
     "titel": "Dachdecker Krause · Reparatur Rinne",
     "betrag": 410,
     "kostenart": "Instandhaltung",
     "status": "zugeordnet"
    },
    {
     "objekt": "markt12",
     "datum": "2026-12-05",
     "titel": "Gebäudeversicherung · Jahresbeitrag",
     "betrag": 1280,
     "kostenart": "Versicherung (umlagefähig)",
     "status": "zugeordnet"
    },
    {
     "objekt": "markt12",
     "datum": "2026-12-03",
     "titel": "Bank · Darlehenszinsen",
     "betrag": 1150,
     "kostenart": "Schuldzinsen",
     "status": "zugeordnet"
    },
    {
     "objekt": "linden5",
     "datum": "2026-12-14",
     "titel": "Schornsteinfeger",
     "betrag": 84,
     "kostenart": "Wartung (umlagefähig)",
     "status": "zugeordnet"
    },
    {
     "objekt": "linden5",
     "datum": "2026-12-02",
     "titel": "WEG · Hausgeld Dezember",
     "betrag": 310,
     "kostenart": "Hausgeld",
     "status": "zugeordnet"
    },
    {
     "objekt": "linden5",
     "datum": "2026-11-18",
     "titel": "Heizungsbau · Wartung Gastherme",
     "betrag": 132.66,
     "kostenart": "Wartung (umlagefähig)",
     "status": "zugeordnet"
    },
    {
     "objekt": "linden5",
     "datum": "2026-08-14",
     "titel": "Stadtwerke · Abrechnung",
     "betrag": 412.3,
     "kostenart": "Versorgung (umlagefähig)",
     "status": "zugeordnet"
    },
    {
     "objekt": "markt12",
     "datum": "2026-06-22",
     "titel": "Dachdecker · Reparatur Dachrinne",
     "betrag": 1380,
     "kostenart": "Instandhaltung",
     "status": "zugeordnet"
    },
    {
     "objekt": "linden5",
     "datum": "2026-02-15",
     "titel": "Stadt · Grundbesitzabgaben Q1",
     "betrag": 86.5,
     "kostenart": "Grundsteuer (umlagefähig)",
     "status": "zugeordnet"
    },
    {
     "objekt": "markt12",
     "datum": "2026-02-15",
     "titel": "Stadt · Grundbesitzabgaben Q1",
     "betrag": 640,
     "kostenart": "Grundsteuer (umlagefähig)",
     "status": "zugeordnet"
    },
    {
     "objekt": "markt12",
     "datum": "2026-01-10",
     "titel": "Versicherung · Haftpflicht",
     "betrag": 180,
     "kostenart": "Versicherung (umlagefähig)",
     "status": "zugeordnet"
    }
   ]
  },
  "monat": {
   "name": "Mietkonto 2026",
   "unter": "Wirtschaftsjahr Januar bis Dezember, laut Kontoauszug",
   "eintraege": [
    {
     "objekt": "linden5",
     "monat": "2026-01",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-01",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-02",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       86.5,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-02",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       640,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-03",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-03",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-04",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-04",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-05",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       86.5,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-05",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       640,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-06",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-06",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ],
      [
       "Dachrinne Reparatur",
       1380,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-07",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-07",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-08",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       86.5,
       "aus"
      ]
     ],
     "status": "belegt",
     "forderungen": [
      {
       "titel": "Stadtwerke-Abrechnung Strom/Gas – Rechnung L5-2026-01 an Familie Berg",
       "betrag": 412.3,
       "mieter": "berg",
       "status": "offen",
       "vorgang": "L5-2026-01"
      }
     ]
    },
    {
     "objekt": "markt12",
     "monat": "2026-08",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       640,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-09",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-09",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-10",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "belegt",
     "forderungen": [
      {
       "titel": "Betriebskosten-Vorauszahlung Jan–Okt (10 × 150 €) – laut Mietvertrag geschuldet, nicht gezahlt",
       "betrag": 1500,
       "mieter": "berg",
       "status": "offen"
      }
     ]
    },
    {
     "objekt": "markt12",
     "monat": "2026-10",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-11",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       86.5,
       "aus"
      ],
      [
       "Wartung Gastherme",
       132.66,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "markt12",
     "monat": "2026-11",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       1750,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ],
      [
       "Grundbesitzabgaben",
       640,
       "aus"
      ]
     ],
     "status": "belegt"
    },
    {
     "objekt": "linden5",
     "monat": "2026-12",
     "posten": [
      [
       "Miete Familie Berg",
       980,
       "ein"
      ],
      [
       "Hausgeld",
       310,
       "aus"
      ],
      [
       "Darlehensrate",
       420,
       "aus"
      ]
     ],
     "status": "erwartet"
    },
    {
     "objekt": "markt12",
     "monat": "2026-12",
     "posten": [
      [
       "Miete Café Nord",
       2100,
       "ein"
      ],
      [
       "Miete Praxis Dr. Lenz",
       3600,
       "ein"
      ],
      [
       "Miete Optik Weber",
       500,
       "ein"
      ],
      [
       "Darlehensrate",
       2150,
       "aus"
      ],
      [
       "Versicherungen",
       180,
       "aus"
      ]
     ],
     "status": "belegt"
    }
   ]
  },
  "instand": {
   "name": "Instandhaltung",
   "unter": "Schäden, Wartungen, Angebote",
   "eintraege": [
    {
     "objekt": "markt12",
     "datum": "2026-12-11",
     "titel": "Dachrinne undicht · 2 Angebote",
     "status": "Angebote vergleichen",
     "kontext": "Die Dachrinne über dem Café tropft bei Regen. Zwei Angebote liegen vor, ein drittes ist angefragt; danach entscheiden Sie, wer den Auftrag bekommt."
    },
    {
     "objekt": "linden5",
     "mieter": "berg",
     "datum": "2026-12-09",
     "titel": "Gastherme · Jahreswartung",
     "status": "Termin offen",
     "kontext": ""
    },
    {
     "objekt": "linden5",
     "datum": "2026-11-18",
     "titel": "Gastherme · Jahreswartung",
     "status": "erledigt",
     "zahlung": "bezahlt · 18. Nov.",
     "kontext": "Jährliche Pflichtwartung durch den Heizungsbauer, ohne Mängel. Die Kosten sind auf den Mieter umlegbar."
    }
   ]
  },
  "nk": {
   "name": "Betriebskosten 2026",
   "unter": "laufendes Jahr, vorläufig",
   "laufend": [
    {
     "objekt": "linden5",
     "mieter": "berg",
     "titel": "Familie Berg",
     "plan_umlagefaehig": 1800,
     "voraus_monat": 150,
     "voraus_seit": "2026-11",
     "voraus_ist": 300,
     "quelle": "Wirtschaftsplan 2026 der WEG",
     "voraus_gefordert": 1500
    },
    {
     "objekt": "markt12",
     "mieter": "cafe",
     "titel": "Café Nord",
     "plan_umlagefaehig": 3700,
     "voraus_monat": 300,
     "voraus_seit": "2026-01",
     "voraus_ist": 3600,
     "quelle": "Kostenschätzung aus Vorjahr"
    },
    {
     "objekt": "markt12",
     "mieter": "lenz",
     "titel": "Praxis Dr. Lenz",
     "plan_umlagefaehig": 5800,
     "voraus_monat": 500,
     "voraus_seit": "2026-01",
     "voraus_ist": 6000,
     "quelle": "Kostenschätzung aus Vorjahr"
    }
   ],
   "vorjahr": {
    "name": "Abrechnung 2025",
    "eintraege": [
     {
      "objekt": "markt12",
      "mieter": "cafe",
      "titel": "Café Nord",
      "kosten": 3780,
      "voraus": 3600,
      "status": "von Ihnen versendet"
     },
     {
      "objekt": "markt12",
      "mieter": "lenz",
      "titel": "Praxis Dr. Lenz",
      "kosten": 5650,
      "voraus": 6000,
      "status": "von Ihnen versendet"
     },
     {
      "objekt": "markt12",
      "mieter": "weber",
      "titel": "Optik Weber",
      "kosten": 3120,
      "voraus": 3000,
      "status": "von Ihnen versendet"
     },
     {
      "objekt": "linden5",
      "mieter": "berg",
      "titel": "Familie Berg",
      "kosten": 1890,
      "voraus": 1920,
      "status": "von Ihnen versendet"
     }
    ]
   },
   "eintraege": []
  },
  "anlagev": {
   "name": "Anlage V 2026",
   "unter": "Prognose Einkünfte aus Vermietung",
   "eintraege": [
    {
     "objekt": "linden5",
     "titel": "Lindenstraße 5",
     "einnahmen": 11640,
     "posten": [
      [
       "AfA",
       3200
      ],
      [
       "Schuldzinsen",
       0
      ],
      [
       "Hausgeld (nicht umlagefähig)",
       1150
      ],
      [
       "Instandhaltung",
       640
      ]
     ],
     "status": "an Steuerberater"
    },
    {
     "objekt": "markt12",
     "titel": "Am Markt 12",
     "einnahmen": 88200,
     "posten": [
      [
       "AfA",
       14800
      ],
      [
       "Schuldzinsen",
       13900
      ],
      [
       "Instandhaltung",
       6200
      ],
      [
       "Verwaltung & Sonstiges",
       2100
      ]
     ],
     "status": "an Steuerberater"
    }
   ],
   "prognose": [
    {
     "objekt": "linden5",
     "stand": "2026-12-16",
     "einnahmen": [
      [
       "Kaltmiete",
       11760,
       "Kontoauszüge Jan–Dez"
      ],
      [
       "Betriebskosten-Vorauszahlungen",
       300,
       "Kontoauszüge Nov–Dez"
      ]
     ],
     "werbungskosten": [
      [
       "Schuldzinsen Darlehen",
       2140,
       "Zinsanteil laut Darlehenskonto"
      ],
      [
       "AfA Gebäude (2 %)",
       3180,
       "Kaufpreisanteil Gebäude laut Kaufvertrag"
      ],
      [
       "Hausgeld ohne Rücklage",
       2580,
       "Wirtschaftsplan 2026"
      ],
      [
       "Grundbesitzabgaben",
       346,
       "Bescheid 2026"
      ],
      [
       "Wartung Gastherme",
       132.66,
       "Rechnung November"
      ]
     ],
     "hinweise": [
      "Instandhaltungsrücklage im Hausgeld ist erst absetzbar, wenn die WEG sie tatsächlich ausgibt."
     ],
     "ausblick": [
      [
       "Betriebskosten-Nachzahlung 2026 (Prognose)",
       1500,
       "aus Betriebskosten 2026 – Einnahme im Jahr der Zahlung, voraussichtlich 2027"
      ],
      [
       "Erstattung Strom/Gas durch Familie Berg",
       412.3,
       "Rechnung L5-2026-01 – Einnahme im Jahr der Zahlung",
       "L5-2026-01"
      ]
     ]
    },
    {
     "objekt": "markt12",
     "stand": "2026-12-16",
     "einnahmen": [
      [
       "Kaltmiete",
       88150,
       "Kontoauszüge Jan–Dez"
      ],
      [
       "Betriebskosten-Vorauszahlungen",
       13200,
       "Kontoauszüge Jan–Dez"
      ]
     ],
     "werbungskosten": [
      [
       "Schuldzinsen Darlehen",
       13800,
       "Zinsanteil laut Darlehenskonto"
      ],
      [
       "AfA Gebäude (2 %)",
       18400,
       "Anlageverzeichnis"
      ],
      [
       "Umlagefähige Betriebskosten",
       11300,
       "Belege 2026"
      ],
      [
       "Reparatur Dachrinne",
       1380,
       "Rechnung Juni"
      ],
      [
       "Versicherungen",
       2160,
       "Belege 2026"
      ]
     ],
     "hinweise": []
    }
   ],
   "grenzsteuersatz": null
  }
 },
 "bilanz": {
  "zeitraum": "Dezember",
  "je_objekt": {
   "linden5": {
    "dokumente": 7,
    "buchungen": 9,
    "entwuerfe": 2,
    "minuten_gespart": 60
   },
   "markt12": {
    "dokumente": 16,
    "buchungen": 22,
    "entwuerfe": 3,
    "minuten_gespart": 155
   }
  }
 },
 "protokoll": [
  {
   "zeit": "10:26",
   "agent": "Fristenwächter",
   "objekt": "linden5",
   "text": "2 Beschlüsse der Eigentümerversammlung überfällig: Erinnerung an die Verwaltung entworfen"
  },
  {
   "zeit": "10:18",
   "agent": "Postbote",
   "objekt": "markt12",
   "text": "Rechnung Stadtwerke Hannover erkannt und Am Markt 12 zugeordnet"
  },
  {
   "zeit": "09:12",
   "agent": "Mieterwechsel",
   "objekt": "markt12",
   "mieter": "lenz",
   "text": "Vertragsende Praxis Dr. Lenz am 31. Jan.: Fragen zur Verlängerung als Entwurf vorbereitet"
  },
  {
   "zeit": "09:51",
   "agent": "Buchhalter",
   "objekt": "markt12",
   "text": "Gebäudeversicherung als umlagefähig verbucht"
  },
  {
   "zeit": "09:40",
   "agent": "Postbote",
   "objekt": "linden5",
   "text": "Foto der Schornsteinfeger-Rechnung gelesen und abgelegt"
  },
  {
   "zeit": "gestern",
   "agent": "Hausmeister",
   "objekt": "markt12",
   "text": "Zweites Angebot für die Dachrinne angefordert"
  },
  {
   "zeit": "gestern",
   "agent": "Fristenwächter",
   "objekt": "markt12",
   "mieter": "lenz",
   "text": "Verlängerungsoption Praxis Dr. Lenz: Hinweis entworfen"
  },
  {
   "zeit": "Sa.",
   "agent": "Mieterbetreuer",
   "objekt": "linden5",
   "mieter": "berg",
   "text": "Antwort an Familie Berg zur Heizung entworfen – von Ihnen freigegeben und versendet"
  },
  {
   "zeit": "6. Dez.",
   "agent": "Kassenwart",
   "objekt": "markt12",
   "mieter": "weber",
   "text": "Teilzahlung Optik Weber erkannt, Erinnerung vorbereitet"
  }
 ]
}
</script>
<div class="wrap" id="app"></div>
<button class="fab" id="fab" aria-label="Frag HusKI"><span class="mic"><svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg></span><span class="t">Frag HusKI</span></button>
<div class="ask" id="ask" hidden role="dialog" aria-label="Frag HusKI"><button class="x" id="askx" aria-label="Schließen">×</button><h3>Frag HusKI</h3><p id="askctx"></p><div class="log" id="asklog" aria-live="polite"></div><div class="chips" id="askq"></div><div class="row"><textarea id="askt" rows="1" placeholder="Frage eintippen …"></textarea><button class="ib send" id="asksend" aria-label="Frage senden" title="Senden"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></div><div class="opts"><span></span><a id="askgo" target="_blank" rel="noopener">Im Chat weitermachen</a></div></div>
<script>
(function(){
const D=JSON.parse(document.getElementById('data').textContent);
const app=document.getElementById('app');
const EORD=['monat','entwuerfe','instand','nk','belege','anlagev'];const EENT=()=>Object.entries(D.ergebnisse).sort((a,b)=>{const x=EORD.indexOf(a[0]),y=EORD.indexOf(b[0]);return (x<0?99:x)-(y<0?99:y)});const EN=(k,e)=>k==='monat'?'Einnahmen & Ausgaben':k==='belege'?'Belege':String((e&&e.name)||'').replace(/\s+\d{4}$/,'');const NKX=new Set();let dv=null,DVY=0,belKat=null,JAHR=null,JLIVE='',JAHRE=[];let obj='alle',mie='alle',focus=null,shown='e:entwuerfe',selMon=null,belJahr=false;
const eur=n=>new Intl.NumberFormat('de-DE',{style:'currency',currency:'EUR',maximumFractionDigits:0}).format(n||0).replace('-','−');
const eur2=n=>new Intl.NumberFormat('de-DE',{style:'currency',currency:'EUR',minimumFractionDigits:2,maximumFractionDigits:2}).format(n||0).replace('-','−');
const dtk=s=>s?s.slice(8,10)+'.'+s.slice(5,7)+'.':'';
const VG=z=>Array.isArray(z.vorgang)?z.vorgang[0]:z.vorgang;
const ALLFO=()=>(D.ergebnisse.monat?.eintraege||[]).flatMap(e=>(e.forderungen||[]).map(z=>({...z,monat:e.monat,objekt:e.objekt})));
const VSUM=v=>ALLFO().filter(z=>VG(z)===v&&z.status!=='bezahlt').reduce((a,z)=>a+z.betrag,0);
const RGRP=fo=>{const g={};fo.forEach(z=>{const v=VG(z)||'_ohne';(g[v]=g[v]||[]).push(z)});return Object.entries(g).map(([k,ps])=>{const r=(D.ergebnisse.monat?.rechnungen||[]).find(x=>x.vorgang===k)||{};const sum=ps.reduce((a,z)=>a+z.betrag,0),st=ps.every(z=>z.status==='gestellt')?'gestellt':'offen',fd=r.faellig?days(r.faellig):null,cls=st==='gestellt'&&fd!==null?(fd<0?'crit':fd<=7?'warn':''):'';const inh=r.inhalt||[...new Set(ps.map(z=>String(z.titel).split(' – ')[0]))].join(', ');return {k,r,ps,sum,st,cls,fd,inh,nr:k==='_ohne'?'Ohne Rechnung':k}}).sort((a,b)=>(a.k==='_ohne')-(b.k==='_ohne')||String(a.r.faellig||'9').localeCompare(String(b.r.faellig||'9')))};
const FORD=fo=>{const G=RGRP(fo),tot=fo.reduce((a,z)=>a+z.betrag,0);return `<div class="ford2"><div class="fh"><b>Offene Forderungen an Mieter</b><span>${eur2(tot)}</span></div><div class="frh"><span>Rechnung</span><span>Versendet</span><span>Fällig</span><span>Status</span><span>Betrag</span></div>${G.map(g=>`<details class="fr"><summary><span class="frn"><b>${esc(g.nr)}</b><small>${esc(g.inh)}</small></span><span class="frv">${g.r.versendet?'<i>versendet </i>'+dtk(g.r.versendet):''}</span><span class="frf">${g.r.faellig?'<i>fällig </i>'+dtk(g.r.faellig):''}</span><span class="frs ${g.cls}">${g.st==='gestellt'?(g.fd!==null&&g.fd<0?'überfällig':'in Rechnung gestellt'):'noch nicht in Rechnung gestellt'}</span><span class="frb">${eur2(g.sum)}</span><span class="frm ${g.cls}">${[g.r.versendet?'versendet '+dtk(g.r.versendet):'',g.r.faellig?'fällig '+dtk(g.r.faellig):'',g.st==='gestellt'?(g.fd!==null&&g.fd<0?'überfällig':'in Rechnung gestellt'):'noch nicht in Rechnung gestellt'].filter(Boolean).join(' · ')}</span></summary><div class="frp">${g.ps.map(z=>`<div><span>${esc(String(z.titel).split(' – ')[0])}${obj==='alle'&&D.objekte.length>1?' · '+esc(O(z.objekt).kurzname):''}${z.mieter&&mie==='alle'&&(O(z.objekt).mieter||[]).length>1?' · '+esc(M(z.mieter).name):''}</span><span>${eur2(z.betrag)}</span></div>`).join('')}</div></details>`).join('')}<div class="frsum"><span>Summe</span><span>${eur2(tot)}</span></div></div>`};
const dt=s=>s&&/^\d{4}-/.test(s)?new Date(s+'T12:00').toLocaleDateString('de-DE',{day:'numeric',month:'short',year:s.slice(0,4)!==D.stand.slice(0,4)?'numeric':undefined}):(s||'–');
const today=new Date(D.stand+'T12:00');const days=s=>Math.round((new Date(s+'T12:00')-today)/864e5);
const KLAR=s=>String(s??'').replace(/(^|[\s(„"'])_Eingang/g,'$1Eingangsordner').replace(/\b0?4_Buchhaltung\/(<Jahr>|\d{4})/g,'Ordner Buchhaltung').replace(/Gesamtlauf \(manuell,\s*(\d{1,2}:\d{2})\)/g,'Komplettlauf um $1').replace(/Gesamtlauf/g,'Komplettlauf').replace(/\bTOP (\d+)/g,'Tagesordnungspunkt $1').replace(/Hausgeld-Anteil/g,'Betriebskosten-Vorauszahlung');
const esc=s=>KLAR(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const dtl=s=>{if(!s)return'';const d=new Date(s.slice(0,10)+'T12:00');return d.getDate()+'. '+d.toLocaleDateString('de-DE',{month:'short'}).replace('.','')+'.'+(s.slice(0,4)!==String(new Date().getFullYear())?' '+s.slice(0,4):'')};
const IC={foto:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l2-3h4l2 3"/><circle cx="12" cy="13.5" r="3.5"/>',mail:'<path d="M3 6h18v12H3z"/><path d="M3 7l9 6 9-6"/>',ordner:'<path d="M3 7h6l2 2h10v9H3z"/>',bank:'<path d="M3 10l9-5 9 5"/><path d="M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18"/>',kalender:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',doc:'<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/>'};
const icon=k=>`<span class="ic"><svg viewBox="0 0 24 24">${IC[k]||IC.doc}</svg></span>`;
const ZL={verwaltung:'bei der Verwaltung',handwerker:'beim Handwerker',mieter:'beim Mieter',ich:'bei Ihnen'};const AI={lauf:'<path d="M8 5l11 7-11 7z"/>',post:'<path d="M3 7h18v11H3z"/><path d="M3 8l9 6 9-6"/><path d="M16 3h5v5"/><path d="M21 3l-5 5"/>',
buch:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18h8"/>',
kasse:'<circle cx="12" cy="12" r="8.5"/><path d="M15 8.6a4 4 0 1 0 0 6.8M7.5 11h6M7.5 13.4h6"/>',
frist:'<path d="M7 3h10M7 21h10"/><path d="M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9s8 4 8 9"/>',
werkzeug:'<path d="M14.7 6.3a4 4 0 0 0 5.3 4.9l-9.4 9.4a2 2 0 0 1-2.8-2.8l9.4-9.4a4 4 0 0 1 4.9-5.3l-2.6 2.6.5 2.2 2.2.5z"/>',
dialog:'<path d="M4 5h11v8H8l-4 3z"/><path d="M15 9h5v8l-3-2h-5v-2"/>',
recht:'<path d="M12 4v16M6 20h12M5 7h14"/><path d="M5 7l-2.5 6a3 3 0 0 0 5 0zM19 7l-2.5 6a3 3 0 0 0 5 0z"/>',
schild:'<path d="M12 3l7 3v6c0 4.5-3 7.6-7 9-4-1.4-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
schluessel:'<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2 2M14 9l2 2"/>',
steuer:'<path d="M6 3h9l4 4v14H6z"/><path d="M9 16l6-6"/><circle cx="9.5" cy="10.5" r="1.2"/><circle cx="14.5" cy="15.5" r="1.2"/>'};
const aic=(k,s)=>`<span class="aic"${s?` style="width:${s}px;height:${s}px"`:''}><svg viewBox="0 0 24 24">${AI[k]||AI.post}</svg></span>`;
const LAT='<svg class="lat" viewBox="0 0 9 12"><rect x="2.5" y="0" width="4" height="1.6" rx=".6" fill="currentColor"/><rect x="1" y="2" width="7" height="8" rx="2" fill="currentColor" opacity=".9"/><rect x="3" y="4" width="3" height="4" rx="1" fill="#FFD9B0"/><rect x="2" y="10.4" width="5" height="1.6" rx=".6" fill="currentColor"/></svg>';
const QST=q=>q.status!=='aktiv'?LAT+'ausstehend':(q.veraltet?'<span class="dot warn"></span>'+esc(q.veraltet_kurz||'nicht aktuell'):'<span class="dot good"></span>aktiv');
const objs=()=>obj==='alle'?D.objekte:D.objekte.filter(o=>o.id===obj);
const O=id=>D.objekte.find(o=>o.id===id)||{};
const M=id=>D.objekte.flatMap(o=>o.mieter).find(m=>m.id===id)||{};
const fit=e=>(obj==='alle'||e.objekt===obj||e.objekt==='alle')&&(mie==='alle'||e.mieter===mie);
const KURZ=a=>{const x=AS(a);let z=WANN(a);let e=String(x.ergebnis||'').replace(/^\s*manuell gestartet:\s*/i,'').split(/;\s*/)[0];if(e.length>46)e=e.slice(0,44).replace(/\s+\S*$/,'')+' …';return a.status==='aktiv'&&z?z+' · '+e:e};
const AS=a=>{const x=obj!=='alle'&&a.je_objekt&&a.je_objekt[obj];return x?{zuletzt:x.zuletzt||a.zuletzt,ergebnis:x.ergebnis}:{zuletzt:a.zuletzt,ergebnis:a.ergebnis}};
const YMD=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const WANN=a=>{const t=String(a.letzter_lauf||'');if(/^\d{4}-\d{2}-\d{2}/.test(t)){const d=t.slice(0,10),hm=t.slice(11,16),n=new Date(),y=new Date(n.getTime()-864e5);const tag=d===YMD(n)?'heute':d===YMD(y)?'gestern':d.slice(8,10)+'.'+d.slice(5,7)+'.';return hm?tag+' '+hm:tag}return String(AS(a).zuletzt||'').replace(/\s*\(manuell gestartet\)/gi,'').replace(/\s*Uhr/,'')};
const KE=a=>{let e=String(AS(a).ergebnis||'').replace(/^\s*manuell gestartet:\s*/i,'').split(/;\s*/)[0];if(e.length>46)e=e.slice(0,44).replace(/\s+\S*$/,'')+' …';return e};
const ADOT=a=>{if(a.status!=='aktiv')return'off';if(a.warnung)return'warn';const v=(D.quellen||[]).filter(q=>q.status==='aktiv'&&q.veraltet);if(!v.length)return'good';const has=k=>v.some(q=>q.art===k);if(a.name==='Kassenwart'&&has('bank'))return'warn';if(a.name==='Postbote'&&(has('mail')||has('foto')||has('ordner')))return'warn';if(a.name==='Fristenwächter'&&has('kalender'))return'warn';return'good'};
const DU=D.anrede==='du';
const DUMAP=[['für Sie erledigt','für dich erledigt'],['So arbeitet HusKI für Sie','So arbeitet HusKI für dich'],['Ihr Team aus','Dein Team aus'],['arbeitet für Sie','arbeitet für dich'],['Ihr Team','Dein Team'],['Ihre Objekte','Deine Objekte'],['Bei Ihnen','Bei dir'],['bei Ihnen','bei dir'],['Ihren Computer','deinen Computer'],['Ihr Computer','dein Computer'],['wartet auf Sie','wartet auf dich'],['Legen Sie sich','Leg dir'],['von Ihnen versendet','von dir versendet']];
const DUIFY=h=>DU?DUMAP.reduce((s,[a,b])=>s.split(a).join(b),h):h;
const hour=()=>{const h=new Date().getHours();return h<11?'Guten Morgen':h<18?'Guten Tag':'Guten Abend'};
const where=e=>[obj==='alle'&&D.objekte.length>1&&e.objekt&&e.objekt!=='alle'?O(e.objekt).kurzname:'',mie==='alle'&&e.mieter?M(e.mieter).name:''].filter(Boolean).map(esc).join(' · ');
const cnt=k=>{if(k==='entwuerfe'){return (D.ergebnisse.entwuerfe.eintraege||[]).filter(fit).filter(e=>!(e.status==='erledigt'||(!!e.antwort&&e.offen!==true))).length}if(k==='nk'&&D.ergebnisse.nk.laufend)return D.ergebnisse.nk.laufend.filter(fit).length;if(k==='anlagev'&&D.ergebnisse.anlagev.prognose){const P=D.ergebnisse.anlagev.prognose.filter(fit);const r=P.reduce((a,e)=>a+e.einnahmen.reduce((x,p)=>x+p[1],0)-e.werbungskosten.reduce((x,p)=>x+p[1],0),0);return P.length?(r<0?'−':'+')+Math.abs(r).toLocaleString('de-DE',{minimumFractionDigits:2,maximumFractionDigits:2})+' €':0}if(k==='belege'){const cm=(D.objekte[0]?.zahlungen?.monat)||D.stand.slice(0,7);return (D.ergebnisse.belege.eintraege||[]).filter(fit).filter(e=>(e.datum||'').startsWith(cm)).length}const L=(D.ergebnisse[k].eintraege||[]).filter(fit);return L.length&&L[0].monat?new Set(L.map(e=>e.monat)).size:L.length};

const FBURL='https://claude.ai/new?q='+encodeURIComponent('/feedback – Ich möchte HusKI Feedback geben.');

const belCm=()=>(D.objekte[0]?.zahlungen?.monat)||D.stand.slice(0,7);
const belCnt=()=>{const L=(D.ergebnisse.belege.eintraege||[]).filter(fit);return {m:L.filter(e=>(e.datum||'').startsWith(belCm())).length,j:L.length}};
const MN=k=>k?new Date(k+'-15').toLocaleDateString('de-DE',{month:'long'}):'';
const DK='huski-erledigt';
function marks(){try{return JSON.parse(localStorage.getItem(DK)||'{}')}catch(e){return {}}}
function setMark(k,v){try{const m=marks();if(v)m[k]=D.stand;else delete m[k];localStorage.setItem(DK,JSON.stringify(m))}catch(e){}}
let RDONE={},RLAT={};
function isDone(k){const m=marks();return !!(m[k]&&m[k]===D.stand)||!!RDONE[k]}
const OPEN=new Set();let FLOWOPEN=false;
function TELLINK(root){const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),ns=[];while(w.nextNode()){const n=w.currentNode;if(/(0\d{2,5}[ \/-]?\d{3,}(?:[ -]?\d{2,})*)/.test(n.nodeValue)&&!n.parentElement.closest('a,button,select,textarea,script,style'))ns.push(n)}ns.forEach(n=>{const f=document.createDocumentFragment();n.nodeValue.split(/(0\d{2,5}[ \/-]?\d{3,}(?:[ -]?\d{2,})*)/).forEach((s,i)=>{if(i%2){const a=document.createElement('a');a.href='tel:'+s.replace(/[^\d+]/g,'');a.textContent=s;a.className='tel';f.appendChild(a)}else f.appendChild(document.createTextNode(s))});n.parentNode.replaceChild(f,n)})}
const cl=q=>'https://claude.ai/new?q='+encodeURIComponent(q);
let MCP=null;try{if(window.claude&&window.claude.use)window.claude.use('mcp').then(m=>{MCP=m}).catch(()=>{})}catch(e){}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-fire]');if(!b)return;e.preventDefault();e.stopPropagation();const canUse=!!(window.claude&&window.claude.use);if(!MCP&&!canUse){window.open(b.dataset.href||b.href,'_blank','noopener');return}e.stopPropagation();if(b.dataset.busy)return;
 if(!MCP){b.textContent='Verbinde …';try{MCP=await Promise.race([window.claude.use('mcp'),new Promise(r=>setTimeout(()=>r(null),5000))])}catch(x){MCP=null}if(!MCP){b.textContent='Direktstart nicht verfügbar – Seite neu laden';setTimeout(applyLive,6000);return}}
 if(trigState(b.dataset.fire)==='laeuft'){const t=b.textContent;b.textContent='Läuft bereits – bitte warten, bis er fertig ist';b.dataset.busy='1';setTimeout(()=>{b.textContent=t;delete b.dataset.busy;applyLive()},5000);return}
 b.dataset.busy='1';const old=b.textContent;b.textContent='Startet …';
 try{const inp={trigger_id:b.dataset.fire};if(b.dataset.fireText)inp.text=b.dataset.fireText;if(b.dataset.fire===D.gesamtlauf_trigger){RSTART=Date.now();applyLive()}await MCP.callTool('Claude Code Remote','fire_trigger',inp);b.textContent='✓ Gestartet – Bericht kommt als Nachricht';setTimeout(pollRuns,4000)}
 catch(err){b.textContent='Start nicht bestätigt – Status wird geprüft …';setTimeout(pollRuns,3000)}
 setTimeout(()=>{b.textContent=old;delete b.dataset.busy;applyLive()},7000)},true);
/* Live-Status (ab 0.9.24): Lauf-Zustand der geplanten Aufgaben + Schrittmeldungen des Gesamtlaufs */
const RUN={},LBL={laeuft:'läuft …',wartet:DU?'wartet auf dich':'wartet auf Sie',fertig:'fertig',fehler:'Fehler'};let LIVE=null,DISM=null;
function trigState(id){const r=RUN[id];if(!r)return null;if(/PENDING|RUNNING|QUEUED|STARTING/.test(r.status))return'laeuft';if(/FAIL|ERROR|CANCEL/.test(r.status)&&r.fired_at&&Date.now()-Date.parse(r.fired_at)<6*3600e3)return'fehler';return null}
let DBREF=null,LIVEID=null,RSTART=0,FREIG=0;function runStart(){const r=D.gesamtlauf_trigger&&RUN[D.gesamtlauf_trigger];let s=RSTART;if(r&&r.fired_at&&trigState(D.gesamtlauf_trigger)==='laeuft')s=Math.max(s,Date.parse(r.fired_at));return Date.now()-s<30*60e3?s:0}function liveActive(){if(!(LIVE&&LIVE.zustand&&LIVE.aktualisiert&&Date.now()-Date.parse(LIVE.aktualisiert)<45*60e3))return false;const s=runStart();return !(s&&Date.parse(LIVE.aktualisiert)<s-120e3)}
function agentState(a){const g=liveActive()&&LIVE.agenten?LIVE.agenten[a.name]:null;if(g&&g!=='offen')return g;return a.trigger_id?trigState(a.trigger_id):null}
function applyLive(){try{
 const gl=D.gesamtlauf_trigger?trigState(D.gesamtlauf_trigger):null,lv=liveActive()?LIVE.zustand:null,running=gl==='laeuft'||lv==='laeuft'||lv==='wartet'||(RSTART&&Date.now()-RSTART<90e3);
 document.querySelectorAll('.node.agent[data-n^="a:"]').forEach(n=>{const a=D.agenten.find(x=>'a:'+x.name===n.dataset.n);if(!a)return;const st=agentState(a);n.classList.toggle('lv-run',st==='laeuft');n.classList.toggle('lv-wait',st==='wartet');n.classList.toggle('lv-err',st==='fehler');n.classList.toggle('lv-done',st==='fertig'&&running);
  const t=n.querySelector('.ast .lvt');if(t)t.textContent=(st&&!(st==='fertig'&&!running))?LBL[st]:''});
 document.querySelectorAll('.runall').forEach(b=>{if(b.dataset.busy)return;b.classList.toggle('lv-run',running);b.textContent=running?'⏳ Läuft …':'▶ Alles jetzt erledigen'});
 let bar=document.getElementById('livebar');const age=liveActive()?Date.now()-Date.parse(LIVE.aktualisiert):1e12,show=running||(liveActive()&&LIVE.aktualisiert!==DISM&&((lv==='fertig'&&age<90e3)||(lv==='fehler'&&age<15*60e3)));
 if(show){if(!bar){bar=document.createElement('div');bar.id='livebar';bar.setAttribute('role','status');bar.title='Antippen zum Schließen';bar.onclick=()=>{DISM=LIVE&&LIVE.aktualisiert;bar.remove()};document.body.appendChild(bar)}
  const txt=liveActive()?(LIVE.text||''):'',sch=liveActive()&&LIVE.schritt?LIVE.schritt+' · ':'';
  bar.className=lv==='fertig'?'ok':lv==='fehler'?'err':lv==='wartet'?'wait':'run';
  const tanS=lv==='wartet'&&!!LIVE.tan_seite;const fg=lv==='wartet'&&(LIVE.freigabe_bestaetigt||FREIG===LIVEID);const msg=(lv==='fertig'?'✓ HusKI ist fertig · ':lv==='fehler'?'Gesamtlauf mit Fehler · ':tanS?'TAN erforderlich · ':lv==='wartet'?'Bank-Freigabe · ':'HusKI arbeitet · ')+(tanS?(DU?'Deine Bank verlangt diesmal eine TAN – bitte auf der Seite in deinem Browser eingeben.':'Ihre Bank verlangt diesmal eine TAN – bitte auf der Seite in Ihrem Browser eingeben.'):lv==='wartet'?(fg?'Freigabe gemeldet – HusKI meldet sich bei der Bank an …':'Bitte die Anfrage in der Banking-App bestätigen und dann hier klicken.'):sch+(txt||(liveActive()?'Post und Konto werden geholt …':'HusKI startet …')));const key=msg+(lv==='wartet'&&!tanS&&!fg&&DBREF&&LIVEID?'|b':'');if(bar.dataset.k!==key){bar.dataset.k=key;bar.textContent=msg;if(key.endsWith('|b')){const bt=document.createElement('button');bt.className='frg';bt.type='button';bt.textContent='Ich habe in der App freigegeben';bt.onclick=async ev=>{ev.stopPropagation();bt.disabled=true;bt.textContent='Wird gemeldet …';try{await DBREF.doc('laeufe/'+LIVEID).update({freigabe_bestaetigt:true,freigabe_zeit:new Date().toISOString()});FREIG=LIVEID;applyLive()}catch(e){bt.disabled=false;bt.textContent='Nicht gespeichert – bitte noch einmal'}};bar.appendChild(bt)}}}
 else if(bar)bar.remove()}catch(e){}}
async function pollRuns(){if(!MCP||document.hidden)return;try{const r=await MCP.callTool('Claude Code Remote','list_triggers',{limit:100});let p=r&&r.payload;if(!p||!p.data){const c=(r&&r.content||[]).find(x=>x.type==='text');if(c)try{p=JSON.parse(c.text)}catch(e){}}
 (p&&p.data||[]).forEach(t=>{if(t.last_run)RUN[t.id]=t.last_run});applyLive()}catch(e){}}
(async()=>{try{if(!(window.claude&&window.claude.use))return;const db=await window.claude.use('db');if(db){DBREF=db;try{db.collection('aenderungen').onSnapshot(q=>{const R={},L={},PUB=((D.dashboard_status||{}).veroeffentlicht||'');(q.docs||[]).map(sn=>sn.data()).filter(x=>x&&(x.status==='neu'||(x.status==='übernommen'&&(x.uebernommen||'')>PUB))).sort((a,b)=>(a.zeit||'').localeCompare(b.zeit||'')).forEach(x=>{if(x.art==='erledigt')R[x.key]=1;else if(x.art==='erledigt_zurueck')delete R[x.key];else if(x.art==='verschieben')L[x.key]=x.neu;else if(x.art==='verschieben_zurueck')delete L[x.key];else if(x.art==='feedback')R['testphase-feedback']=1});RDONE=R;RLAT=L;try{render()}catch(e){}},()=>{})}catch(e){}db.collection('laeufe').orderBy('aktualisiert','desc').limit(1).onSnapshot(q=>{LIVE=q.docs&&q.docs[0]?q.docs[0].data():null;LIVEID=q.docs&&q.docs[0]?q.docs[0].id:null;applyLive()},()=>{})}}catch(e){}})();
setInterval(()=>{if(MCP)pollRuns()},15000);setInterval(applyLive,2000);setTimeout(()=>{if(MCP)pollRuns()},3000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&MCP)pollRuns()});
const VK2='huski-verschoben';
function lats(){try{return JSON.parse(localStorage.getItem(VK2)||'{}')}catch(e){return {}}}
function setLat(k,d){try{const m=lats();if(d)m[k]={d,stand:D.stand};else delete m[k];localStorage.setItem(VK2,JSON.stringify(m))}catch(e){}}
function latD(x){const v=lats()[x.k];return v&&v.stand===D.stand?v.d:(RLAT[x.k]||null)}
const LATOPEN=new Set();
function fmtD(d){try{return new Date(d+'T12:00').toLocaleDateString('de-DE',{day:'2-digit',month:'2-digit',year:'numeric'})}catch(e){return d}}
function laterUi(x,ref){const v=latD(x);if(v)return `<span class="mut">Verschoben auf ${esc(fmtD(v))}. HusKI übernimmt es beim nächsten Lauf.</span><button class="ob" data-later-undo="${esc(x.k)}">Zurücknehmen</button>`;
  if(LATOPEN.has(x.k)){const t=new Date();t.setDate(t.getDate()+7);const dv=t.toISOString().slice(0,10);return `<span class="laterf"><label>Neues Datum <input type="date" id="lat-${esc(x.k)}" value="${dv}" min="${new Date().toISOString().slice(0,10)}"></label><button class="ob pri" data-later-save="${esc(x.k)}">Speichern</button><button class="ob" data-later-cancel="${esc(x.k)}">Abbrechen</button></span>`}
  return `<button class="ob" data-later="${esc(x.k)}"${ref?` data-href="${cl('HusKI: Offenen Punkt '+ref+' bitte verschieben. Frag mich, auf wann.')}"`:''}>Später</button>`}
async function dbSave(doc){try{if(!DBREF&&window.claude&&window.claude.use){DBREF=await window.claude.use('db')}if(!DBREF)return false;const id=new Date().toISOString().replace(/[:.]/g,'-')+'-'+Math.random().toString(36).slice(2,7);await DBREF.doc('aenderungen/'+id).set(Object.assign({status:'neu',zeit:new Date().toISOString(),dashboard_stand:D.stand},doc));return true}catch(e){return false}}
function opRef(k){const x=(OPALL||[]).find(y=>y.k===k)||{};return {titel:x.t||'',objekt:x.o||''}}
const prio=x=>((L=>{if(L)x.d=L})(latD(x)),0)+(isDone(x.k)?1e6:0)+days(x.d);
function opBtns(x){if(x.fb)return `<button class="ob pri" data-fbform>Feedback geben</button>${laterUi(x)}<a class="ob" target="_blank" rel="noopener" href="${FBURL}">Lieber per Sprache im Chat</a>`;const obn=x.o&&O(x.o)?O(x.o).kurzname:'',ref=`„${x.t}“${obn?' ('+obn+')':''}`;return isDone(x.k)
  ?`<button class="ob" data-undo="${esc(x.k)}">Rückgängig</button><span class="mut">Erledigt. HusKI übernimmt es beim nächsten Lauf in Ihren Ordner.</span>`
  :`<button class="ob pri" data-done="${esc(x.k)}" data-href="${cl('HusKI: Offener Punkt erledigt – '+ref+'. Bitte in der Ablage als erledigt markieren, ins Logbuch eintragen und das Dashboard neu veröffentlichen.')}">✓ Erledigt</button>${laterUi(x,ref)}${(()=>{const q='HusKI: Erklär mir den offenen Punkt '+ref+' und was ich jetzt tun soll.';const ch=x.o&&O(x.o)&&O(x.o).claude_chat;return ch?`<a class="ob" data-talk="${esc(q)}" target="_blank" rel="noopener" href="${esc(ch)}" title="Öffnet den Chat zu ${esc(obn)} – die Frage liegt in der Zwischenablage">Mit HusKI besprechen</a>`:`<a class="ob" target="_blank" rel="noopener" href="${cl(q)}">Mit HusKI besprechen</a>`})()}`}
function fbOpen(){let m=document.getElementById('fbm');if(m)m.remove();m=document.createElement('div');m.id='fbm';m.setAttribute('role','dialog');m.setAttribute('aria-modal','true');m.setAttribute('aria-label','Feedback an True Nordic');
  m.innerHTML=`<div class="fbbg" data-fbclose></div><div class="fbbox"><h3>Feedback an True Nordic</h3><p class="mut">Fünf kurze Fragen. Bitte keine Namen, Adressen, Beträge oder Kontonummern.</p>
  <label>Was läuft gut?<textarea id="fb1" rows="2"></textarea></label><label>Wo hat es gehakt?<textarea id="fb2" rows="2"></textarea></label><label>Was fehlt Ihnen?<textarea id="fb3" rows="2"></textarea></label>
  <label>Wie wahrscheinlich empfehlen Sie HusKI weiter? (0 = gar nicht, 10 = sicher)<select id="fb4"><option value="">bitte wählen</option>${[0,1,2,3,4,5,6,7,8,9,10].map(n=>`<option>${n}</option>`).join('')}</select></label>
  <label>Was wäre Ihnen HusKI im Monat wert?<input id="fb5" type="text" placeholder="z. B. 15 €"></label>
  <div class="fbact"><button class="ob" data-fbclose>Abbrechen</button><button class="ob pri" id="fbsend">Absenden</button></div></div>`;
  document.body.appendChild(m);setTimeout(()=>document.getElementById('fb1')?.focus(),30);
  m.addEventListener('click',ev=>{if(ev.target.closest('[data-fbclose]'))m.remove()});m.addEventListener('keydown',ev=>{if(ev.key==='Escape')m.remove()});
  document.getElementById('fbsend').onclick=async()=>{const v=id=>(document.getElementById(id)?.value||'').trim();const a={gut:v('fb1'),gehakt:v('fb2'),fehlt:v('fb3'),empfehlung:v('fb4'),wert:v('fb5')};if(!Object.values(a).some(Boolean)){hint('Bitte mindestens eine Frage beantworten.');return}
    const b=document.getElementById('fbsend');b.disabled=true;b.textContent='Wird gespeichert …';const ok=await dbSave({art:'feedback',antworten:a});
    if(ok){m.remove();setMark('testphase-feedback',true);render();hint('Danke! HusKI legt beim nächsten Lauf eine Mail an True Nordic als Entwurf an.')}else{b.disabled=false;b.textContent='Absenden';hint('Speichern ging hier nicht. Bitte „Lieber per Sprache im Chat“ nutzen.')}}}
function copyTxt(t){try{if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).catch(()=>fbCopy(t));return}}catch(e){}fbCopy(t)}
function fbCopy(t){try{const a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();document.execCommand('copy');a.remove()}catch(e){}}
function hint(t){let h=document.getElementById('hkhint');if(!h){h=document.createElement('div');h.id='hkhint';h.setAttribute('role','status');h.style.cssText='position:fixed;left:50%;bottom:28px;transform:translateX(-50%);background:#0C1029;color:#fff;padding:12px 18px;border-radius:12px;font:500 15px/1.35 inherit;box-shadow:0 10px 30px rgba(12,16,41,.25);z-index:9999;max-width:90vw;text-align:center';document.body.appendChild(h)}h.textContent=t;h.style.display='block';clearTimeout(h._t);h._t=setTimeout(()=>{h.style.display='none'},6000)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-talk]');if(!b)return;copyTxt(b.dataset.talk);const mac=/Mac|iPhone|iPad/.test(navigator.platform||navigator.userAgent);hint('Frage kopiert. Im Chat mit '+(mac?'⌘V':'Strg+V')+' einfügen und senden.')},true);
function opRow(x){const L0=latD(x);if(L0)x.d=L0;
  const done=isDone(x.k),obn=x.o&&O(x.o)?O(x.o).kurzname:'';
  const ref=`„${x.t}“${obn?' ('+obn+')':''}`;
  const due=done?'erledigt':days(x.d)<0?'überfällig':days(x.d)===0?'heute':'in '+days(x.d)+(days(x.d)===1?' Tag':' Tagen');
  return `<div class="tkw${OPEN.has(x.k)?' open':''}"><div class="tk${done?' done':''}">${done?`<button class="cb on" data-undo="${esc(x.k)}" title="Rückgängig">✓</button>`:x.fb?`<button class="cb" data-fbform title="Feedback geben"></button>`:`<button class="cb" data-done="${esc(x.k)}" title="Als erledigt markieren" data-href="${cl('HusKI: Offener Punkt erledigt – '+ref+'. Bitte in der Ablage als erledigt markieren, ins Logbuch eintragen und das Dashboard neu veröffentlichen.')}"></button>`}<button class="tt" data-op="${esc(x.k)}"><span>${esc(x.t)}<i class="car">${OPEN.has(x.k)?'▴':'▾'}</i></span><small>${obn?esc(obn)+' · ':''}${x.z!=='ich'?esc(ZL[x.z]||x.z)+' · ':''}${esc(x.l)}</small><em class="dl">${OPEN.has(x.k)?'Details schließen ▴':'Details anzeigen ▾'}</em></button><span class="due ${done?'good':days(x.d)<0?'crit':days(x.d)<=14?'warn':''}">${due}</span></div>${OPEN.has(x.k)?opInline(x):''}</div>`;
}
let OPALL=[],allView=false;
function opInline(x){const q=x.q?`${esc(x.q.art)}: ${esc(x.q.titel)}${x.q.datum?' · '+dt(x.q.datum):''}`:'';
  return `<div class="opd inl">
    <div><b>Worum es geht</b><p>${x.be?esc(x.be):'<span class="mut">HusKI ergänzt die Erklärung beim nächsten Lauf.</span>'}</p></div>
    ${x.wa?`<div><b>Warum es wichtig ist</b><p>${esc(x.wa)}</p></div>`:''}
    ${q?`<div><b>Woher es kommt</b><p>${q}</p></div>`:''}
    ${x.ns?`<div><b>Nächster Schritt</b><p>${esc(x.ns)}</p></div>`:''}
    <div><b>Zuständig · Fällig</b><p>${esc(ZL[x.z]||x.z)}${x.ag?' · Helfer: '+esc(x.ag):''} · ${dt(x.d)} (${days(x.d)<0?'überfällig':'in '+days(x.d)+' Tagen'})</p></div>
    <div class="opb">${opBtns(x)}</div></div>`}
function allHtml(){const act=OPALL.filter(x=>!isDone(x.k)).sort((a,b)=>prio(a)-prio(b)),dn=OPALL.filter(x=>isDone(x.k));
  const g=[['ich','Bei Ihnen'],['andere','Wartet auf andere']].map(([z,l])=>{const xs=act.filter(x=>(x.z==='ich')===(z==='ich'));return xs.length?`<section class="sec"><div class="sechead"><h2>${l} · ${xs.length}</h2></div><div class="card tasks">${xs.map(opRow).join('')}</div></section>`:''}).join('');
  return `<header class="dvh"><div class="aur"></div><svg class="mtn" viewBox="0 0 1200 70" preserveAspectRatio="none"><path d="M0 70 L0 48 L160 14 L300 50 L430 6 L560 44 L700 18 L840 52 L980 10 L1100 40 L1200 26 L1200 70Z" fill="#dfe8ee"/><path d="M0 70 L0 60 L220 36 L380 62 L560 30 L760 60 L940 34 L1200 58 L1200 70Z" fill="#f3f7f9"/></svg><div><div class="top"><svg viewBox="0 0 120 64"><path d="M60 2 L92 62 H28 Z" fill="#04d9a6"/><path d="M33 12 L5 60 H61 Z M87 12 L59 60 H115 Z" fill="none" stroke="#0c1029" stroke-width="7"/></svg><span class="tn">TRUE NORDIC</span><span class="sep"></span><span class="brand">Hus<b>KI</b></span><span class="eyebrow" style="margin-left:6px">Stand ${dt(D.stand)}</span></div><h1>Alle offenen Punkte</h1></div></header><div class="stack dv allv2"><div class="dvbar"><button class="dvback" data-back="1">‹ Zurück zur Übersicht</button></div>${g||'<div class="empty">Nichts offen. Schön.</div>'}${dn.length?`<section class="sec"><div class="sechead"><h2>Gerade abgehakt · ${dn.length}</h2></div><div class="card tasks">${dn.map(opRow).join('')}</div></section>`:''}</div>`}
function opList(OP){
  OPALL=OP;const act=OP.filter(x=>!isDone(x.k)).sort((a,b)=>prio(a)-prio(b)),dn=OP.filter(x=>isDone(x.k));
  const top=act.slice(0,matchMedia('(min-width:901px)').matches?8:5),rest=act.length-top.length;
  return `<div class="card tasks">${top.length?top.map(opRow).join(''):'<div class="empty">Nichts offen. Schön.</div>'}${dn.map(opRow).join('')}${act.length?`<button class="more" data-all="1">${rest>0?`Alle ${act.length} offenen Punkte anzeigen`:'Alle offenen Punkte im Überblick'}</button>`:''}</div>`;
}
function opModal(html){let m=document.getElementById('opm');if(!m){m=document.createElement('div');m.id='opm';document.body.appendChild(m)}m.innerHTML=`<div class="opbg" data-close="1"></div><div class="opwin" role="dialog" aria-modal="true"><button class="opx" data-close="1" aria-label="Schließen">×</button>${html}</div>`;m.className='on';document.body.style.overflow='hidden'}
function opClose(){const m=document.getElementById('opm');if(m){m.className='';m.innerHTML=''}document.body.style.overflow=''}
function opDetail(k){const x=OPALL.find(y=>y.k===k);if(!x)return;const obn=x.o&&O(x.o)?O(x.o).kurzname:'';const q=x.q?`${esc(x.q.art)}: ${esc(x.q.titel)}${x.q.datum?' · '+dt(x.q.datum):''}`:'';
  opModal(`<div class="eyebrow">${esc(x.l)}${obn?' · '+esc(obn):''}</div><h3>${esc(x.t)}</h3><div class="opd">
    <div><b>Worum es geht</b><p>${x.be?esc(x.be):'<span class="mut">HusKI ergänzt die Erklärung beim nächsten Lauf.</span>'}</p></div>
    ${x.wa?`<div><b>Warum es wichtig ist</b><p>${esc(x.wa)}</p></div>`:''}
    ${q?`<div><b>Woher es kommt</b><p>${q}</p></div>`:''}
    ${x.ns?`<div><b>Nächster Schritt</b><p>${esc(x.ns)}</p></div>`:''}
    <div><b>Zuständig · Fällig</b><p>${esc(ZL[x.z]||x.z)}${x.ag?' · Helfer: '+esc(x.ag):''} · ${dt(x.d)} (${days(x.d)<0?'überfällig':'in '+days(x.d)+' Tagen'})</p></div>
    <div class="opb">${opBtns(x)}</div></div>`)}
function opAll(){const act=OPALL.filter(x=>!isDone(x.k)).sort((a,b)=>prio(a)-prio(b));
  const g=[['ich','Bei Ihnen'],['andere','Wartet auf andere']].map(([z,l])=>{const xs=act.filter(x=>(x.z==='ich')===(z==='ich'));return xs.length?`<div class="eyebrow" style="margin:14px 0 6px">${l} · ${xs.length}</div><div class="tasks">${xs.map(opRow).join('')}</div>`:''}).join('');
  opModal(`<h3>Alle offenen Punkte</h3>${g||'<div class="empty">Nichts offen.</div>'}`)}
document.addEventListener('keydown',e=>{if(e.key==='Escape')opClose()});
document.addEventListener('click',e=>{const b=e.target.closest('[data-mon]');if(b){selMon=b.dataset.mon;render()}const g=e.target.closest('[data-bel]');if(g){belJahr=g.dataset.bel==='j';render()}const nx=e.target.closest('[data-nkx]');if(nx){const v=nx.dataset.nkx;NKX.has(v)?NKX.delete(v):NKX.add(v);render();return}const bo=e.target.closest('[data-belopen]');if(bo){belKat=bo.dataset.belopen||null;openDV('e:belege');return}const bk=e.target.closest('[data-bk]');if(bk){belKat=bk.classList.contains('on')?null:(bk.dataset.bk||null);render()}});
document.addEventListener('click',e=>{
  if(e.target.closest('[data-close]')){opClose();return}
  const lt=e.target.closest('[data-later]');if(lt){LATOPEN.add(lt.dataset.later);render();return}
  const lc=e.target.closest('[data-later-cancel]');if(lc){LATOPEN.delete(lc.dataset.laterCancel);render();return}
  const lu=e.target.closest('[data-later-undo]');if(lu){const k=lu.dataset.laterUndo;setLat(k,null);dbSave(Object.assign({art:'verschieben_zurueck',key:k},opRef(k)));render();return}
  const ls=e.target.closest('[data-later-save]');if(ls){const k=ls.dataset.laterSave,inp=document.getElementById('lat-'+k),v=inp&&inp.value;if(!v)return;dbSave(Object.assign({art:'verschieben',key:k,neu:v},opRef(k))).then(ok=>{if(!ok){const h=(document.querySelector('[data-later="'+CSS.escape(k)+'"]')||{}).dataset;hint('Speichern ging hier nicht. Bitte im Chat verschieben.');return}});setLat(k,v);LATOPEN.delete(k);render();hint('Verschoben auf '+fmtD(v)+'. HusKI übernimmt es beim nächsten Lauf.');return}
  if(e.target.closest('[data-fbform]')){fbOpen();return}
  const d=e.target.closest('[data-done]');if(d){const k=d.dataset.done,hr=d.dataset.href;if(DBREF){dbSave(Object.assign({art:'erledigt',key:k},opRef(k))).then(ok=>{if(!ok)hint('Speichern ging gerade nicht. Bitte noch einmal abhaken.')})}else if(hr){window.open(hr,'_blank','noopener')}setMark(k,true);const inM=!!e.target.closest('#opm');setTimeout(()=>{render();if(inM){document.getElementById('opm')?.querySelector('h3')?.textContent==='Alle offenen Punkte'?opAll():opClose()}},50);return}
  const u=e.target.closest('[data-undo]');if(u){dbSave(Object.assign({art:'erledigt_zurueck',key:u.dataset.undo},opRef(u.dataset.undo)));setMark(u.dataset.undo,false);render();if(e.target.closest('#opm'))opClose();return}
  if(e.target.closest('[data-all]')){allView=true;render();window.scrollTo(0,0);return}
  if(e.target.closest('[data-back]')){allView=false;render();document.getElementById('auf')?.scrollIntoView();return}
  const r=e.target.closest('[data-op]');if(r&&!e.target.closest('.opd')){const k=r.dataset.op;OPEN.has(k)?OPEN.delete(k):OPEN.add(k);render()}
});
function openDV(k){if(!dv)DVY=scrollY;const was=dv;dv=k;if(k.startsWith('e:')){shown=k;focus=k}else if(k==='team'){focus=null;if(!/^[qa]:/.test(shown))shown='e:entwuerfe'}try{was?history.replaceState({dv:k},''):history.pushState({dv:k},'')}catch(e){}render();scrollTo(0,0)}
function closeDV(){dv=null;render();requestAnimationFrame(()=>scrollTo(0,DVY))}
function backDV(){let ok=false;try{if(history.state&&history.state.dv){history.back();ok=true}}catch(e){}if(!ok)closeDV()}
addEventListener('popstate',e=>{const k=e.state&&e.state.dv;if(k){dv=k;if(k.startsWith('e:'))shown=k;render();scrollTo(0,0)}else if(dv){closeDV()}});
const VK='huski-ansicht';let VREST=false;function saveView(){if(!VREST)return;try{sessionStorage.setItem(VK,JSON.stringify({dv,allView,obj,mie,shown,y:scrollY,t:Date.now()}))}catch(e){}}addEventListener('scroll',()=>{clearTimeout(window.__svT);window.__svT=setTimeout(saveView,300)},{passive:true});function restoreView(){let v=null;try{v=JSON.parse(sessionStorage.getItem(VK)||'null')}catch(e){}if(!v||Date.now()-(v.t||0)>6*3600e3)return 0;if(v.obj&&(v.obj==='alle'||D.objekte.some(o=>o.id===v.obj)))obj=v.obj;if(v.mie&&(v.mie==='alle'||D.objekte.some(o=>(o.mieter||[]).some(m=>m.id===v.mie))))mie=v.mie;if(v.shown)shown=v.shown;if(v.dv){dv=v.dv;try{history.replaceState({dv:v.dv},'')}catch(e){}}allView=!!v.allView;return v.y||0}function render(){renderMain();if(allView){app.innerHTML=allHtml()}saveView()}
function renderMain(){
  if(!D.__live)D.__live=D.ergebnisse;const AR=D.archiv||{};JLIVE=String(D.stand||'').slice(0,4);JAHRE=[JLIVE,...Object.keys(AR).filter(y=>y!==JLIVE&&AR[y]&&AR[y].ergebnisse).sort().reverse()];if(JAHR&&!AR[JAHR])JAHR=null;D.ergebnisse=(dv&&JAHR)?AR[JAHR].ergebnisse:D.__live;
  const os=objs();
  const pays=os.flatMap(o=>o.zahlungen.je_mieter.map(p=>({...p,objekt:o.id}))).filter(fit);
  const soll=pays.reduce((a,p)=>a+p.soll,0),ist=pays.reduce((a,p)=>a+p.ist,0),rueck=soll-ist;
  const jsoll=pays.reduce((a,p)=>a+(p.jahr_soll??p.soll),0),jist=pays.reduce((a,p)=>a+(p.jahr_ist??p.ist),0);
  const lzs=pays.filter(p=>p.letzte_zahlung);
  const monK=(os[0]||{}).zahlungen?.monat||'';const lzLine=lzs.length===1?`Letzte Zahlung: ${eur(lzs[0].letzte_zahlung.betrag)} am ${dt(lzs[0].letzte_zahlung.datum)} für ${MN(lzs[0].letzte_zahlung.fuer)}`:lzs.length?(()=>{const cur=pays.filter(p=>p.status==='bezahlt').length;return cur===lzs.length?`Alle ${pays.length} Mieten für ${MN(monK)} eingegangen`:`${MN(monK)}: ${cur} von ${pays.length} Mieten vollständig eingegangen`})():'';
  const auf=os.flatMap(o=>o.aufgaben.map(a=>({...a,objekt:o.id}))).filter(a=>a.status!=='erledigt'&&fit(a));
  const fr=os.flatMap(o=>o.fristen.map(f=>({...f,objekt:o.id}))).filter(fit).filter(f=>days(f.datum)<=60).sort((a,b)=>a.datum.localeCompare(b.datum));
  const TM=os.flatMap(o=>o.fristen.map(f=>({...f,objekt:o.id}))).filter(fit).filter(f=>days(f.datum)>=0).sort((a,b)=>a.datum.localeCompare(b.datum)).slice(0,6);
  const foSum=(D.ergebnisse.monat?.eintraege||[]).filter(fit).flatMap(e=>e.forderungen||[]).filter(z=>z.status!=='bezahlt').reduce((a,z)=>a+z.betrag,0);
  const ueber=0,hoch=auf.filter(a=>a.prioritaet==='hoch').length;
  const bel=(D.ergebnisse.belege.eintraege||[]).filter(fit);
  const aktiv=D.agenten.filter(a=>a.status==='aktiv').length;
  const mon=(os[0]||{}).zahlungen?.monat||'';
  const wegs=os.filter(o=>o.weg).flatMap(o=>o.weg.beschluesse.filter(b=>b.status!=='erledigt').map(b=>({...b,objekt:o.id,vw:o.weg.verwaltung})));
  const OP=[...auf.map(a=>({k:a.id||('a|'+a.objekt+'|'+a.titel),o:a.objekt,t:a.titel,d:a.faellig,w:where(a),z:a.zustaendig||'ich',c:days(a.faellig)<0?'crit':a.prioritaet==='hoch'?'warn':'',l:a.status==='wartet'?'wartet':a.prioritaet==='hoch'?'dringend':'offen',ag:a.agent,be:a.beschreibung,wa:a.warum,q:a.quelle,ns:a.naechster_schritt})),
    ...fr.map(f=>({k:f.id||('f|'+f.objekt+'|'+f.titel+'|'+f.datum),o:f.objekt,t:f.titel,d:f.datum,w:where(f),z:'ich',c:'',l:'Frist',ag:'Fristenwächter',be:f.beschreibung,wa:f.warum,q:f.quelle,ns:f.naechster_schritt})),
    ...(mie==='alle'?wegs:[]).map(b=>({k:b.id||('w|'+b.objekt+'|'+b.top+'|'+b.titel),o:b.objekt,be:b.beschreibung,wa:b.warum,q:b.quelle||{art:'Protokoll',titel:'Eigentümerversammlung, '+b.top,datum:''},ns:b.naechster_schritt,t:b.top+': '+b.titel,d:b.frist,w:where(b),z:b.zustaendig==='ich'?'ich':'verwaltung',c:days(b.frist)<0?'crit':'',l:'WEG-Beschluss',ag:b.zustaendig==='ich'?'':'Fristenwächter',rem:b.zustaendig!=='ich'&&days(b.frist)<0}))].sort((a,b)=>a.d.localeCompare(b.d));
  const TP=D.testphase;if(TP&&!TP.erledigt&&mie==='alle')OP.push({k:'testphase-feedback',t:'Feedback an True Nordic geben – drei Minuten',d:TP.feedback_faellig,w:'',z:'ich',c:'warn',l:'Testphase',ag:'',fb:true,be:'Sie testen HusKI als einer der ersten Pilotnutzer. Nach rund zwei Wochen Nutzung fragt HusKI Sie fünf kurze Dinge: was gut läuft, wo es gehakt hat, was Ihnen fehlt, ob Sie HusKI weiterempfehlen würden und was es Ihnen im Monat wert wäre.',wa:'Ihr Feedback entscheidet, was True Nordic als Nächstes verbessert. Jede Rückmeldung fließt direkt in die nächste Version ein.',q:{art:'Testphase',titel:'Pilotphase HusKI · Feedback nach rund zwei Wochen Nutzung',datum:''},ns:'Auf „Feedback geben“ tippen und fünf kurze Fragen direkt hier beantworten. Beim nächsten Lauf speichert HusKI Ihr Feedback in Ihrem HusKI-Ordner unter feedback und legt eine Mail an True Nordic als Entwurf an. Sie entscheiden, ob Sie sie abschicken. Lieber sprechen? Dann „Lieber per Sprache im Chat“ wählen.'});OP.sort((a,b)=>a.d.localeCompare(b.d));
  const B=os.reduce((s,o)=>{const x=(D.bilanz.je_objekt||{})[o.id]||{};['dokumente','buchungen','entwuerfe','minuten_gespart'].forEach(k=>s[k]+=x[k]||0);return s},{dokumente:0,buchungen:0,entwuerfe:0,minuten_gespart:0});
  const mm=mie!=='alle'?M(mie):null;
  const title=mm?`<em>${esc(mm.name)}</em>`:obj!=='alle'?`<em>${esc(O(obj).kurzname)}</em>`:`${hour()}, <em>${esc(D.vermieter)}</em>.`;
  const brief=mm?`${esc(O(obj).kurzname)} · ${esc(mm.einheit)} · Mietvertrag seit ${dt(mm.beginn)}, ${mm.ende==='unbefristet'?'unbefristet':'bis '+dt(mm.ende)}`
    :obj!=='alle'?`${esc(O(obj).ort)} · ${esc(O(obj).nutzung)} · ${O(obj).mieter.length} ${O(obj).mieter.length===1?'Mietvertrag':'Mietverträge'} · ${OP.length} offene Punkte`
    :`${D.objekte.length} ${D.objekte.length===1?'Objekt':'Objekte'}, ${(n=>n+' '+(n===1?'Mietvertrag':'Mietverträge'))(D.objekte.reduce((a,o)=>a+o.mieter.length,0))}. Ihr Team aus ${aktiv} Helfern arbeitet für Sie${rueck>0?', ein Mietrückstand von '+eur(rueck):''}.`;

  const FOALL=ALLFO().filter(fit).filter(z=>z.status!=='bezahlt');const FOD=(D.ergebnisse.monat?.rechnungen||[]).filter(r=>FOALL.some(z=>VG(z)===r.vorgang)&&r.faellig).map(r=>r.faellig).sort()[0];const FOR=(D.ergebnisse.monat?.rechnungen||[]).filter(r=>r.faellig===FOD).map(r=>r.vorgang);const FODS=FOALL.filter(z=>FOR.includes(VG(z))).reduce((s,z)=>s+z.betrag,0);const FOT=FOALL.reduce((s,z)=>s+z.betrag,0);const FODTXT=FOD?`<span class="fd">${Math.abs(FODS-FOT)<.005?'':'davon '+eur2(FODS)+' '}${days(FOD)<0?'überfällig seit':'fällig bis'} ${dtl(FOD)}</span>`:'';
  const DVL={monat:'Einnahmen & Ausgaben',entwuerfe:'Korrespondenz',instand:'Instandhaltung',nk:'Betriebskosten',belege:'Belege',anlagev:'Anlage V'};
  app.innerHTML=`
  <header class="enter">
    <div class="aur"></div><svg class="mtn" viewBox="0 0 1200 70" preserveAspectRatio="none"><path d="M0 70 L0 48 L160 14 L300 50 L430 6 L560 44 L700 18 L840 52 L980 10 L1100 40 L1200 26 L1200 70Z" fill="#dfe8ee"/><path d="M0 70 L0 60 L220 36 L380 62 L560 30 L760 60 L940 34 L1200 58 L1200 70Z" fill="#f3f7f9"/></svg><div><div class="top"><svg viewBox="0 0 120 64"><path d="M60 2 L92 62 H28 Z" fill="#04d9a6"/><path d="M33 12 L5 60 H61 Z M87 12 L59 60 H115 Z" fill="none" stroke="#0c1029" stroke-width="7"/></svg><span class="tn">TRUE NORDIC</span><span class="sep"></span><span class="brand">Hus<b>KI</b></span><span class="eyebrow" style="margin-left:6px">Stand ${dt(D.stand)}</span></div><h1>${title}</h1><p class="brief lage" data-dv="e:monat" role="button" tabindex="0" title="Einnahmen & Ausgaben öffnen">${jsoll-jist>0?'<em class="off">'+eur(jsoll-jist)+' Miete offen</em>':'Mieten ausgeglichen'}${FOALL.length?`<span class="fo">${eur2(FOALL.reduce((a,z)=>a+z.betrag,0))} ${FOALL.every(z=>z.status==='gestellt')?'in Rechnung gestellt':'offene Forderungen'}</span>${FODTXT}`:''}</p></div>
    <div class="hright">
      <div class="pickers">
        <label class="picker"><select id="selO" aria-label="Objekt wählen"><option value="alle">Alle Objekte (${D.objekte.length})</option>${D.objekte.map(o=>`<option value="${o.id}" ${o.id===obj?'selected':''}>${esc(o.kurzname)} · ${esc(o.nutzung)}</option>`).join('')}</select></label>
        ${obj!=='alle'?`<label class="picker"><select id="selM" aria-label="Mietvertrag wählen"><option value="alle">Alle Mietverträge (${O(obj).mieter.length})</option>${O(obj).mieter.map(m=>`<option value="${m.id}" ${m.id===mie?'selected':''}>${esc(m.name)}</option>`).join('')}</select></label>`:''}
      </div>
    </div>
  </header>
  ${dv?`<header class="dvh"><div class="aur"></div><svg class="mtn" viewBox="0 0 1200 70" preserveAspectRatio="none"><path d="M0 70 L0 48 L160 14 L300 50 L430 6 L560 44 L700 18 L840 52 L980 10 L1100 40 L1200 26 L1200 70Z" fill="#dfe8ee"/><path d="M0 70 L0 60 L220 36 L380 62 L560 30 L760 60 L940 34 L1200 58 L1200 70Z" fill="#f3f7f9"/></svg><div><div class="top"><svg viewBox="0 0 120 64"><path d="M60 2 L92 62 H28 Z" fill="#04d9a6"/><path d="M33 12 L5 60 H61 Z M87 12 L59 60 H115 Z" fill="none" stroke="#0c1029" stroke-width="7"/></svg><span class="tn">TRUE NORDIC</span><span class="sep"></span><span class="brand">Hus<b>KI</b></span><span class="eyebrow" style="margin-left:6px">Stand ${dt(D.stand)}</span></div><h1>${dv==='team'?'Ihre Helfer':esc(EN(dv.slice(2),D.ergebnisse[dv.slice(2)])||DVL[dv.slice(2)]||'')}</h1></div><div class="hright">
      <div class="pickers">${JAHRE.length>1?`<label class="picker"><select id="selJ" aria-label="Jahr wählen">${JAHRE.map(y=>`<option value="${y}" ${y===(JAHR||JLIVE)?'selected':''}>${y===JLIVE?'Jahr '+y+' (laufend)':'Jahr '+y}</option>`).join('')}</select></label>`:''}
        <label class="picker"><select id="selO2" aria-label="Objekt wählen"><option value="alle">Alle Objekte (${D.objekte.length})</option>${D.objekte.map(o=>`<option value="${o.id}" ${o.id===obj?'selected':''}>${esc(o.kurzname)} · ${esc(o.nutzung)}</option>`).join('')}</select></label>
        ${obj!=='alle'?`<label class="picker"><select id="selM2" aria-label="Mietvertrag wählen"><option value="alle">Alle Mietverträge (${O(obj).mieter.length})</option>${O(obj).mieter.map(m=>`<option value="${m.id}" ${m.id===mie?'selected':''}>${esc(m.name)}</option>`).join('')}</select></label>`:''}
      </div>
    </div></header>
    <div class="stack dv">
    <div class="dvbar"><button class="dvback" data-dvback="1">‹ Zurück zur Übersicht</button><nav class="dvtabs">${Object.entries(DVL).filter(([k])=>D.ergebnisse[k]).map(([k,l])=>`<button class="dvt ${dv==='e:'+k?'on':''}" data-dv="e:${k}">${l}</button>`).join('')}<button class="dvt ${dv==='team'?'on':''}" data-dv="team">Helfer</button></nav></div>
    ${dv==='team'?`<section class="sec"><div class="card tteam tv1">${(()=>{const W=D.agenten.filter(a=>ADOT(a)==='warn'),G=D.agenten.filter(a=>ADOT(a)==='good').length;return `<div class="tth"><span class="dot ${W.length?'warn':'good'}"></span><span><b>${G} von ${D.agenten.length} Helfern ok</b>${W.length?`<small>Hinweis: ${W.map(a=>esc(a.name)).join(', ')}</small>`:'<small class="okk">Alles läuft</small>'}</span></div>`})()}<a class="ob pri runall trun"${D.gesamtlauf_trigger?` data-fire="${esc(D.gesamtlauf_trigger)}"${obj!=='alle'?` data-fire-text="Nur Objekt ${esc(O(obj).kurzname)} bearbeiten."`:''}`:''} role="button" tabindex="0" ${D.gesamtlauf_trigger?'data-href':'target="_blank" rel="noopener" href'}="${cl('/jetzt – HusKI, jetzt alles erledigen'+(obj!=='alle'?' (nur '+O(obj).kurzname+')':'')+'.')}" title="Alle Helfer jetzt einmal ausführen: erst Post und Konto, dann der Rest">▶ Alles jetzt erledigen</a></div>
      <div class="dvflow"><div class="card flow" id="flow"><svg class="net" id="net"></svg>
          <div class="cols" id="cols">
            <div class="colm"><div class="cap">Quellen</div>${D.quellen.map(q=>{const ok=q.status==='aktiv';return `<button class="node ${ok?'':'off'}" data-n="q:${esc(q.name)}">${icon(q.art)}<span class="nl">${esc(q.name)}${ok&&!q.veraltet?'':`<small class="qw">${QST(q)}</small>`}</span></button>`}).join('')}</div>
            <div class="colm ag"><div class="cap">Helfer</div>${D.agenten.map(a=>`<button class="node agent ${a.status!=='aktiv'?'idle':''}" data-n="a:${esc(a.name)}">${aic(a.icon)}<span class="anm"><b>${esc(a.name)}</b><small>${esc(String(AS(a).ergebnis||'').replace(/^\s*manuell gestartet:\s*/i,''))}</small></span><span class="awh">${esc(WANN(a))}</span>${ADOT(a)==='warn'||ADOT(a)==='crit'?`<span class="dot ${ADOT(a)}"></span>`:''}${a.braucht_computer&&!D.agenten.every(x=>x.braucht_computer)?'<span class="pcb" title="läuft nur, wenn Ihr Computer an ist"><svg class="pc" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/></svg></span>':''}</button>`).join('')}</div>
            <div class="colm"><div class="cap">Ergebnisse</div>${EENT().map(([k,e])=>`<button class="node out" data-n="e:${k}">${icon('doc')}<span class="nl">${esc(EN(k,e))}<small>${k==='belege'?MN(belCm())+' · '+belCnt().j+' im Jahr':esc(e.unter)}</small></span><span class="cnt">${k==='monat'?(jsoll-jist>0?eur(jsoll-jist):foSum>0?eur2(foSum):'✓'):cnt(k)}</span></button>`).join('')}</div>
          </div>
          <p class="flowhint">Antippen zeigt die Wege. ${D.agenten.every(a=>a.braucht_computer)?'Alle Helfer laufen auf dem Computer, solange er an ist und die Claude-App läuft.':D.agenten.some(a=>a.braucht_computer)?'<span class="pcb"><svg class="pc" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/></svg></span> Diese Helfer laufen nur, wenn Ihr Computer an ist und die Claude-App geöffnet ist.':''}</p>
        </div></div>
      ${/^[qa]:/.test(shown)?`<div class="card det" id="det">${detail()}</div>`:''}
      <div class="sechead"><h2>Alle Helfer</h2><small>antippen für Details</small></div><div class="card mteam tv">${(()=>{const W=D.agenten.filter(a=>ADOT(a)==='warn').length,G=D.agenten.filter(a=>ADOT(a)==='good').length,R=[...D.agenten].sort((a,b)=>(ADOT(b)==='warn')-(ADOT(a)==='warn'));return `<details class="mtall"><summary class="mtsum"><span class="dot ${W?'warn':'good'}"></span><span class="mts"><b>${G} von ${D.agenten.length} Helfern ok<i class="car"></i></b>${W?`<small>Hinweis: ${D.agenten.filter(a=>ADOT(a)==='warn').map(a=>esc(a.name)).join(', ')}</small>`:''}</span><span class="chev">▾</span></summary>${R.map(a=>`<details class="mta"><summary>${aic(a.icon,28)}<span class="mtn"><b>${esc(a.name)}<i class="car"></i></b><small>${esc(a.status==='aktiv'?WANN(a)+' · '+KE(a):KE(a))}</small></span><span class="dot ${ADOT(a)}"></span></summary><div class="mtd"><p>${esc(String(AS(a).ergebnis||'').replace(/^\s*manuell gestartet:\s*/i,''))}</p><p class="q">${esc(a.zeitplan||a.rhythmus||'')}${a.braucht_computer?' · braucht Ihren Computer':''}</p>${a.trigger_id?`<a class="ob" data-fire="${esc(a.trigger_id)}" role="button" tabindex="0" data-href="${cl('HusKI, '+a.name+' jetzt ausführen.')}">▶ Jetzt starten</a>`:''}</div></details>`).join('')}</details><div class="mtq">${D.quellen.map(q=>`<span><i class="dot ${q.status!=='aktiv'?'off':q.veraltet?'warn':'good'}"></i>${esc(q.name)}${q.status==='aktiv'&&q.veraltet&&q.veraltet_kurz?' · '+esc(q.veraltet_kurz):''}</span>`).join('')}</div>`})()}</div></section>`
    :`${JAHR?`<div class="jnote">Abgeschlossenes Jahr ${JAHR} – Stand ${dt(D.archiv[JAHR].abgeschlossen||D.archiv[JAHR].stand||'')} – für das laufende Jahr oben „Jahr ${JLIVE}“ wählen.</div>`:''}<div class="card det" id="det">${detail()}</div>`}
  </div>`:`<div class="stack dash">
      <section class="sec rowA dsk"><div class="sline"><p class="sum">Im ${esc(D.bilanz.zeitraum)} hat das Team <b>${B.dokumente}</b> Dokumente zugeordnet, <b>${B.buchungen}</b> Buchungen erfasst und <b>${B.entwuerfe}</b> Entwürfe geschrieben, etwa <b>${(B.minuten_gespart/60).toLocaleString('de-DE',{maximumFractionDigits:1})} Stunden</b> Arbeit gespart.</p><div class="steam">${(()=>{const W=D.agenten.filter(a=>ADOT(a)==='warn'),G=D.agenten.filter(a=>ADOT(a)==='good').length;return `<div class="tth"><span class="dot ${W.length?'warn':'good'}"></span><span><b>${G} von ${D.agenten.length} Helfern ok</b><button class="tlink tl2" data-dv="team">Helfer ansehen</button></span></div>`})()}<a class="ob pri runall trun"${D.gesamtlauf_trigger?` data-fire="${esc(D.gesamtlauf_trigger)}"${obj!=='alle'?` data-fire-text="Nur Objekt ${esc(O(obj).kurzname)} bearbeiten."`:''}`:''} role="button" tabindex="0" ${D.gesamtlauf_trigger?'data-href':'target="_blank" rel="noopener" href'}="${cl('/jetzt – HusKI, jetzt alles erledigen'+(obj!=='alle'?' (nur '+O(obj).kurzname+')':'')+'.')}" title="Alle Helfer jetzt einmal ausführen: erst Post und Konto, dann der Rest">▶ Alles jetzt erledigen</a></div></div></section>
      <div class="row1 mob"><section class="sec enter"><div class="sechead"><h2>${esc(D.bilanz.zeitraum)} · für Sie erledigt</h2><small>${obj==='alle'?'alle Objekte':esc(O(obj).kurzname)}</small></div><div class="bil">
    <div class="s"><b>${B.dokumente}</b><span><i class="lg">Dokumente zugeordnet</i><i class="sh">Dokumente</i></span></div><div class="s"><b>${B.buchungen}</b><span><i class="lg">Buchungen erfasst</i><i class="sh">Buchungen</i></span></div><div class="s"><b>${B.entwuerfe}</b><span><i class="lg">Entwürfe geschrieben</i><i class="sh">Entwürfe</i></span></div><div class="s"><b>${(B.minuten_gespart/60).toLocaleString('de-DE',{maximumFractionDigits:1})} Std.</b><span><i class="lg">Zeit gespart (geschätzt)</i><i class="sh">Zeit gespart</i></span></div><div class="bilh">Zeitersparnis geschätzt</div></div></section>
      <section class="sec" id="teamsec"><div class="sechead"><h2>Ihr Team</h2></div><div class="card tteam" id="teamtile">${(()=>{const W=D.agenten.filter(a=>ADOT(a)==='warn'),G=D.agenten.filter(a=>ADOT(a)==='good').length;return `<div class="tth"><span class="dot ${W.length?'warn':'good'}"></span><span><b>${G} von ${D.agenten.length} Helfern ok</b>${W.length?`<small>Hinweis: ${W.map(a=>esc(a.name)).join(', ')}</small>`:'<small class="okk">Alles läuft</small>'}</span></div>`})()}<a class="ob pri runall trun"${D.gesamtlauf_trigger?` data-fire="${esc(D.gesamtlauf_trigger)}"${obj!=='alle'?` data-fire-text="Nur Objekt ${esc(O(obj).kurzname)} bearbeiten."`:''}`:''} role="button" tabindex="0" ${D.gesamtlauf_trigger?'data-href':'target="_blank" rel="noopener" href'}="${cl('/jetzt – HusKI, jetzt alles erledigen'+(obj!=='alle'?' (nur '+O(obj).kurzname+')':'')+'.')}" title="Alle Helfer jetzt einmal ausführen: erst Post und Konto, dann der Rest">▶ Alles jetzt erledigen</a><button class="tlink" data-dv="team">Helfer ansehen</button></div></section></div>
      <div class="grid2"><section class="sec" id="auf"><div class="sechead"><h2>Bei Ihnen zu tun <span class="hc">${OP.filter(x=>!isDone(x.k)).length}</span></h2><small>${OP.filter(x=>!isDone(x.k)).length} offen · Kreis antippen = erledigt</small></div>
        ${opList(OP)}
      </section>
      <section class="sec" id="erg"><div class="sechead"><h2>Ergebnisse</h2><small>antippen für Details</small></div><div class="card mres">${EENT().map(([k,e])=>`<button class="mr" data-dv="e:${k}"><span>${esc(EN(k,e))}</span><b>${k==='monat'?(jsoll-jist>0?eur(jsoll-jist)+' offen':foSum>0?eur2(foSum)+' Forderung':'ausgeglichen'):k==='entwuerfe'?cnt(k)+' offen':k==='belege'?cnt(k)+' im '+MN(belCm()):k==='instand'?(n=>n+' '+(n===1?'Vorgang':'Vorgänge'))(cnt(k)):k==='nk'?'vorläufig':cnt(k)}</b><i>›</i></button>`).join('')}</div></section>
      <section class="sec" id="termine"><div class="sechead"><h2>Anstehende Termine</h2><small>${TM.length?'nächste '+Math.min(4,TM.length):'keine'}</small></div><div class="card tml">${TM.length?TM.slice(0,4).map(f=>{const d=days(f.datum);return `<details class="tm"><summary><span class="td"><b>${new Date(f.datum).getDate()}</b>${new Date(f.datum).toLocaleDateString('de-DE',{month:'short'}).replace('.','')}${f.datum.slice(0,4)!==D.stand.slice(0,4)?' ’'+f.datum.slice(2,4):''}</span><span class="tt2">${esc(f.titel)}<i class="car"></i><small>${f.art==='termin'||/Besichtigung|Termin|Versammlung|Begehung|Wartung|Ablesung/i.test(f.titel)?'Termin':'Frist'}${obj==='alle'?' · '+esc(O(f.objekt).kurzname):''} · ${d<=0?'heute':d===1?'morgen':d<=60?'in '+d+' Tagen':d<730?'in '+Math.round(d/30.4)+' Monaten':'in '+Math.round(d/365)+' Jahren'}</small></span><span class="dot ${d<=14?'warn':'good'}"></span></summary>${f.beschreibung?`<p>${esc(f.beschreibung)}</p>`:''}${f.naechster_schritt?`<p><b>Nächster Schritt:</b> ${esc(f.naechster_schritt)}</p>`:''}${f.quelle?.titel?`<p class="q">Quelle: ${esc(f.quelle.titel)}</p>`:''}</details>`}).join(''):'<div class="empty">Keine Termine in Sicht.</div>'}</div></section>
      <div class="feedwrap"><details class="fold sec feed"><summary><span>Verlauf<i class="car"></i></span><small>was zuletzt passiert ist</small></summary><div class="list">${(()=>{const P=(D.protokoll||[]).filter(fit),LEER=/nichts Neues|keine neue|nichts zu tun/i,GL=/^\s*Gesamtlauf/i;let leer=P.filter(p=>LEER.test(p.text)&&!/erfasst|angelegt|neu\b/i.test(p.text)),first=leer[0];const R=P.filter(p=>!leer.includes(p)||p===first);return R.map((p,ri)=>{const ag=D.agenten.find(x=>x.name===p.agent)||{},gl=GL.test(p.text),more=p===first&&leer.length>1?` <small class="q">· und ${leer.length-1} weitere ${leer.length-1===1?'Prüflauf':'Prüfläufe'} ohne Neues</small>`:'';return `<div class="row">${aic(gl?'lauf':ag.icon,34)}<div class="body"><div class="title">${esc(p.text)}${more}</div><div class="meta">${gl?'Komplettlauf':esc(p.agent)}${where(p)?' · '+where(p):''}</div></div><div class="side">${esc(p.zeit)}</div></div>${ri===2&&R.length>3?'<details class="more"><summary>Weitere Einträge ('+(R.length-3)+')<i class="car"></i></summary>':''}${ri===R.length-1&&R.length>3?'</details>':''}`}).join('')})()||'<div class="empty">Für diese Auswahl ist heute noch nichts passiert.</div>'}</div></details></div></div>
      ${obj==='alle'?(D.objekte.length<2?'':`<section class="sec"><div class="sechead"><h2>Ihre Objekte</h2><small>zum Öffnen antippen</small></div><div class="objs">${D.objekte.map(o=>{const s=o.zahlungen.je_mieter.reduce((a,p)=>a+p.soll,0),i=o.zahlungen.je_mieter.reduce((a,p)=>a+p.ist,0),n=o.aufgaben.filter(a=>a.status!=='erledigt').length;return `<button class="obj" data-obj="${o.id}"><span class="name"><span class="dot ${s>i?'crit':n?'warn':'good'}"></span>${esc(o.kurzname)}</span><span class="cnt">${n} offen</span><span class="sub">${esc(o.ort)} · ${esc(o.nutzung)} · ${o.mieter.length} ${o.mieter.length===1?'Mietvertrag':'Mietverträge'} · ${eur(i)} von ${eur(s)}</span><span class="bar"><i class="${s>i?'crit':''}" style="width:${s?i/s*100:100}%"></i></span></button>`}).join('')}</div></section>`)
      :!mm?`<section class="sec"><div class="sechead"><h2>Mietverträge</h2><small>zum Öffnen antippen</small></div><div class="objs">${O(obj).mieter.map(m=>{const p=O(obj).zahlungen.je_mieter.find(x=>x.mieter===m.id)||{soll:0,ist:0};return `<button class="obj" data-mie="${m.id}"><span class="name"><span class="dot ${p.soll>p.ist?'crit':'good'}"></span>${esc(m.name)}</span><span class="cnt">${eur(m.miete+m.nk)}</span><span class="sub">${esc(m.einheit)} · ${m.ende==='unbefristet'?'unbefristet':'bis '+dt(m.ende)}</span><span class="bar"><i class="${p.soll>p.ist?'crit':''}" style="width:${p.soll?p.ist/p.soll*100:100}%"></i></span></button>`}).join('')}</div></section>`
      :`<section class="sec"><h2>Mietvertrag</h2><div class="card det" style="padding:6px 18px"><table class="tb">${[['Einheit',mm.einheit],['Beginn',dt(mm.beginn)],['Ende',mm.ende==='unbefristet'?'unbefristet':dt(mm.ende)],['Kaltmiete',eur(mm.miete)],['Nebenkosten-Vorauszahlung',eur(mm.nk)],['Nächste Anpassung',dt(mm.naechste_anpassung)]].map(([a,b],i)=>`<tr${i===0?' style="border:0"':''}><td>${a}</td><td>${esc(b)}</td></tr>`).join('')}</table></div><button class="tab" data-mie="alle" style="align-self:flex-start">← alle Mietverträge</button></section>`}
      ${obj!=='alle'&&mie==='alle'&&O(obj).weg?`<section class="sec"><div class="sechead"><h2>Eigentümergemeinschaft</h2><small>${esc(O(obj).weg.verwaltung)}</small></div><div class="card det">
        <div class="eyebrow">Letzte Versammlung · ${dt(O(obj).weg.letzte_versammlung)}</div><p class="lead" style="margin-top:6px">Protokoll liegt in <b>${esc(O(obj).weg.protokoll.split('/').slice(0,-1).join('/'))}</b>. Der Fristenwächter verfolgt jeden Beschluss bis zur Erledigung.</p>
        <table class="tb">${O(obj).weg.beschluesse.map(b=>{const late=b.status!=='erledigt'&&days(b.frist)<0;return `<tr><td>${esc(b.top)} · ${esc(b.titel)}<small>${b.zustaendig==='ich'?'Ihre Aufgabe':'Aufgabe der Verwaltung'} · Frist ${dt(b.frist)}</small></td><td><span class="chip ${b.status==='erledigt'?'good':late?'crit':''}">${b.status==='erledigt'?'erledigt':late?'überfällig':'offen'}</span></td></tr>`}).join('')}</table></div></section>`:''}
      ${obj!=='alle'&&mie==='alle'&&O(obj).beteiligte?`<section class="sec"><h2>Beteiligte</h2><div class="list">${O(obj).beteiligte.map(b=>`<div class="row"><span class="av" style="background:var(--panel);color:var(--ink)">${esc(b.name[0])}</span><div class="body"><div class="title">${esc(b.name)}</div><div class="meta"><span class="chip plain">${esc(b.rolle)}</span>${esc(b.zuletzt)}</div></div></div>`).join('')}</div></section>`:''}
  </div>`}
  <div class="foot"><span>HusKI erstellt Entwürfe. Versenden, Bezahlen und Unterschreiben bleibt bei Ihnen.<br>Tipp: Legen Sie sich diese Seite als Lesezeichen an (⌘D bzw. Strg+D), auf dem Handy über „Zum Home-Bildschirm“. Der Link bleibt immer gleich.</span><span>Hus<b style="color:var(--nord)">KI</b> ${esc(document.querySelector('meta[name="huski-vorlage"]')?.content?'Version '+document.querySelector('meta[name="huski-vorlage"]').content:'')} · True Nordic</span></div>`;

  if(DU)app.innerHTML=DUIFY(app.innerHTML);
  {const fw=document.getElementById('flowwrap');if(fw){if(FLOWOPEN)fw.open=true;fw.addEventListener('toggle',()=>{FLOWOPEN=fw.open;requestAnimationFrame(draw)})}}
  TELLINK(app);
  app.querySelectorAll('#selO,#selO2').forEach(s=>s.onchange=e=>{obj=e.target.value;mie='alle';render()});
  app.querySelectorAll('#selM,#selM2').forEach(s=>s.onchange=e=>{mie=e.target.value;render()});
  const sJ=document.getElementById('selJ');if(sJ)sJ.onchange=e=>{JAHR=e.target.value===JLIVE?null:e.target.value;render()};
  app.querySelectorAll('[data-obj]').forEach(b=>b.onclick=()=>{obj=b.dataset.obj;mie='alle';render();scrollTo({top:0,behavior:'smooth'})});
  app.querySelectorAll('[data-mie]').forEach(b=>b.onclick=()=>{mie=b.dataset.mie;render();scrollTo({top:0,behavior:'smooth'})});
  app.querySelectorAll('[data-fo]').forEach(b=>b.onclick=()=>{setTimeout(()=>(document.querySelector('#pay .ford2')||document.getElementById('det'))?.scrollIntoView({behavior:'smooth',block:'center'}),30)});
  app.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>document.getElementById(b.dataset.go).scrollIntoView({behavior:'smooth'}));
  app.querySelectorAll('[data-dv]').forEach(b=>b.onclick=e=>{e.stopPropagation();openDV(b.dataset.dv)});
  app.querySelectorAll('[data-dvback]').forEach(b=>b.onclick=()=>backDV());
  app.classList.toggle('isdv',!!dv);if(dv==='team'){const ma=app.querySelector('.mteam.tv .mtall');if(ma)ma.open=true}
  app.querySelectorAll('#cols .node').forEach(b=>b.onclick=()=>{const n=b.dataset.n;if(n.startsWith('e:')){openDV(n);return}focus=focus===n?null:n;shown=n;render();setTimeout(()=>document.getElementById('det')?.scrollIntoView({behavior:'smooth',block:'center'}),30)});
  app.querySelectorAll('#cols .node').forEach(b=>{b.onmouseenter=()=>{HOV=b.dataset.n;draw()};b.onmouseleave=()=>{HOV=null;draw()}});
  requestAnimationFrame(draw);
}

const stc=t=>/nicht zugestellt|unzustellbar|fehlgeschlagen|zurückgekommen|abgelehnt|keine Antwort|überfällig/i.test(t)?'warn':/^Entwurf|offen|vergleichen|wartet/i.test(t)?'warn':/erledigt|bezahlt|bestätigt|beantwortet|abgeschlossen|eingegangen/i.test(t)?'good':'plain';
function ansChip(e){if(e.antwort)return `<span class="chip ${/absage|abgesagt|abgelehnt/i.test(e.antwort)?'plain':'good'}">${/absage|abgesagt|abgelehnt/i.test(e.antwort)?'Absage':'beantwortet'}</span>`;
  if(/versendet|verschickt|gesendet/i.test(e.status||'')&&e.antwort_erwartet!==false){const d=e.datum?days(e.datum):0;return `<span class="chip ${d<=-7?'warn':'plain'}">noch keine Antwort${d<0?' · seit '+(-d)+(-d===1?' Tag':' Tagen'):''}</span>`}return ''}
function rows(list,side){return list.length?'<div class="list">'+list.map(e=>`<div class="row"><div class="body"><div class="title">${esc(e.titel)}</div><div class="meta">${e.status?`<span class="chip ${stc(e.status)}">${esc(e.status)}</span>`:''}${e.zahlung?`<span class="chip ${/offen|ausstehend/i.test(e.zahlung)?'warn':'good'}">${/offen|ausstehend/i.test(e.zahlung)?'Zahlung offen':esc(e.zahlung)}</span>`:''}${ansChip(e)}${where(e)}${e.hinweis?`<div style="margin-top:4px;color:var(--warn)">${esc(e.hinweis)}</div>`:''}</div>${e.kontext?`<div class="ktx">${esc(e.kontext)}</div>`:''}</div><div class="side">${side?side(e):dt(e.datum)}</div></div>`).join('')+'</div>':'<div class="empty">Für diese Auswahl gibt es hier noch nichts.</div>'}
function nl(s){if(!s)return '–';const t=new Date(s),d0=new Date(D.stand+'T00:00'),dd=Math.round((new Date(s.slice(0,10)+'T00:00')-d0)/864e5),h=s.slice(11,16);return (dd===0?'heute':dd===1?'morgen':dd<7?t.toLocaleDateString('de-DE',{weekday:'long'}):t.toLocaleDateString('de-DE',{day:'numeric',month:'short'}))+(h?', '+h+' Uhr':'')}
function kv(a){return '<div class="kv">'+a.map(([k,v])=>`<div><small>${k}</small><b>${v}</b></div>`).join('')+'</div>'}
function detail(){
  const [t,k]=[shown.slice(0,1),shown.slice(2)];
  if(t==='q'){const q=D.quellen.find(x=>x.name===k)||{},ag=D.agenten.filter(a=>a.quellen.includes(k));const ok=q.status==='aktiv';
    return `<div class="eyebrow">Quelle</div><h3>${esc(k)}</h3><p class="lead">${esc(q.info)}</p><span class="qst ${ok?'':'pend'}" style="margin:0 0 12px">${QST(q)}</span>${ok&&q.veraltet?`<p class="lead" style="color:var(--warn)">${esc(q.veraltet)}</p>`:''}
    <table class="tb">${ag.map(a=>`<tr><td>${esc(a.name)}<small>${esc(a.rolle)}</small></td><td>nutzt diese Quelle</td></tr>`).join('')}</table>
    ${ok?'':`<p class="lead" style="margin-top:12px">Sagen Sie einfach „HusKI, ${esc(k)} verbinden“. Dann ${ag.length===1?'kann der '+esc(ag[0].name):'können '+ag.map(a=>esc(a.name)).join(' und ')} damit arbeiten.</p>`}`}
  if(t==='a'){const a=D.agenten.find(x=>x.name===k)||{};const offen=objs().flatMap(o=>o.aufgaben.map(x=>({...x,objekt:o.id}))).filter(x=>x.agent===a.name&&fit(x));
    return `<div class="eyebrow">Helfer · ${esc(a.rolle)}</div><h3 style="display:flex;align-items:center;gap:12px">${aic(a.icon,30)}${esc(a.name)}</h3><p class="lead">${a.status==='aktiv'?'Aktiv':'Geplant'} · ${a.braucht_computer?'braucht Ihren Computer':'läuft in der Cloud'} · ${esc(AS(a).ergebnis)}</p>
    <div class="eyebrow" style="margin-top:6px">Routineaufgaben</div><ul class="steps">${a.aufgaben.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>
    <div class="eyebrow" style="margin:16px 0 4px">Offene Vorgänge</div>${rows(offen.map(x=>({...x,datum:x.faellig})))}<div class="eyebrow" style="margin:16px 0 4px">Terminierung</div><p class="lead" style="margin:0">${esc(a.zeitplan||a.rhythmus)} · nächster Lauf ${nl(a.naechster_lauf)}${AS(a).zuletzt?' · zuletzt '+esc(AS(a).zuletzt):''}</p><p style="margin:14px 0 0"><a class="ob pri"${a.trigger_id?` data-fire="${esc(a.trigger_id)}"`:''} role="button" tabindex="0" ${a.trigger_id?'data-href':'target="_blank" rel="noopener" href'}="${cl('HusKI: Helfer '+a.name+' jetzt einmal außer der Reihe ausführen'+(obj!=='alle'?' (nur '+O(obj).kurzname+')':'')+'.')}">▶ Jetzt starten</a></p>`}
  const E=D.ergebnisse[k],L=(E.eintraege||[]).filter(fit);
  let h=`<div class="eyebrow">Ergebnis</div><h3>${esc(E.name)}</h3><p class="lead">${esc(E.unter)}</p>`;
  if(k==='entwuerfe'){const done=e=>e.status==='erledigt'||(!!e.antwort&&e.offen!==true);const op=L.filter(e=>!done(e)).sort((a,b)=>(stc(a.status)==='warn'?0:1)-(stc(b.status)==='warn'?0:1)||(b.datum||'').localeCompare(a.datum||'')),dn=L.filter(done).sort((a,b)=>(b.datum||'').localeCompare(a.datum||''));
    const row=e=>`<div class="row"><div class="body"><div class="title">${esc(e.titel)}</div><div class="meta">${e.status?`<span class="chip ${stc(e.status)}">${esc(e.status)}</span>`:''}${ansChip(e)}${where(e)}</div>${e.kontext||e.hinweis?`<div class="ktx">${esc(e.kontext||e.hinweis)}</div>`:''}${e.antwort?`<div class="ktx ans">${esc(e.antwort)}</div>`:''}</div><div class="side">${dt(e.datum)}</div></div>`;
    return h+(op.length?`<div class="list">${op.map(row).join('')}</div>`:'<div class="empty">Nichts offen – alle Briefe und Mails sind beantwortet.</div>')+(dn.length?`<details class="donebox"><summary>Erledigt · ${dn.length}<i class="car"></i></summary><div class="list">${dn.map(row).join('')}</div></details>`:'')}
  if(k==='belege'){const yr=(dv&&JAHR)||(D.objekte[0]?.zahlungen?.monat||D.stand).slice(0,4);const LY=L.filter(e=>(e.datum||'').startsWith(yr));
    const KN=e=>String(e.kostenart||'Sonstiges').replace(/\s*\(umlagefähig\)/i,'').trim(),UM=e=>/umlagefähig/i.test(e.kostenart||'');const UA=e=>typeof e.umlagefaehig==='number'?e.umlagefaehig:(UM(e)?e.betrag:0),WA=e=>/vorgestreckt|weiterberechnet/i.test(e.kostenart||'')?e.betrag:0;
    const cats={};LY.forEach(e=>{const n=KN(e);const c=cats[n]=cats[n]||{n,s:0,u:0,w:0,c:0};c.s+=e.betrag;c.c++;c.u+=UA(e);c.w+=WA(e)});
    const CL=Object.values(cats).sort((x,y)=>y.s-x.s),mx=Math.max(1,...CL.map(c=>c.s));
    const sumA=LY.reduce((a,e)=>a+e.betrag,0),umA=LY.reduce((a,e)=>a+UA(e),0),anyW=LY.some(e=>WA(e)>0);
    if(belKat&&!cats[belKat])belKat=null;const LF=belKat?LY.filter(e=>KN(e)===belKat):LY;
    const bars=`<div class="bka">${CL.map(c=>`<button class="bk ${belKat===c.n?'on':''} ${belKat&&belKat!==c.n?'off':''}" data-bk="${esc(c.n)}"><span class="bkn">${esc(c.n)}<small>${c.c} ${c.c===1?'Beleg':'Belege'}</small></span><span class="bkb"><i class="u" style="width:${c.u/mx*100}%"></i><i class="w" style="width:${c.w/mx*100}%"></i><i class="r" style="width:${(c.s-c.u-c.w)/mx*100}%"></i></span><b>${eur(c.s)}</b></button>`).join('')}<div class="bkl"><span><i class="u"></i>umlagefähig, über die Betriebskostenabrechnung</span>${anyW?'<span><i class="w"></i>vorgestreckt, per eigener Rechnung an den Mieter</span>':''}<span><i class="r"></i>tragen Sie selbst</span>${belKat?`<button class="bkx" data-bk="">Filter aufheben</button>`:''}</div></div>`;
    const g={};LF.forEach(e=>{const m=(e.datum||'').slice(0,7);(g[m]=g[m]||[]).push(e)});const MA=e=>UA(e)+WA(e);const MK=Object.keys(g).sort().reverse();
    const tab=`<div class="bmon"><div class="bhd"><span>Monat</span><span>umlagefähig</span><span>Betrag</span></div>${MK.map((m,mi)=>`<details class="bmd"${mi===0||belKat?' open':''}><summary><span class="bmn">${MN(m)}<i class="car"></i><small>${g[m].length} ${g[m].length===1?'Beleg':'Belege'}</small></span><span class="bmm">${eur(g[m].reduce((a,e)=>a+UA(e),0))}</span><span class="bms">${eur(g[m].reduce((a,e)=>a+e.betrag,0))}</span></summary>${g[m].sort((x,y)=>y.datum.localeCompare(x.datum)).map(e=>`<div class="bri"><span class="bd">${new Date(e.datum).toLocaleDateString('de-DE',{day:'numeric',month:'numeric'})}</span><span class="bt">${esc(String(e.titel).replace(/\s·\s/,' – '))}<small>${esc(KN(e))}${obj==='alle'&&D.objekte.length>1?' – '+esc(O(e.objekt).kurzname):''}</small></span><span class="bmm">${UA(e)>0?eur(UA(e)):WA(e)>0?'vorgestreckt':''}</span><span class="bms">${eur(e.betrag)}</span></div>`).join('')}</details>`).join('')}</div>`;
    const vgA=LY.reduce((a,e)=>a+WA(e),0);return h+`<div class="kv4b">`+kv([['Belege',LY.length],['Summe',eur(sumA)],['umlagefähig',eur(umA)]].concat(vgA>0?[['vorgestreckt',eur(vgA)]]:[]))+`</div>`+`<h4 class="bh">Wofür das Geld ausgegeben wurde</h4>`+bars+`<h4 class="bh">${belKat?esc(belKat)+' · '+LF.length+' '+(LF.length===1?'Beleg':'Belege'):'Alle Belege'}</h4>`+(LF.length?tab:'<div class="empty">Keine Belege.</div>')}
  if(k==='belege'){const sum=L.reduce((a,e)=>a+e.betrag,0),um=L.filter(e=>/umlagefähig/.test(e.kostenart)).reduce((a,e)=>a+e.betrag,0);const g={};L.forEach(e=>(g[e.kostenart]=g[e.kostenart]||[]).push(e));
    return h+kv([['Belege',L.length],['Summe',eur(sum)],['umlagefähig',eur(um)]])+`<table class="tb">${Object.entries(g).map(([ka,es])=>`<tr><td><b style="font-weight:600">${esc(ka)}</b>${es.map(e=>`<small>${dt(e.datum)} · ${esc(e.titel)}${obj==='alle'?' · '+esc(O(e.objekt).kurzname):''}</small>`).join('')}</td><td>${eur(es.reduce((a,e)=>a+e.betrag,0))}</td></tr>`).join('')}<tr class="sum"><td>Gesamt</td><td>${eur(sum)}</td></tr></table>`}
  if(k==='monat'&&L.length&&L[0].monat){
    const ms=[...new Set(L.map(e=>e.monat))].sort(),sum=(e,t)=>(e.posten||[]).filter(p=>p[2]===t).reduce((a,p)=>a+p[1],0);
    const per=ms.map(mk=>{const es=L.filter(e=>e.monat===mk);return {mk,es,ein:es.reduce((a,e)=>a+sum(e,'ein'),0),aus:es.reduce((a,e)=>a+sum(e,'aus'),0),erw:es.some(e=>e.status==='erwartet')}});
    const ei=per.reduce((a,x)=>a+x.ein,0),au=per.reduce((a,x)=>a+x.aus,0),mx=Math.max(1,...per.map(x=>Math.max(x.ein,x.aus)));
    if(!selMon||(selMon!=='jahr'&&!ms.includes(selMon)))selMon=ms[ms.length-1];const JA=selMon==='jahr';
    const kl=L.flatMap(e=>(e.zu_klaeren||[]).map(z=>({...z,monat:e.monat,objekt:e.objekt}))),fo=L.flatMap(e=>(e.forderungen||[]).map(z=>({...z,monat:e.monat,objekt:e.objekt}))).filter(z=>z.status!=='bezahlt');
    const cur=JA?{mk:'jahr',es:L,ein:ei,aus:au,erw:per.some(x=>x.erw)}:per.find(x=>x.mk===selMon),MNs=mk=>new Date(mk+'-15').toLocaleDateString('de-DE',{month:'short'}).replace('.','');
    const pl=t=>{if(JA){const ag={};L.forEach(e=>(e.posten||[]).filter(p=>p[2]===t).forEach(p=>{const n=String(p[0]).replace(/\s+(Jan|Feb|Mär|Apr|Mai|Jun|Jul|Aug|Sep|Okt|Nov|Dez)\w*\.?(\s*\d{4})?$/i,'');(ag[n]=ag[n]||{s:0,c:0});ag[n].s+=p[1];ag[n].c++}));return Object.entries(ag).sort((a,b)=>b[1].s-a[1].s).map(([n,v])=>`<tr><td>${esc(n)}<small>${v.c} ${v.c===1?'Buchung':'Buchungen'}</small></td><td>${t==='aus'?'− ':''}${eur(v.s)}</td></tr>`).join('')}const BL=(D.__live||D.ergebnisse).belege?.eintraege||[];const BF=(e,p)=>t==='aus'?BL.find(b=>b.objekt===e.objekt&&(b.datum||'').startsWith(e.monat)&&Math.abs(b.betrag-p[1])<0.6):null;return cur.es.flatMap(e=>(e.posten||[]).filter(p=>p[2]===t).map(p=>{const b=BF(e,p);return `<tr><td>${b?`<button class="plk" data-belopen="${esc(String(b.kostenart||'').replace(/\s*\(umlagefähig\)/i,'').trim())}">${esc(p[0])}<span>Beleg ›</span></button>`:esc(p[0])}${obj==='alle'&&D.objekte.length>1?`<small>${esc(O(e.objekt).kurzname)}</small>`:''}</td><td>${t==='aus'?'− ':''}${eur(p[1])}</td></tr>`})).join('')};
    return h+`<div class="kv4b">`+kv([['Einnahmen',eur(ei)],['Ausgaben',eur(au)],['Überschuss',eur(ei-au)]].concat(fo.length?[['Offene Forderungen',eur2(fo.reduce((a,z)=>a+z.betrag,0))]]:[]))+`</div>`
      +(fo.length?`<h4 class="bh">Offene Forderungen nach Rechnung</h4><div class="fplain">${FORD(fo)}</div>`:'')
      +(kl.length?`<div class="klar"><b>Zu klären · ${kl.length}</b>${kl.map(z=>`<div>${esc(z.titel)}<span>${MN(z.monat)}${obj==='alle'?' · '+esc(O(z.objekt).kurzname):''} · ${eur(z.betrag)}</span></div>`).join('')}</div>`:'')
      +`<h4 class="bh">Einnahmen und Ausgaben je Monat</h4><div class="mbars" role="list">${per.map(x=>`<button class="mb${x.mk===selMon?' on':''}${x.erw?' erw':''}" data-mon="${x.mk}" title="${MN(x.mk)}: ${eur(x.ein)} ein, ${eur(x.aus)} aus"><span class="bb"><i class="in" style="height:${x.ein/mx*100}%"></i><i class="out" style="height:${x.aus/mx*100}%"></i></span><small>${MNs(x.mk)}</small></button>`).join('')}</div><div class="mleg"><span><i class="in"></i>Einnahmen</span><span><i class="out"></i>Ausgaben</span><span>Monat antippen für Details</span></div>`
      +`<h4 class="bh">${JA?'Ganzes Jahr kumuliert':MN(selMon)} <span class="bhs2">${JA?MN(ms[0])+' bis '+MN(ms[ms.length-1])+(cur.erw?', Dezember noch nicht vollständig':''):cur.erw?'noch nicht vollständig auf dem Konto':'laut Kontoauszug belegt'}</span><button class="mbj" data-mon="${JA?ms[ms.length-1]:'jahr'}">${JA?'Einzelmonat ansehen':'Ganzes Jahr ansehen'}</button></h4><table class="tb mtab">${pl('ein')}${pl('aus')}<tr class="sum"><td>Saldo ${JA?'Jahr':MN(selMon)}</td><td style="color:var(--${cur.ein-cur.aus<0?'crit':'good'})">${eur(cur.ein-cur.aus)}</td></tr></table>`}
  if(k==='monat'){const ei=L.reduce((a,e)=>a+e.einnahmen,0),au=L.reduce((a,e)=>a+e.ausgaben,0);
    return h+kv([['Einnahmen',eur(ei)],['Ausgaben',eur(au)],['Überschuss',eur(ei-au)]])+`<table class="tb">${L.map(e=>`<tr><td>${esc(e.titel)}<small>${eur(e.einnahmen)} Einnahmen · ${eur(e.ausgaben)} Ausgaben</small></td><td>${eur(e.einnahmen-e.ausgaben)}</td></tr>`).join('')}<tr class="sum"><td>Überschuss</td><td>${eur(ei-au)}</td></tr></table>`}
  if(k==='nk'&&E.laufend){const LL=E.laufend.filter(fit),yr=D.stand.slice(0,4),curMo=+D.stand.slice(5,7);
    const rows_=LL.map(e=>{const sm=+e.voraus_seit.slice(5,7),miss=Math.max(0,sm-1),endV=e.voraus_ist+(e.voraus_gefordert||0)+Math.max(0,12-curMo)*e.voraus_monat,prog=e.plan_umlagefaehig-endV;return {...e,sm,miss,endV,prog}});
    const pl=rows_.reduce((a,e)=>a+e.plan_umlagefaehig,0),vi=rows_.reduce((a,e)=>a+e.voraus_ist+(e.forderung_status==='bezahlt'?(e.voraus_gefordert||0):0),0),vg=rows_.reduce((a,e)=>a+(e.forderung_status==='bezahlt'?0:(e.voraus_gefordert||0)),0),pr=rows_.reduce((a,e)=>a+e.prog,0);
    const vj=E.vorjahr?(E.vorjahr.eintraege||[]).filter(fit):[];
    return h+`<div class="kv4">${kv([['Umlagefähig (Plan)',eur(pl)],['Gezahlt bis heute',eur(vi)]].concat(vg?[[rows_.every(e=>!e.voraus_gefordert||e.forderung_status!=='offen')?'In Rechnung gestellt':'Offene Forderung',eur(vg)]]:[]).concat([[Math.abs(pr)<1?'Voraussichtlich':pr>0?'Rest: Nachzahlung':'Rest: Guthaben',Math.abs(pr)<1?'ausgeglichen':eur(Math.abs(pr))]]))}</div>`
     +rows_.map(e=>{const erw=Math.max(0,12-curMo)*(e.voraus_monat||0);return `<div class="nkr2"><div class="nkh"><b>${esc(e.titel)}${obj==='alle'&&D.objekte.length>1?' – '+esc(O(e.objekt).kurzname):''}</b><span class="nkres ${e.prog>1?'warn':''}">${Math.abs(e.prog)<1?'voraussichtlich ausgeglichen':e.prog>0?'Nachzahlung ca. '+eur(e.prog):'Guthaben ca. '+eur(-e.prog)}</span></div>
       <table class="nkt"><tr><td>Umlagefähig laut Plan</td><td>${eur(e.plan_umlagefaehig)}</td></tr><tr><td>Vorauszahlungen gezahlt</td><td>− ${eur(e.voraus_ist)}</td></tr>${e.voraus_gefordert?`<tr><td>${e.forderung_status==='bezahlt'?'Per Rechnung nachgezahlt':e.forderung_status==='gestellt'?'In Rechnung gestellt':'Offene Forderung'}${e.vorgang?` <button class="xlink nkxb" data-nkx="${esc(VG(e))}">${esc(VG(e))} ${NKX.has(VG(e))?'▴':'▾'}</button>`:''}</td><td>− ${eur(e.voraus_gefordert)}</td></tr>${e.vorgang&&NKX.has(VG(e))?(()=>{const v=VG(e),r=(D.ergebnisse.monat?.rechnungen||[]).find(x=>x.vorgang===v)||{},ps=ALLFO().filter(z=>VG(z)===v);return `<tr class="nkx"><td colspan="2"><div class="nkxd"><div class="nkxm">Rechnung ${esc(v)}${r.versendet?' – versendet '+dtk(r.versendet):''}${r.faellig?', fällig '+dtk(r.faellig):''}</div>${ps.map(z=>`<div class="nkxp"><span>${esc(String(z.titel).split(' – ')[0])}</span><span>${eur2(z.betrag)}</span></div>`).join('')}<div class="nkxp nkxs"><span>Rechnungsbetrag</span><span>${eur2(ps.reduce((a,z)=>a+z.betrag,0))}</span></div></div></td></tr>`})():''}`:''}${erw?`<tr><td>Noch erwartet bis Dezember</td><td>− ${eur(erw)}</td></tr>`:''}<tr class="sum"><td>${Math.abs(e.prog)<1?'Voraussichtlich ausgeglichen':e.prog>0?'Voraussichtliche Nachzahlung':'Voraussichtliches Guthaben'}</td><td>${eur(Math.abs(e.prog))}</td></tr></table>
       <div class="nkm">${Array.from({length:12},(_,i)=>`<i class="${i+1<e.sm?(e.voraus_gefordert?'inv':'no'):i+1<=curMo?'ok':'fut'}" title="${MN(yr+'-'+String(i+1).padStart(2,'0'))}"></i>`).join('')}</div>
       <div class="mleg"><span><i class="in"></i>Vorauszahlung erhalten</span>${e.miss&&e.voraus_gefordert?'<span><i style="background:#e3b65c"></i>'+(e.forderung_status==='bezahlt'?'per Rechnung nachgezahlt':'per Rechnung gefordert')+'</span>':''}${e.miss&&!e.voraus_gefordert?'<span><i style="background:#b9c4cd"></i>ohne Vorauszahlung</span>':''}</div>
       ${e.voraus_monat&&Math.abs(e.voraus_monat-e.plan_umlagefaehig/12)>1?`<p class="nkn">Vorauszahlung ${eur(e.voraus_monat)} im Monat, umlagefähig laut Plan ${eur2(e.plan_umlagefaehig/12)}. Die Differenz gleicht die Abrechnung aus.</p>`:''}${e.miss&&!e.voraus_gefordert?`<p class="nkn warn">Für Januar bis ${MN(yr+'-'+String(e.sm-1).padStart(2,'0'))} fehlen rund ${eur(e.miss*e.voraus_monat)}. Nachfordern geht mit der Abrechnung bis 31.12.${+yr+1}.</p>`:''}</div>`}).join('')
     +`<details class="calc"><summary>So ist gerechnet<i class="car"></i></summary><ul>${rows_.map(e=>e.quelle?`<li><b>Quelle ${esc(e.titel)}:</b> ${esc(e.quelle)}</li>`:'').join('')}
        <li><b>Umlagefähig (Plan):</b> der auf den Mieter umlegbare Teil der Kosten für ${yr}${rows_.some(e=>/Wirtschaftsplan/.test(e.quelle||''))?' – bei der Eigentumswohnung aus dem Wirtschaftsplan der WEG (Hausgeld ohne Instandhaltungsrücklage und Verwaltung)':''}; bei anderen Objekten die Kosten des Vorjahres als Schätzung. Die Quelle steht je Mieter dabei.</li>
        <li><b>Vorauszahlungen bis heute:</b> die Betriebskostenanteile, die laut Kontoauszug mit der Miete eingegangen sind.</li>
        <li><b>Rest:</b> umlagefähige Kosten minus bereits gezahlt, minus offene Forderung bzw. schon in Rechnung gestellt, minus noch erwartete Monatsbeträge bis Dezember. Was übrig bleibt, ist die voraussichtliche Nachzahlung oder das Guthaben.</li>
        <li><b>Fehlende Monate:</b> Monate ohne Vorauszahlung × aktueller Monatsbetrag – ein Anhaltspunkt, keine Rechnung.</li>
        <li>Endgültig wird es erst mit der Hausgeld- bzw. Kostenabrechnung; dann rechnet HusKI die Abrechnung nach den Umlageschlüsseln im Mietvertrag.</li></ul></details>`
     +``
     +(vj.length?`<div class="eyebrow" style="margin:16px 0 4px">${esc(E.vorjahr.name)}</div><table class="tb">${vj.map(e=>{const d=e.kosten-e.voraus;return `<tr><td>${esc(e.titel)}<small>${esc(e.status||'')}</small></td><td style="color:var(--${d>0?'warn':'good'})">${d>0?'Nachzahlung '+eur(d):'Guthaben '+eur(-d)}</td></tr>`}).join('')}</table>`:'')}
  if(k==='nk'){const ko=L.reduce((a,e)=>a+e.kosten,0),vo=L.reduce((a,e)=>a+e.voraus,0);
    return h+kv([['Kosten',eur(ko)],['Vorauszahlungen',eur(vo)],[ko>vo?'Nachzahlungen':'Guthaben',eur(Math.abs(ko-vo))]])+`<table class="tb">${L.map(e=>{const d=e.kosten-e.voraus;return `<tr><td>${esc(e.titel)}<small>${eur(e.kosten)} Kosten · ${eur(e.voraus)} vorausgezahlt${obj==='alle'?' · '+esc(O(e.objekt).kurzname):''}</small></td><td style="color:var(--${d>0?'warn':'good'})">${d>0?'Nachzahlung '+eur(d):'Guthaben '+eur(-d)}</td></tr>`}).join('')}</table>`}
  if(k==='anlagev'&&E.prognose){const P=E.prognose.filter(fit);if(!P.length)return h+'<div class="empty">Für diese Auswahl liegt noch keine Prognose vor.</div>';
    const S=(e,t)=>e[t].reduce((a,p)=>a+p[1],0),ein=P.reduce((a,e)=>a+S(e,'einnahmen'),0),wk=P.reduce((a,e)=>a+S(e,'werbungskosten'),0),erg=ein-wk,gs=E.grenzsteuersatz,aus=P.reduce((a,e)=>a+(e.ausblick||[]).reduce((x,y)=>x+y[1],0),0),multi=P.length>1;
    const row=(e,t,p,i,neg)=>{const key=e.objekt+'|'+t+'|'+i,op=NKX.has(key);return `<tr class="avr${p[2]?' avc':''}"${p[2]?` data-nkx="${esc(key)}"`:''}><td>${esc(p[0])}${p[2]?`<span class="avt">${op?'▴':'▾'}</span>`:''}</td><td>${neg?'− ':''}${eur(p[1])}</td></tr>${op&&p[2]?`<tr class="nkx"><td colspan="2"><div class="nkxd">${esc(p[2])}</div></td></tr>`:''}`};
    const RDET=v=>{const r=(D.__live||D.ergebnisse).monat?.rechnungen?.find(x=>x.vorgang===v)||{},ps=ALLFO().filter(z=>VG(z)===v);return `<div class="nkxd"><div class="nkxm">Rechnung ${esc(v)}${r.versendet?' – versendet '+dtk(r.versendet):''}${r.faellig?', fällig '+dtk(r.faellig):''}</div>${ps.map(z=>`<div class="nkxp"><span>${esc(String(z.titel).split(' – ')[0])}</span><span>${eur2(z.betrag)}</span></div>`).join('')}<div class="nkxp nkxs"><span>Rechnungsbetrag</span><span>${eur2(ps.reduce((a,z)=>a+z.betrag,0))}</span></div></div>`};
    return h+`<div class="kv4b">`+kv([['Einnahmen',eur(ein)],['Werbungskosten',eur(wk)],[erg<0?'Verlust':'Überschuss',eur2(Math.abs(erg))]].concat(aus?[['Fließt später zu',eur(aus)]]:[]))+`</div>`
      +P.map(e=>`${multi?`<h4 class="bh">${esc(O(e.objekt).kurzname)}</h4>`:''}<h4 class="bh">Einnahmen</h4><table class="tb avt2">${e.einnahmen.map((p,i)=>row(e,'e',p,i)).join('')}<tr class="sub"><td>Summe Einnahmen</td><td>${eur(S(e,'einnahmen'))}</td></tr></table>
        <h4 class="bh">Werbungskosten</h4><table class="tb avt2">${e.werbungskosten.map((p,i)=>row(e,'w',p,i,true)).join('')}<tr class="sub"><td>Summe Werbungskosten</td><td>− ${eur(S(e,'werbungskosten'))}</td></tr><tr class="sum"><td>${S(e,'einnahmen')-S(e,'werbungskosten')<0?'Verlust':'Überschuss'}</td><td>${eur2(S(e,'einnahmen')-S(e,'werbungskosten'))}</td></tr></table>
        ${(e.ausblick||[]).length?`<h4 class="bh">Fließt später zu</h4><table class="tb avt2">${e.ausblick.map(a=>`<tr${a[3]?` class="avr avc" data-nkx="${esc(a[3])}"`:''}><td>${esc(a[0])}${a[3]?`<span class="avt">${esc(a[3])} ${NKX.has(a[3])?'▴':'▾'}</span>`:''}<small>${esc(String(a[2]||'').replace(/^Rechnung\s+\S+?[,–]\s*/,''))}</small></td><td>+ ${eur2(a[1])}</td></tr>${a[3]&&NKX.has(a[3])?`<tr class="nkx"><td colspan="2">${RDET(a[3])}</td></tr>`:''}`).join('')}</table>`:''}${(e.hinweise||[]).length?`<details class="calc avh"><summary>Hinweise (${e.hinweise.length})<i class="car"></i></summary>${e.hinweise.map(x=>`<p class="nkn">${esc(x)}</p>`).join('')}</details>`:''}`).join('')
      +`<details class="calc"><summary>So ist gerechnet<i class="car"></i></summary><ul>
        <li>${gs?`Grobe Steuerwirkung bei ${gs} % Grenzsteuersatz: etwa ${eur(Math.abs(erg)*gs/100)} ${erg<0?'weniger':'mehr'} Einkommensteuer.`:`${erg<0?'Ein Verlust aus Vermietung mindert Ihre übrigen steuerpflichtigen Einkünfte.':'Der Überschuss erhöht Ihre steuerpflichtigen Einkünfte.'} Für eine Euro-Schätzung nennt HusKI auf Wunsch Ihren ungefähren Grenzsteuersatz.`}</li>
        <li><b>Einnahmen:</b> Kaltmiete und Betriebskosten-Vorauszahlungen, die laut Kontoauszug im Jahr eingegangen sind (Zuflussprinzip); fehlende Monate bis Dezember hochgerechnet${P[0]&&P[0].stand?', Stand '+dt(P[0].stand):''}.</li>
        <li><b>Werbungskosten:</b> im Jahr gezahlte Kosten laut Belegen und Kontoauszügen – Schuldzinsen (nicht die Tilgung), Hausgeld ohne Instandhaltungsrücklage, Grundbesitzabgaben, Reparaturen, Versicherungen. Zeile antippen zeigt die Herleitung.</li>
        <li><b>Fließt später zu:</b> offene Forderungen zählen steuerlich erst im Jahr, in dem das Geld eingeht. Sie stehen deshalb gesondert und nicht in der Summe.</li>
        <li><b>AfA:</b> in der Regel 2 % des Gebäudeanteils am Kaufpreis pro Jahr (Grund und Boden wird nicht abgeschrieben).</li>
        <li><b>Vermietung an Angehörige:</b> Liegt die Miete unter 66 % der ortsüblichen Miete, sind die Werbungskosten nur eingeschränkt absetzbar. HusKI prüft das mit Ihnen.</li>
        <li>Vorläufig, keine Steuerberatung. Die endgültige Anlage V erstellt HusKI nach Jahresende aus allen Belegen.</li></ul></details>`}
  if(k==='anlagev'){return h+L.map(e=>{const wk=e.posten.reduce((a,p)=>a+p[1],0);return `<table class="tb" style="margin-bottom:14px"><tr><td><b style="font-weight:600">${esc(e.titel)}</b><small>${esc(e.status)}</small></td><td></td></tr><tr><td>Mieteinnahmen</td><td>${eur(e.einnahmen)}</td></tr>${e.posten.map(p=>`<tr><td>${esc(p[0])}</td><td>− ${eur(p[1])}</td></tr>`).join('')}<tr class="sum"><td>Überschuss</td><td>${eur(e.einnahmen-wk)}</td></tr></table>`}).join('')||'<div class="empty">Für diese Auswahl gibt es hier noch nichts.</div>'}
  return h+rows(L.sort((a,b)=>(b.datum||'').localeCompare(a.datum||'')));
}

let EDGES=[],HOV=null;const FOCUSG=()=>focus;
function draw(){
  const flow=document.getElementById('flow'),svg=document.getElementById('net');if(!flow)return;
  const R=flow.getBoundingClientRect();svg.setAttribute('viewBox',`0 0 ${R.width} ${R.height}`);
  const pos=n=>{const el=flow.querySelector(`[data-n="${CSS.escape(n)}"]`);if(!el)return null;const r=el.getBoundingClientRect();return{l:r.left-R.left,r:r.right-R.left,y:r.top-R.top+r.height/2}};
  const qok=n=>(D.quellen.find(q=>q.name===n)||{}).status==='aktiv';
  const qw=n=>{const q=D.quellen.find(x=>x.name===n)||{};return q.status!=='aktiv'||!!q.veraltet};EDGES=[];D.agenten.forEach(a=>{const on=a.status==='aktiv',aw=ADOT(a)==='warn'||ADOT(a)==='crit';a.quellen.forEach(q=>EDGES.push({f:'q:'+q,t:'a:'+a.name,live:on&&qok(q),w:aw&&qw(q)}));a.liefert.forEach(e=>EDGES.push({f:'a:'+a.name,t:'e:'+e,live:on,w:aw}))});
  let h='';EDGES.forEach((e,i)=>{const A=pos(e.f),B=pos(e.t);if(!A||!B)return;const x1=A.r,x2=B.l,m=(x1+x2)/2;e.id='p'+i;
    h+=`<path id="p${i}" class="${e.live?'live':''}${e.w?' warnp':''}" d="M${x1},${A.y} C${m},${A.y} ${m},${B.y} ${x2},${B.y}"/>`;
    if(e.live){const dur=(8+((i*7)%10)/2).toFixed(1),b=-((i*2.3)%9).toFixed(1);h+=`<circle class="halo" r="6"><animateMotion dur="${dur}s" repeatCount="indefinite" begin="${b}s"><mpath href="#p${i}"/></animateMotion></circle><circle r="2.6"><animateMotion dur="${dur}s" repeatCount="indefinite" begin="${b}s"><mpath href="#p${i}"/></animateMotion></circle>`}});
  svg.innerHTML=h;
  const cols=document.getElementById('cols');cols.querySelectorAll('.hl,.sel').forEach(x=>x.classList.remove('hl','sel'));const focus=HOV||FOCUSG();if(!focus){cols.classList.remove('dim');svg.classList.remove('dim');return}const on=new Set([focus]);
  EDGES.forEach(e=>{if(e.f===focus||e.t===focus){on.add(e.f);on.add(e.t);document.getElementById(e.id)?.classList.add('hl')}});
  if(focus.startsWith('q:'))EDGES.forEach(e=>{if(on.has(e.f)&&e.f.startsWith('a:')){on.add(e.t);document.getElementById(e.id)?.classList.add('hl')}});
  if(focus.startsWith('e:'))EDGES.forEach(e=>{if(on.has(e.t)&&e.t.startsWith('a:')){on.add(e.f);document.getElementById(e.id)?.classList.add('hl')}});
  on.forEach(n=>cols.querySelector(`[data-n="${CSS.escape(n)}"]`)?.classList.add('hl'));
  cols.querySelector(`[data-n="${CSS.escape(focus)}"]`)?.classList.add('sel');
  cols.classList.add('dim');svg.classList.add('dim');
}
addEventListener('resize',()=>requestAnimationFrame(draw));
const ctx=()=>mie!=='alle'?`Mietvertrag ${M(mie).name} (${O(obj).kurzname})`:obj!=='alle'?`Objekt ${O(obj).kurzname}`:'alle meine Objekte';
const url=q=>'https://claude.ai/new?q='+encodeURIComponent(`HusKI: ${q} – Bezug: ${ctx()}.`);
const $a=id=>document.getElementById(id);
let SAMPLE=null,HIST=[],BUSY=false,LASTQ='';
const capP=(n)=>{try{return (window.claude&&claude.use)?claude.use(n).catch(()=>null):Promise.resolve(null)}catch(e){return Promise.resolve(null)}};
setTimeout(()=>{capP('sample').then(x=>{SAMPLE=x});
},0);
function bub(cls,txt){const d=document.createElement('div');d.className='b '+cls;d.textContent=txt;$a('asklog').appendChild(d);$a('asklog').scrollTop=1e6;return d}
function brief(){return `Du bist HusKI, der Assistent eines privaten Vermieters, und antwortest im Chatfenster seines HusKI-Dashboards. Antworte auf Deutsch und sieze den Vermieter immer („Sie“), kurz und klar (höchstens fünf Sätze oder eine kurze Liste), in reinem Text ohne Markdown, Nutze nur die Dashboard-Daten unten; was dort nicht steht, sagst du ehrlich und schlägst vor, über „Im Chat weitermachen“ in Claude weiterzuarbeiten (dort hat HusKI Zugriff auf Ablage und Postfach). Beträge in Euro, Daten als TT.MM.JJJJ. Interne Kennungen wie Rechnungs- oder Vorgangsnummern (z. B. L5-2026-01) nennst du nicht, sondern beschreibst den Vorgang mit Worten („die Rechnung über die Betriebskosten“). Nenne nie Konto-, Ausweis- oder Steuernummern. Du sendest, bezahlst oder änderst nichts. Heute ist ${new Date().toLocaleDateString('de-DE')}. Aktueller Bezug im Dashboard: ${ctx()}.\n\nDashboard-Daten (JSON):\n${JSON.stringify(D)}`}
async function send(q){q=(q||'').trim();if(!q||BUSY)return;LASTQ=q;$a('askt').value='';$a('askq').innerHTML='';$a('askgo').href=url(q);
  bub('u',q);
  if(!SAMPLE){const d=bub('e','Antworten direkt hier gehen in dieser Ansicht nicht. ');const l=document.createElement('a');l.href=url(q);l.target='_blank';l.rel='noopener';l.textContent='In Claude fragen';d.appendChild(l);return}
  BUSY=true;const out=bub('a','…');
  const msgs=HIST.length?[...HIST,{role:'user',content:q}]:[{role:'user',content:brief()+'\n\nFrage: '+q}];
  try{const r=await SAMPLE(msgs,{cache:false,modelTier:'default',onText:({text})=>{out.textContent=text;$a('asklog').scrollTop=1e6}});
    out.textContent=r.text;HIST=[...msgs,{role:'assistant',content:r.text}].slice(-12);if(HIST[0].role!=='user')HIST=HIST.slice(1);
    if(HIST.length&&!HIST[0].content.startsWith('Du bist HusKI'))HIST=[{role:'user',content:brief()+'\n\nFrage: '+HIST[0].content},...HIST.slice(1)];
  }catch(e){out.className='b e';out.textContent=e&&e.code==='rate_limited'?'HusKI braucht eine kurze Pause. Bitte gleich noch einmal versuchen.':e&&e.code==='not_granted'?'Sie haben der Seite das Fragen nicht erlaubt. Über „Im Chat weitermachen“ geht es in Claude weiter.':'Das hat gerade nicht geklappt. Über „Im Chat weitermachen“ geht es in Claude weiter.';if(e&&e.code==='not_granted')SAMPLE=null}
  BUSY=false}
function askOpen(){const ask=$a('ask');$a('askctx').textContent='Bezug: '+ctx();
  const qs=['Was ist diese Woche zu tun?','Wie stehen die Mieteingänge?','Welche Fristen kommen als Nächstes?','Erklär mir die offenen Punkte.'];
  const box=$a('askq');box.innerHTML='';
  if(!$a('asklog').children.length){qs.forEach(q=>{const b=document.createElement('button');b.className='q';b.textContent=q;b.onclick=()=>send(q);box.appendChild(b)});
    if(D.testphase&&!D.testphase.erledigt){const f=document.createElement('button');f.className='q';f.type='button';f.setAttribute('data-fbform','');f.textContent='Feedback zu HusKI geben';box.appendChild(f)}}
  const t=$a('askt'),g=$a('askgo');const upd=()=>{g.href=url(t.value.trim()||LASTQ||'Bitte gib mir einen kurzen Überblick.')};t.oninput=upd;upd();ask.hidden=false;setTimeout(()=>t.focus(),50)}
$a('asksend').onclick=()=>send($a('askt').value);
$a('askt').onkeydown=e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();send($a('askt').value)}};
document.getElementById('fab').onclick=()=>{const a=document.getElementById('ask');a.hidden?askOpen():a.hidden=true};
document.getElementById('askx').onclick=()=>document.getElementById('ask').hidden=true;
{const y=restoreView();VREST=true;render();if(y)requestAnimationFrame(()=>scrollTo(0,y))}
})();
</script>
</body>
</html>

~~~~
