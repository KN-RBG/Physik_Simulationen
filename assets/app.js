const THEMEN=["Elektrisches Feld","Magnetisches Feld","Induktion","Mechanische Schwingungen","Mechanische Wellen","Elektromagnetische Schwingungen","Elektromagnetische Wellen","Interferenz","Atom- und Quantenphysik"];
const KURSSTUFE="Kursstufe JG1/JG2";
let katalog=[];
// Kapitel sind nach Thema UND Klassenstufe eindeutig. Interne Themenwerte
// bleiben unverändert, auch falls ein Thema in mehreren Stufen vorkommt.
function kapitelSchluessel(thema,stufe){return JSON.stringify([thema,stufe]);}
function kapitelName(thema,stufe){return thema+" ("+(stufe===KURSSTUFE?"Kursstufe":"Klasse "+stufe)+")";}
function sichtbareThemen(stufe) {
 const gruppen=new Map();
 for(const s of katalog){
  if(s.thema==="Weitere Themen")continue;
  for(const k of s.klassenstufen){
   if(stufe&&k!==stufe)continue;
   const key=kapitelSchluessel(s.thema,k);
   if(!gruppen.has(key))gruppen.set(key,{key,thema:s.thema,stufe:k,label:kapitelName(s.thema,k)});
  }
 }
 const rank=t=>THEMEN.includes(t)?THEMEN.indexOf(t):THEMEN.length;
 return [...gruppen.values()].sort((a,b)=>{
  if(a.stufe===KURSSTUFE&&b.stufe===KURSSTUFE)return rank(a.thema)-rank(b.thema);
  if(a.stufe===KURSSTUFE)return -1;
  if(b.stufe===KURSSTUFE)return 1;
  return a.stufe.localeCompare(b.stufe,"de",{numeric:true});
 });
}
function filterAnpassen(stufe,themen) {
 const kursSichtbar=!stufe||stufe===KURSSTUFE;
 const kurs=el("kursart"),fach=el("thema"),vorher=fach.value;
 el("kursart-filter").hidden=!kursSichtbar;
 el("kursart-hinweis").hidden=!kursSichtbar;
 el("kursart-filter").parentElement.classList.toggle("ohne-kursart",!kursSichtbar);
 kurs.disabled=!kursSichtbar;
 if(!kursSichtbar)kurs.value="";
 const options=["alle",...themen.map(t=>t.key)];
 if(JSON.stringify([...fach.options].map(o=>o.value))!==JSON.stringify(options)){
  fach.replaceChildren(new Option("Alle Themengebiete","alle"),...themen.map(t=>new Option(t.label,t.key)));
 }
 fach.options[0].textContent=themen.length?"Alle Themengebiete":"Noch keine Themengebiete";
 fach.disabled=!themen.length;
 fach.value=themen.some(t=>t.key===vorher)?vorher:"alle";
 return kursSichtbar;
}
const el=(id)=>document.getElementById(id);
function kursBadges(s){
 const row=document.createElement("div");row.className="kurszuordnung";row.setAttribute("aria-label","Kurszuordnung");
 const k=s.kurszuordnung;if(!k)return row;
 function add(text,kind,detail){const span=document.createElement("span");span.className="kurs-badge kurs-"+kind;span.textContent=text;if(detail)span.title=detail;row.append(span);}
 if(k.bf)add("BF","bf",k.bf_schulcurriculum?"Basisfach: Ergänzung durch das Schulcurriculum; keine Pflicht des Bildungsplans V2.":"Basisfach mit Schwerpunkt Quantenphysik, Bildungsplan V2: "+k.bf_kompetenzen);
 if(k.lf_schulcurriculum)add("LF · Vertiefung (Schulcurriculum)","vertiefung","Ergänzung des Leistungsfachs im Schulcurriculum; keine Zuordnung zum Basisfach.");
 else if(k.lf)add("LF","lf","Leistungsfach, Bildungsplan V2: "+k.lf_kompetenzen);
 return row;
}
function render(){const modus=document.querySelector('input[name=ansicht]:checked').value,stufe=el("klasse").value,gang=el("bildungsgang").value;
const themen=sichtbareThemen(stufe),kursSichtbar=filterAnpassen(stufe,themen);
const kurs=el("kursart").value,fach=el("thema").value,q=el("suche").value.toLocaleLowerCase("de");
const kapitel=themen.find(t=>t.key===fach),effektiveStufe=kapitel?.stufe||stufe;
const gefunden=katalog.filter(s=>s.thema!=="Weitere Themen"&&(!kapitel||s.thema===kapitel.thema)&&(!effektiveStufe||s.klassenstufen.includes(effektiveStufe))&&(!gang||s.bildungsgaenge.includes(gang))&&(!kurs||(("bf"===kurs||"lf"===kurs)&&s.kurszuordnung?.[kurs]===true))&&(s.titel+" "+s.beschreibung+" "+s.thema).toLocaleLowerCase("de").includes(q));
const bereiche=modus==="klassen"?[...new Set(gefunden.flatMap(s=>effektiveStufe?s.klassenstufen.filter(k=>k===effektiveStufe):s.klassenstufen))].sort((a,b)=>a.localeCompare(b,"de",{numeric:true})).map(k=>({label:k,stufe:k})):(kapitel?[kapitel]:themen);
const ziel=el("ergebnisse");ziel.replaceChildren();el("anzahl").textContent=gefunden.length+" Einträge";
if(!themen.length)return;
if(!gefunden.length&&modus==="klassen"){const p=document.createElement("p");p.className="empty";p.textContent=kurs||q||stufe||gang||fach!=="alle"?"Keine Simulationen entsprechen den gewählten Filtern.":"Noch keine geprüften Klassenstufen-Zuordnungen vorhanden. Bitte auf „Nach Themengebiet“ wechseln; die Zuordnungen werden später ergänzt.";ziel.append(p);return}
for(const bereich of bereiche){const section=document.createElement("section");section.className="topic";const h=document.createElement("h2");h.textContent=bereich.label;section.append(h);
const items=gefunden.filter(s=>s.klassenstufen.includes(bereich.stufe)&&(modus==="klassen"||s.thema===bereich.thema));
if(!items.length){const p=document.createElement("p");p.className="empty";p.textContent=kurs?"Keine passenden Simulationen für diese Kursart.":"Simulationen in Vorbereitung";section.append(p)}
else{const cards=document.createElement("div");cards.className="grid";for(const s of items){const card=document.createElement("article");card.className="card";const title=document.createElement("h3");title.textContent=s.titel;const heading=document.createElement("div");heading.className="card-heading";heading.append(title);const version=document.createElement("span");version.className="sim-version";version.textContent="V"+(s.version||"1.0");version.title="Versionsstand der Simulation "+(s.version||"1.0");heading.append(version);card.append(heading);if(kursSichtbar&&bereich.stufe===KURSSTUFE)card.append(kursBadges(s));const desc=document.createElement("p");desc.textContent=s.beschreibung;card.append(desc);const meta=document.createElement("p");meta.className="meta";meta.textContent="Klassenstufen: "+(s.klassenstufen.join(", ")||"noch nicht zugeordnet")+" · Bildungsgang: "+(s.bildungsgaenge.join(", ")||"noch nicht geprüft");card.append(meta);const links=document.createElement("div");links.className="links";for(const [label,url] of [["Python herunterladen",s.python_download_url],["HTML starten",s.html_url],["Webprojekt (Prototyp)",s.webprojekt_url]])if(url){const a=document.createElement("a");a.href=url;a.textContent=label;if(label==="Python herunterladen")a.download=url.split("/").pop();else{a.target="_blank";a.rel="noopener noreferrer"}links.append(a)}if(s.html_url&&s.qr_url){const download=document.createElement("a");download.href=s.qr_url;download.download="QR-Code-"+s.id+".svg";download.textContent="QR-Code (Download)";download.title="QR-Code als hochauflösende SVG-Datei herunterladen";links.append(download);const showQr=document.createElement("button");showQr.type="button";showQr.className="qr-display-button";showQr.textContent="QR-Code (Anzeige)";showQr.addEventListener("click",()=>openQr(s));links.append(showQr)}if(!s.python_download_url&&s.python_url){const note=document.createElement("span");note.className="meta";note.textContent="Python-Download noch in Vorbereitung";links.append(note)}card.append(links);cards.append(card)}section.append(cards)}ziel.append(section)}
}
function openQr(s){
  const dialog=el("qr-dialog");
  if(!dialog||!s.qr_url||!s.html_url)return;
  el("qr-title").textContent="QR-Code: "+s.titel;
  const img=el("qr-image");
  img.src=s.qr_url;
  img.alt="QR-Code für die Simulation "+s.titel;
  const target=new URL(s.html_url,document.baseURI);
  el("qr-target").textContent=target.href;
  dialog.showModal();
}
async function start(){el("qr-close").addEventListener("click",()=>el("qr-dialog").close());el("qr-dialog").addEventListener("click",event=>{if(event.target===el("qr-dialog"))el("qr-dialog").close()});for(const input of document.querySelectorAll("input,select"))input.addEventListener("input",render);try{const r=await fetch("daten/simulationen.json",{cache:"no-store"});if(!r.ok)throw Error("HTTP "+r.status);katalog=(await r.json()).simulationen;render()}catch(e){el("ergebnisse").textContent="Der Simulationskatalog konnte nicht geladen werden. Bitte die Seite über einen Webserver öffnen."}}
start();

