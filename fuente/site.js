/* ============ DATOS DEL NEGOCIO (confirmar con el cliente) ============ */
const CONFIG = {
  whatsapp: "50241583903",                   // número de WhatsApp principal (Petapa Central)
  promoHasta: "2027-01-01T00:00:00-06:00",   // las promociones se ocultan solas en esta fecha
  redes: { facebook: "https://www.facebook.com/share/1A8jEdq4pQ/", instagram: "", tiktok: "https://www.tiktok.com/@servirepuestos39" }
};
/* ===================================================================== */

const $ = s => document.querySelector(s);
const wa = t => `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(t)}`;

// Promociones vigentes
const promoOn = Date.now() < new Date(CONFIG.promoHasta).getTime();
if (!promoOn) {
  document.querySelectorAll("[data-promo]").forEach(e => e.remove());
  const np = $(".no-promo"); if (np) np.hidden = false;
}

// Enlaces de WhatsApp
document.querySelectorAll("[data-wa]").forEach(a => { a.href = wa(a.dataset.wa.replace(/\\n/g, "\n")); });

// Redes sociales (solo las que tengan enlace)
const SOC = {
  facebook: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21h3Z"/></svg>',
  instagram: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
  tiktok: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 3c.3 2.2 1.6 3.6 3.9 3.8v2.6c-1.4.1-2.6-.3-3.9-1.1v5.6c0 6.9-7.6 9.1-10.6 4.1-2-3.2-.8-8.9 5.6-9.1v2.7c-.5.1-1 .2-1.4.4-1.4.5-2.2 1.4-2 3 .4 3.1 6.1 4 5.6-2V3h2.8Z"/></svg>'
};
const soc = $("#social");
if (soc) soc.innerHTML = Object.entries(CONFIG.redes).filter(([, v]) => v).map(([k, v]) => `<a href="${v}" target="_blank" rel="noopener" aria-label="${k}">${SOC[k]}</a>`).join("");

// Banner
const track = $("#track");
if (track) {
  const slider = $(".slider"), slides = [...track.children], DUR = 5500;
  let cur = 0, timer;
  slider.style.setProperty("--dur", DUR + "ms");
  const dotsEl = $("#dots");
  dotsEl.innerHTML = slides.map((_, i) => `<button aria-label="Ir a diapositiva ${i + 1}"></button>`).join("");
  const dots = [...dotsEl.children];
  const go = i => {
    cur = (i + slides.length) % slides.length;
    track.style.transform = `translateX(-${cur * 100}%)`;
    dots.forEach((d, k) => { d.classList.remove("on"); if (k === cur) { void d.offsetWidth; d.classList.add("on"); } });
    restart();
  };
  const restart = () => { clearTimeout(timer); if (!slider.classList.contains("paused")) timer = setTimeout(() => go(cur + 1), DUR); };
  window.go = go;
  dots.forEach((d, i) => d.onclick = () => go(i));
  $(".arrow.prev").onclick = () => go(cur - 1);
  $(".arrow.next").onclick = () => go(cur + 1);
  slider.addEventListener("mouseenter", () => { slider.classList.add("paused"); clearTimeout(timer); });
  slider.addEventListener("mouseleave", () => { slider.classList.remove("paused"); go(cur); });
  document.addEventListener("visibilitychange", () => { if (document.hidden) clearTimeout(timer); else restart(); });
  let sx = null;
  track.addEventListener("touchstart", e => sx = e.touches[0].clientX, { passive: true });
  track.addEventListener("touchend", e => { if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 45) go(cur + (dx < 0 ? 1 : -1)); sx = null; });
  go(0);
}

// Menú móvil, año, animaciones y botón flotante
function drawer(o) { $("#drawer").classList.toggle("open", o); document.body.style.overflow = o ? "hidden" : ""; }
$("#yr").textContent = new Date().getFullYear();
const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }), { threshold: .12 });
document.querySelectorAll(".reveal").forEach(el => io.observe(el));
const fl = $(".wa-float");
const onS = () => fl.classList.toggle("show", scrollY > window.innerHeight * 0.7);
addEventListener("scroll", onS, { passive: true }); onS();

// Banners de imágenes por categoría (página de repuestos)
document.querySelectorAll(".mini").forEach((m, idx) => {
  const tr = m.querySelector(".mtrack"), n = tr.children.length, dots = m.querySelector(".mdots");
  if (n < 2) return;
  let c = 0, t;
  dots.innerHTML = Array.from({ length: n }, (_, i) => `<button aria-label="Imagen ${i + 1}"></button>`).join("");
  const ds = [...dots.children];
  const go = i => { c = (i + n) % n; tr.style.transform = `translateX(-${c * 100}%)`; ds.forEach((d, k) => d.classList.toggle("on", k === c)); clearTimeout(t); t = setTimeout(() => go(c + 1), 3500); };
  ds.forEach((d, i) => d.onclick = () => go(i));
  m.addEventListener("mouseenter", () => clearTimeout(t));
  m.addEventListener("mouseleave", () => go(c));
  let sx = null;
  m.addEventListener("touchstart", e => sx = e.touches[0].clientX, { passive: true });
  m.addEventListener("touchend", e => { if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) go(c + (dx < 0 ? 1 : -1)); sx = null; });
  ds[0].classList.add("on");
  t = setTimeout(() => go(1), 3500 + idx * 400);
});

// Menú de categorías: resalta la categoría visible
const cn = document.querySelectorAll(".catnav a");
if (cn.length) {
  const ob = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) cn.forEach(a => a.classList.toggle("on", a.getAttribute("href") === "#" + e.target.id)); }), { rootMargin: "-45% 0px -50% 0px" });
  document.querySelectorAll(".rcat").forEach(s => ob.observe(s));
}
