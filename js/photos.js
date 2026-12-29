/* ============================================================
   Photos page: albums open here, on our own website.
   The pictures are in img/albums/<year>/ as 001.jpg (big) and
   001s.jpg (small), 002.jpg and 002s.jpg, and so on.
   To add an album: add its folder, then its year and number of photos below.
   ============================================================ */
(function () {
  const ALBUMS = {2020: 250, 2021: 113, 2022: 40, 2023: 41, 2024: 134, 2025: 117, 2026: 199}; // year: number of photos
  const box = document.getElementById("photo-app");
  if (!box) return;
  const el = (tag, props, ...kids) => { const n = Object.assign(document.createElement(tag), props || {}); n.append(...kids); return n; };
  const file = (year, n) => "/img/albums/" + year + "/" + String(n).padStart(3, "0");
  const pic = (src, alt) => el("img", { src, alt, loading: "lazy" });
  let photos = [], at = 0;
  const albums = Object.keys(ALBUMS).sort().reverse();

  /* ---- big photo view ---- */
  let big = el("img", { alt: "" }), turn = 0;
  const count = el("p", { className: "lb-count" });
  const btn = (cls, label, sign, fn) => { const b = el("button", { type: "button", className: cls, textContent: sign, onclick: fn }); b.setAttribute("aria-label", label); return b; };
  const view = el("dialog", { className: "lightbox" }, big, count,
    btn("lb-close", "Close", "×", () => view.close()), btn("lb-prev", "Previous photo", "‹", () => show(at - 1)), btn("lb-next", "Next photo", "›", () => show(at + 1)));
  view.setAttribute("aria-label", "Photo");
  document.body.append(view);
  // Loads a picture fully before it is shown, so nothing blank or half-drawn appears.
  const load = src => { const im = el("img", { src, alt: "" }); return im.decode().then(() => im, () => im); };
  const put = im => { im.alt = big.alt; big.replaceWith(im); big = im; };
  // The small picture (already on the page) shows right away at full size; the sharp one replaces it in the same spot.
  async function show(i, open) {
    const n = photos.length, mine = ++turn;
    at = (i + n) % n;
    const p = photos[at], sharp = load(p.big), first = await Promise.race([load(p.small), sharp]);
    if (mine !== turn || !(open || view.open)) return; // closed or moved on meanwhile
    big.alt = "Camp photo " + (at + 1) + " of " + n;
    put(first);
    count.textContent = (at + 1) + " of " + n;
    if (!view.open) view.showModal();
    const im = await sharp;
    if (mine !== turn) return;
    if (im !== first && im.naturalWidth) put(im);
    for (const k of [at + 1, at - 1]) { const q = photos[(k + n) % n]; load(q.small); load(q.big); } // get the neighbours ready
  }
  view.addEventListener("close", () => { turn++; });
  view.addEventListener("keydown", e => { if (e.key === "ArrowLeft") show(at - 1); if (e.key === "ArrowRight") show(at + 1); });
  view.addEventListener("click", e => { // a click on the dark area closes
    if (e.target !== view && e.target !== big) return;
    const r = big.getBoundingClientRect(), s = Math.min(r.width / big.naturalWidth, r.height / big.naturalHeight) || 1;
    if (Math.abs(e.clientX - r.left - r.width / 2) > big.naturalWidth * s / 2 || Math.abs(e.clientY - r.top - r.height / 2) > big.naturalHeight * s / 2) view.close();
  });
  let x0 = null;
  view.addEventListener("touchstart", e => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  view.addEventListener("touchend", e => { if (x0 === null) return; const d = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(d) > 50) show(at + (d < 0 ? 1 : -1)); });

  const grid = list => el("div", { className: "photo-grid" }, ...list.map((p, i) => {
    const b = el("button", { type: "button", onclick: () => { photos = list; show(i, true); } }, pic(p.small, ""));
    b.setAttribute("aria-label", "Open photo " + (i + 1)); return b;
  }));

  function draw() {
    const year = location.hash.slice(1);
    if (view.open) view.close();
    if (ALBUMS[year]) {
      const list = Array.from({ length: ALBUMS[year] }, (_, i) => ({ small: file(year, i + 1) + "s.jpg", big: file(year, i + 1) + ".jpg" }));
      box.replaceChildren(el("p", {}, el("a", { href: "#albums", textContent: "← All albums" })), el("h2", { textContent: "Best of " + year }), grid(list));
      box.scrollIntoView();
      return;
    }
    box.replaceChildren(el("h2", { textContent: "Best of each summer" }), el("div", { className: "album-grid", id: "albums" }, ...albums.map(y =>
      el("a", { href: "#" + y, className: "album" }, pic(file(y, 1) + "s.jpg", ""), el("span", { textContent: "Best of " + y })))));
  }
  window.addEventListener("hashchange", draw);
  draw();
})();
