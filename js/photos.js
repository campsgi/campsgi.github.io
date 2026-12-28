/* ============================================================
   Photos page: albums open here, on our own website.
   Album lists come from /api/photos. Until that is connected to
   Facebook, visitors see a few camp pictures and a short note.
   ============================================================ */
(function () {
  const box = document.getElementById("photo-app"), soon = document.getElementById("photo-soon");
  if (!box) return;
  const el = (tag, props, ...kids) => { const n = Object.assign(document.createElement(tag), props || {}); n.append(...kids); return n; };
  const get = async p => { const r = await fetch("/api/photos" + p); if (!r.ok) throw new Error(r.status); return r.json(); };
  const pic = (src, alt) => el("img", { src, alt, loading: "lazy", referrerPolicy: "no-referrer" });
  let albums = [], photos = [], at = 0, turn = 0;

  /* ---- big photo view ---- */
  const big = el("img", { alt: "", referrerPolicy: "no-referrer" }), count = el("p", { className: "lb-count" });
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
  const note = t => el("p", { className: "muted", textContent: t });

  async function draw() {
    const mine = ++turn, key = location.hash.slice(1), a = albums.find(x => x.key === key);
    if (view.open) view.close();
    if (a) {
      box.replaceChildren(el("p", {}, el("a", { href: "#albums", textContent: "← All albums" })), el("h2", { textContent: a.title }), note("Loading photos…"));
      box.scrollIntoView();
      try { const j = await get("/" + key); if (mine === turn) box.lastChild.replaceWith(j.photos.length ? grid(j.photos) : note("No photos here yet.")); }
      catch (e) { if (mine === turn) box.lastChild.replaceWith(note("These photos didn't load. Please try again in a few minutes.")); }
      return;
    }
    const latest = el("div");
    box.replaceChildren(el("h2", { textContent: "Best of each summer" }), el("div", { className: "album-grid", id: "albums" }, ...albums.map(x =>
      el("a", { href: "#" + x.key, className: "album" }, ...(x.cover ? [pic(x.cover, "")] : []), el("span", { textContent: x.title })))), latest);
    try { const j = await get("/latest"); if (mine === turn && j.photos.length) latest.replaceChildren(el("h2", { className: "mt", textContent: "Latest from camp" }), grid(j.photos)); } catch (e) { /* albums still work */ }
  }
  get("").then(j => { albums = j.albums; soon.hidden = true; box.hidden = false; draw(); window.addEventListener("hashchange", draw); }).catch(() => { /* note stays */ });
})();
