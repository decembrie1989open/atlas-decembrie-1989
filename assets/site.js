/* Shared helpers & 14-plate lightbox for Atlas Decembrie 1989 (Working Paper v3.1) */
const FIGURES = [
  {src:"figuri/fig4_anatomia_pacii_perechi_oglinda_hip019.png", cap:"Figura 1 — Anatomia păcii: Perechi-Oglindă, Matricea C1–C4 și impactul C2 = 72,0% (HIP-019)"},
  {src:"figuri/fig3_doua_revolutii_decuplate_hip018.png", cap:"Figura 2A — Cele două revoluții decuplate: Faza 1 vs. Faza 2 (Pearson r = 0,126 — HIP-018)"},
  {src:"figuri/fig1_harta_romania_hip016.png", cap:"Figura 2B — Harta letalității post-22 dec. 1989 pe cele 42 de județe și Legea Nodurilor Militare (HIP-016)"},
  {src:"figuri/fig2_graf_motor_bistratificat_hip017.png", cap:"Figura 3 — Orbirea comunicațională (23 dec.), Motorul Bistratificat și Almaz-2 hibrid (HIP-017 + HIP-007)"},
  {src:"figuri/fig6_audit_pista_sovietica_v2.png", cap:"Figura 4 — Auditul pe 4 niveluri al pistei sovietice: Malta, Moscova (24 dec.), inflația 0→40.000 și frontiera URSS (HIP-012+010+005)"},
  {src:"figuri/fig7_audit_matematic_si_cedo_v2.png", cap:"Figura 5 — Auditul matematic al bilanțurilor oficiale (1989–2019) și blocajul judiciar în 6 hotărâri CEDO (HIP-011+013)"},
  {src:"figuri/fig8_audit_nlp_terorist_20dec_v2.png", cap:"Figura 6 — Audit NLP/lexical: Genetica cuvântului terorist și inversiunea în <2 ore din 20 dec. 1989 (HIP-003)"},
  {src:"figuri/fig9_anatomia_bucurestiului_480_hip020.png", cap:"Figura 7 — Anatomia Bucureștiului (480 morți = 56,3% din RO): dispozitivul MApN, curba TVR (−89,2% pe 24 dec.) și efectul de pârghie (HIP-020)"},
  {src:"figuri/fig10_arbore_copiere_hip027.png", cap:"Figura 8 — Pilonul III (Cap. 9): Arborele copierii ascunse SRI → Senat → Parchet 2019 și cele 4 inversiuni alfabetice (p_cond = 1/432, HIP-027)"},
  {src:"figuri/fig11_selectie_biologica_hip022.png", cap:"Figura 9 — Pilonul III (Cap. 10): Selecția biologică a vinovaților Senat 1994 vs. Parchet 2019 (ρ = +0,040; fără GDPR +0,167, HIP-022)"},
  {src:"figuri/fig12_asincronie_intuneric_hip028.png", cap:"Figura 10 — Pilonul III (Cap. 11): Asincronia debutului focului terestru pe 14 orașe (13/14 după apus, p_2s = 0,0237, HIP-028)"},
  {src:"figuri/fig13_semnatura_balistica_hip029.png", cap:"Figura 11 — Pilonul III (Cap. 12): Triada balistică fără adversar organizat (14.617 cartușe/mort, 0 teroriști, 0 simulatoare, HIP-029)"},
  {src:"figuri/fig14_orbire_cibernetica_hip023.png", cap:"Figura 12 — Pilonul III (Cap. 13): Orbirea cibernetică live T0 (+780 MW ecrane Guvern, 35h Brazi) și dublul control negativ (HIP-023+024)"},
  {src:"figuri/fig5_metodologie_pipeline.png", cap:"Figura 13 — Arhitectura metodologică v3.1: Abducție asistată de LLM + Verificare Deterministă pe 3 piloni (Secț. 15)"}
];

let lbIdx = 0;

function norm(s) {
  return (s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

function openLightboxByIdx(i) {
  const lb = document.getElementById("lightbox");
  if (!lb) return;
  lbIdx = (i + FIGURES.length) % FIGURES.length;
  const f = FIGURES[lbIdx];
  document.getElementById("lightbox-img").src = f.src;
  document.getElementById("lightbox-cap").textContent = `${lbIdx + 1}/${FIGURES.length} — ${f.cap}`;
  const dl = document.getElementById("lightbox-dl");
  if (dl) dl.href = f.src;
  lb.classList.add("open");
}

function stepLightbox(d) { openLightboxByIdx(lbIdx + d); }
function closeLightbox() {
  const lb = document.getElementById("lightbox");
  if (lb) lb.classList.remove("open");
}

document.addEventListener("keydown", e => {
  const lb = document.getElementById("lightbox");
  if (!lb || !lb.classList.contains("open")) return;
  if (e.key === "Escape") closeLightbox();
  if (e.key === "ArrowRight") stepLightbox(1);
  if (e.key === "ArrowLeft") stepLightbox(-1);
});

window.addEventListener("scroll", () => {
  const bar = document.getElementById("progress-bar");
  if (!bar) return;
  const h = document.documentElement;
  bar.style.width = ((h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) * 100) + "%";
}, {passive: true});

function copyText(id, btn) {
  const el = document.getElementById(id);
  if (!el) return;
  const txt = el.textContent.trim();
  navigator.clipboard.writeText(txt).then(() => {
    const oldHtml = btn.innerHTML;
    btn.textContent = "Copiat în clipboard";
    setTimeout(() => { btn.innerHTML = oldHtml; }, 1600);
  });
}

function openTab(id, btn) {
  document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
  document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
  const panel = document.getElementById(id);
  if (panel) panel.classList.add("active");
  if (btn) btn.classList.add("active");
}
