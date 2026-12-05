/* Tooltips for the two charts on duruunalan.com/circa/.
   The charts are plain HTML and CSS and work without this file.
   Each mark that has a tooltip carries data-tip='{"t": title, "r": [[label, value], ...]}'. */
(() => {
  const tip = document.getElementById("tip");
  if (!tip) return;
  let cur = null;

  function place(x, y) {
    const r = tip.getBoundingClientRect();
    let left = x + 14, top = y + 14;
    if (left + r.width > innerWidth - 8) left = Math.max(8, x - r.width - 14);
    if (top + r.height > innerHeight - 8) top = Math.max(8, y - r.height - 14);
    tip.style.left = left + "px";
    tip.style.top = top + "px";
  }

  function show(el, x, y) {
    if (el !== cur) {
      let d;
      try { d = JSON.parse(el.dataset.tip); } catch (err) { return; }
      tip.replaceChildren();
      const b = document.createElement("b");
      b.textContent = d.t;
      const tb = document.createElement("table");
      for (const [k, v] of d.r) {
        const row = tb.insertRow();
        row.insertCell().textContent = k;
        row.insertCell().textContent = v;
      }
      tip.append(b, tb);
      if (cur) cur.classList.remove("on");
      el.classList.add("on");
      cur = el;
    }
    tip.hidden = false;
    place(x, y);
  }

  function hide() {
    tip.hidden = true;
    if (cur) cur.classList.remove("on");
    cur = null;
  }

  for (const plot of document.querySelectorAll(".plot")) {
    const move = e => {
      const el = e.target.closest && e.target.closest("[data-tip]");
      if (el && plot.contains(el)) show(el, e.clientX, e.clientY);
      else hide();
    };
    plot.addEventListener("pointermove", move);
    plot.addEventListener("pointerdown", move);
    plot.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") hide(); });
  }
  document.addEventListener("pointerdown", e => {
    if (!(e.target.closest && e.target.closest(".plot"))) hide();
  });
  addEventListener("scroll", () => { if (cur) hide(); }, {passive: true});
  addEventListener("keydown", e => { if (e.key === "Escape") hide(); });
})();
