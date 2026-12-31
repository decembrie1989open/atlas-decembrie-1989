/* Funcții comune și lightbox pentru cele 15 planșe — Atlas Decembrie 1989 (Working Paper v3.8) */
const FIGURES = [
  {src:"figuri/fig5_metodologie_pipeline.png", cap:"Figura 3 — Etapele de lucru: corpus, ipoteze, protocol și codificare, verificare după tipul probei, verdict, control și evaluare"},
  {src:"figuri/fig1_harta_romania_hip016.png", cap:"Figura 18 — Morții de după 22 decembrie pe județe și testul efectivelor județene ale Securității (HIP-016); geometria județelor: Runfola et al. 2020"},
  {src:"figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png", cap:"Figura 19 — Trei perechi de orașe și cele patru condiții locale C1–C4 (HIP-019)"},
  {src:"figuri/fig2_graf_motor_bistratificat_hip017.png", cap:"Figura 20 — Modelul propus: comunicații întrerupte, alarme și incidente locale (HIP-017 + HIP-007)"},
  {src:"figuri/fig9_anatomia_bucurestiului_480_hip020.png", cap:"Figura 21 — București și Ilfov: dispunerea trupelor, incidentele majore și răniții de la Televiziune (HIP-020)"},
  {src:"figuri/fig10_arbore_copiere_hip027.png", cap:"Figura 22 — Textele comune dintre SRI, Senat și Parchet și poziția separată a Raportului Tismăneanu (HIP-027)"},
  {src:"figuri/fig11_selectie_biologica_hip022.png", cap:"Figura 23 — Mențiunile actorilor-cheie în Raportul Senatului, în rechizitorii și în Raportul Tismăneanu (HIP-022)"},
  {src:"figuri/fig8_audit_nlp_terorist_20dec_v2.png", cap:"Figura 24 — Vocabularul teleconferinței și al cuvântării televizate din 20 decembrie și atestările anterioare ale termenului „terorist” (HIP-003)"},
  {src:"figuri/fig7_audit_matematic_si_cedo_v2.png", cap:"Figura 25 — Bilanțurile oficiale, erorile de adunare și soluțiile din cinci anchete examinate de CEDO (HIP-011 + HIP-013)"},
  {src:"figuri/fig6_audit_pista_sovietica_v2.png", cap:"Figura 26 — Pista sovietică: patru verificări în documente (HIP-012 + HIP-010 + HIP-005)"},
  {src:"figuri/fig12_asincronie_intuneric_hip028.png", cap:"Figura 27 — Ora primului foc terestru în orașele cu debut documentat (HIP-028)"},
  {src:"figuri/fig13_semnatura_balistica_hip029.png", cap:"Figura 28 — Muniția raportată la numărul morților, pe locuri documentate (HIP-029)"},
  {src:"figuri/fig3_doua_revolutii_decuplate_hip018.png", cap:"Figura 40 — Morții din Faza 1 și din Faza 2 în cele 40 de județe din provincie (HIP-018)"},
  {src:"figuri/scheme/e3.png", cap:"Figura 41 — Titularii funcțiilor de conducere la nivel central, 21–31 decembrie 1989, și intervalele în care sursele nu concordă"},
  {src:"figuri/fig14_orbire_cibernetica_hip023.png", cap:"Figura 42 — Producția raportată și cea reală de energie: 4 decembrie 1989 și diferențele din 4–8 decembrie (HIP-023)"}
];

let lbIdx = 0;

function norm(s) {
  return (s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

let lbOpener = null;

function openLightboxByIdx(i) {
  const lb = document.getElementById("lightbox");
  if (!lb) return;
  lbIdx = (i + FIGURES.length) % FIGURES.length;
  const f = FIGURES[lbIdx];
  const img = document.getElementById("lightbox-img");
  img.src = f.src;
  img.alt = f.cap;
  document.getElementById("lightbox-cap").textContent = `${f.cap} (planșa ${lbIdx + 1} din ${FIGURES.length})`;
  const dl = document.getElementById("lightbox-dl");
  if (dl) dl.href = f.src;
  if (lb.classList.contains("open")) return;
  lbOpener = document.activeElement;
  lb.setAttribute("role", "dialog");
  lb.setAttribute("aria-modal", "true");
  lb.setAttribute("aria-label", "Planșă mărită");
  lb.classList.add("open");
  const closeBtn = document.getElementById("lb-close");
  if (closeBtn) closeBtn.focus();
}

function stepLightbox(d) { openLightboxByIdx(lbIdx + d); }
function closeLightbox() {
  const lb = document.getElementById("lightbox");
  if (!lb || !lb.classList.contains("open")) return;
  lb.classList.remove("open");
  if (lbOpener && lbOpener.isConnected) lbOpener.focus();
  lbOpener = null;
}

document.addEventListener("keydown", e => {
  const lb = document.getElementById("lightbox");
  if (!lb || !lb.classList.contains("open")) return;
  if (e.key === "Escape") closeLightbox();
  if (e.key === "ArrowRight") { e.preventDefault(); stepLightbox(1); }
  if (e.key === "ArrowLeft") { e.preventDefault(); stepLightbox(-1); }
  if (e.key === "Tab") {
    /* Focusul rămâne în fereastra deschisă */
    const items = [...lb.querySelectorAll("button, a[href]")];
    if (!items.length) return;
    const pos = items.indexOf(document.activeElement);
    e.preventDefault();
    items[(pos + (e.shiftKey ? -1 : 1) + items.length) % items.length].focus();
  }
});

window.addEventListener("scroll", () => {
  const bar = document.getElementById("progress-bar");
  if (!bar) return;
  const h = document.documentElement;
  bar.style.width = ((h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) * 100) + "%";
}, {passive: true});

/* Copiere fără Clipboard API (pagină deschisă local sau permisiune refuzată) */
function copyFallback(txt) {
  const ta = document.createElement("textarea");
  ta.value = txt;
  ta.setAttribute("readonly", "");
  ta.style.position = "fixed";
  ta.style.opacity = "0";
  document.body.appendChild(ta);
  ta.select();
  let ok = false;
  try { ok = document.execCommand("copy"); } catch (err) { ok = false; }
  ta.remove();
  return ok;
}

function copyText(id, btn) {
  const el = document.getElementById(id);
  if (!el) return;
  const txt = el.textContent.trim();
  const report = ok => {
    if (!btn) return;
    if (btn.dataset.label === undefined) btn.dataset.label = btn.innerHTML;
    btn.textContent = ok ? "Copiat în clipboard" : "Copierea nu a reușit; selectați textul manual";
    clearTimeout(btn._copyTimer);
    btn._copyTimer = setTimeout(() => { btn.innerHTML = btn.dataset.label; }, ok ? 1600 : 4000);
  };
  const viaApi = navigator.clipboard && navigator.clipboard.writeText
    ? navigator.clipboard.writeText(txt)
    : Promise.reject(new Error("Clipboard API indisponibil"));
  viaApi.then(() => report(true)).catch(() => report(copyFallback(txt)));
}

function openTab(id, btn) {
  document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
  document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
  const panel = document.getElementById(id);
  if (panel) panel.classList.add("active");
  if (btn) btn.classList.add("active");
}

/* Secțiunile mutate față de versiunile anterioare: trimite la locul actual.
   O ancoră goală cu data-moved, păstrată pe pagina veche, are același efect. */
const MOVED_SECTIONS = {
  "index.html": { "presa": "#citare" },
  "metodologie.html": {
    "corpus-viz": "#corpus", "contrib-sub": "#corpus", "metod-tabs": "#audit", "t-arch": "#audit",
    "t-sources": "#corpus", "t-stats": "#statistica", "t-filter5": "#audit"
  },
  "anexe.html": { "anexa-a": "#anexa-b" }
};

function followMovedSection() {
  const page = location.pathname.split("/").pop() || "index.html";
  const id = location.hash.slice(1);
  const el = id ? document.getElementById(id) : null;
  if (el && el.tagName === "DETAILS") el.open = true;
  const target = el ? el.dataset.moved : (MOVED_SECTIONS[page] || {})[id];
  if (target) location.replace(target);
}
followMovedSection();
window.addEventListener("hashchange", followMovedSection);

/* Cuprinsul paginii: se construiește din titlurile secțiunilor și urmărește poziția cititorului */
(function () {
  const nav = document.querySelector("nav.local");
  if (!nav) return;
  const sect = [...document.querySelectorAll(".pagina-text > section[id]")].filter(s => s.querySelector("h2"));
  if (sect.length < 2 && !document.querySelector(".pagina-text h3")) { return; }
  const text = h => h.textContent.trim().replace(/\s+/g, " ").replace(/^([IVX]+\.)(?=\S)/, "$1 ");
  const lista = document.createElement("ol"), puncte = [];
  const leg = (id, t) => { const a = document.createElement("a"); a.href = "#" + id; a.textContent = t; return a; };
  sect.forEach(s => {
    const li = document.createElement("li"), sub = document.createElement("ol");
    li.append(leg(s.id, text(s.querySelector("h2"))));
    puncte.push({el: s, li, a: li.firstChild});
    [...s.querySelectorAll("h3")].filter(h => !h.closest("details, .viz-card, .toc-group")).forEach((h, k) => {
      if (!h.id) h.id = s.id + "-" + (k + 1);
      const l = document.createElement("li"); l.append(leg(h.id, text(h))); sub.append(l);
      puncte.push({el: h, li, a: l.firstChild});
    });
    if (sub.children.length) li.append(sub);
    lista.append(li);
  });
  const t = document.createElement("p"); t.className = "local-t"; t.textContent = "În această pagină";
  nav.append(t, lista);
  document.body.classList.add("cu-local");
  let asteapta = false;
  const urmareste = () => {
    asteapta = false;
    let i = 0;
    puncte.forEach((p, k) => { if (p.el.getBoundingClientRect().top <= 120) i = k; });
    puncte.forEach((p, k) => { if (k === i) p.a.setAttribute("aria-current", "true"); else p.a.removeAttribute("aria-current"); p.li.classList.toggle("deschis", p.li === puncte[i].li); });
    const s = puncte[i].li.firstChild; if (s !== puncte[i].a) s.setAttribute("aria-current", "true");
  };
  window.addEventListener("scroll", () => { if (!asteapta) { asteapta = true; requestAnimationFrame(urmareste); } }, {passive: true});
  urmareste();
})();
