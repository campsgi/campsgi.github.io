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
  const big = el("img", { alt: "" }), count = el("p", { className: "lb-count" });
  const btn = (cls, label, sign, fn) => { const b = el("button", { type: "button", className: cls, textContent: sign, onclick: fn }); b.setAttribute("aria-label", label); return b; };
  const view = el("dialog", { className: "lightbox" }, big, count,
    btn("lb-close", "Close", "×", () => view.close()), btn("lb-prev", "Previous photo", "‹", () => show(at - 1)), btn("lb-next", "Next photo", "›", () => show(at + 1)));
  view.setAttribute("aria-label", "Photo");
  document.body.append(view);
  function show(i) {
    at = (i + photos.length) % photos.length;
    big.src = photos[at].big; big.alt = "Camp photo " + (at + 1) + " of " + photos.length;
    count.textContent = (at + 1) + " of " + photos.length;
    if (!view.open) view.showModal();
  }
  view.addEventListener("keydown", e => { if (e.key === "ArrowLeft") show(at - 1); if (e.key === "ArrowRight") show(at + 1); });
  view.addEventListener("click", e => { if (e.target === view) view.close(); });
  let x0 = null;
  view.addEventListener("touchstart", e => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  view.addEventListener("touchend", e => { if (x0 === null) return; const d = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(d) > 50) show(at + (d < 0 ? 1 : -1)); });

  const grid = list => el("div", { className: "photo-grid" }, ...list.map((p, i) => {
    const b = el("button", { type: "button", onclick: () => { photos = list; show(i); } }, pic(p.small, ""));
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
