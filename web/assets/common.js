/* =========================================================
   Nephro Tools (static) — 共通スクリプト
   ・入力値の読み取り（Streamlit の number_input 同様に min/max でクランプ）
   ・スライダーの値表示、スマホ時の入力パネル開閉
   ・メトリクス/アラート/タブの小物
   ・軽量SVGチャート（外部ライブラリ不要）
   ========================================================= */
(function () {
  "use strict";
  const NT = {};
  window.NT = NT;

  NT.$ = (id) => document.getElementById(id);

  NT.esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  /** 数値入力を読む。空欄/不正値は既定値、min/max 属性でクランプ */
  NT.num = function (id) {
    const el = NT.$(id);
    let v = parseFloat(el.value);
    if (!isFinite(v)) v = parseFloat(el.defaultValue);
    if (!isFinite(v)) v = 0;
    const mn = el.min !== "" ? parseFloat(el.min) : -Infinity;
    const mx = el.max !== "" ? parseFloat(el.max) : Infinity;
    return Math.min(mx, Math.max(mn, v));
  };
  NT.radio = (name) => {
    const el = document.querySelector('input[name="' + name + '"]:checked');
    return el ? el.value : null;
  };
  NT.chk = (id) => !!NT.$(id).checked;
  NT.setVal = (id, v) => {
    const el = NT.$(id);
    el.value = v;
    NT.syncRange(el);
  };

  /** Python の f"{x:.nf}" 相当 */
  NT.f = (x, d = 1) => (isFinite(x) ? Number(x).toFixed(d) : "—");
  /** Python の int() 相当（0方向へ切り捨て） */
  NT.int = (x) => Math.trunc(x);
  /** Python の round()（偶数丸め）相当 */
  NT.pyRound = function (x) {
    const r = Math.round(x);
    return Math.abs(x % 1) === 0.5 && r % 2 !== 0 ? r - 1 : r;
  };
  NT.fmtInt = (x) => Math.round(x).toLocaleString("en-US");

  /* ---------- スライダーの値表示 ---------- */
  NT.syncRange = function (el) {
    if (!el || el.type !== "range") return;
    const out = el.parentElement.querySelector("output");
    if (!out) return;
    const d = el.dataset.dec !== undefined ? parseInt(el.dataset.dec, 10) : (String(el.step).split(".")[1] || "").length;
    out.textContent = Number(el.value).toFixed(d) + (el.dataset.unit || "");
  };

  /* ---------- 小物 ---------- */
  NT.metric = function (label, value, delta, deltaCls) {
    return (
      '<div class="metric"><div class="m-label">' + label + '</div><div class="m-val">' + value + "</div>" +
      (delta !== undefined && delta !== null && delta !== "" ? '<div class="m-delta ' + (deltaCls || "") + '">' + delta + "</div>" : "") +
      "</div>"
    );
  };
  NT.alert = (type, html) => '<div class="alert ' + type + '">' + html + "</div>";

  /** 数値差分の矢印表示（Streamlit metric の delta 相当） */
  NT.delta = function (d, inverse, txt) {
    if (!isFinite(d) || d === 0) return { text: txt !== undefined ? txt : String(d), cls: "" };
    const good = inverse ? d < 0 : d > 0;
    return { text: (d > 0 ? "▲ " : "▼ ") + (txt !== undefined ? txt : String(Math.abs(d))), cls: good ? "up" : "down" };
  };

  /** タブ： <div class="tabs" data-tabs> <button data-tab="panelId"> */
  NT.initTabs = function (root) {
    (root || document).querySelectorAll("[data-tabs]").forEach((bar) => {
      const btns = Array.from(bar.querySelectorAll("button[data-tab]"));
      const show = (id) => {
        btns.forEach((b) => {
          const on = b.dataset.tab === id;
          b.classList.toggle("active", on);
          const p = NT.$(b.dataset.tab);
          if (p) p.hidden = !on;
        });
        window.dispatchEvent(new Event("resize"));
      };
      btns.forEach((b) => b.addEventListener("click", () => show(b.dataset.tab)));
      const first = btns.find((b) => b.classList.contains("active")) || btns[0];
      if (first) show(first.dataset.tab);
    });
  };

  /** 入力変更で再計算（同一タスク内の複数イベントはまとめて1回に） */
  NT.onInput = function (fn) {
    let pending = false;
    const run = () => {
      pending = false;
      fn();
    };
    const handler = (e) => {
      if (e && e.target) NT.syncRange(e.target);
      if (!pending) {
        pending = true;
        Promise.resolve().then(run);
      }
    };
    document.addEventListener("input", handler);
    document.addEventListener("change", handler);
    NT.recalc = handler;
  };

  /* ---------- 初期化 ---------- */
  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll('input[type="range"]').forEach(NT.syncRange);
    const side = document.querySelector(".side");
    const tg = document.querySelector(".side-toggle");
    if (side && tg) {
      tg.addEventListener("click", () => {
        side.classList.toggle("collapsed");
        tg.querySelector("span:last-child").textContent = side.classList.contains("collapsed") ? "▼ 開く" : "▲ 閉じる";
        window.dispatchEvent(new Event("resize"));
      });
    }
    NT.initTabs();
  });

  /* ---------- 「!」ヒント（PC: ホバー / スマホ: タップで開閉） ---------- */
  document.addEventListener("click", (e) => {
    const btn = e.target.closest(".tip-btn");
    if (!btn && e.target.closest(".tip-pop")) return; // ポップ内のクリックは閉じない
    const target = btn ? btn.parentElement : null;
    document.querySelectorAll(".tip").forEach((t) => {
      const open = t === target ? !t.classList.contains("open") : false;
      t.classList.toggle("open", open);
      const b = t.querySelector(".tip-btn");
      if (b) b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") document.querySelectorAll(".tip.open").forEach((t) => t.classList.remove("open"));
  });

  /* =========================================================
     軽量SVGチャート
     NT.chart(el, {
       height, series:[{x,y,name,color,width,dash,opacity,type:'line'|'points',size,symbol:'circle'|'x',legend,hover}],
       xLabel, yLabel, xRange, yRange, yZero, xTicks:[{v,t}], xFmt, yFmt, hoverX,
       vbands:[{x0,x1,color,opacity}], hbands:[{y0,y1,color,opacity,label}],
       hlines:[{y,color,label,dash,opacity}], legend:true, title
     })
     ========================================================= */
  const SVGNS = "http://www.w3.org/2000/svg";

  function niceStep(span, n) {
    const raw = span / Math.max(1, n);
    const mag = Math.pow(10, Math.floor(Math.log10(raw)));
    const r = raw / mag;
    const s = r >= 7.5 ? 10 : r >= 3.5 ? 5 : r >= 1.5 ? 2 : 1;
    return s * mag;
  }
  function ticks(min, max, n) {
    if (!(max > min)) return [min];
    const st = niceStep(max - min, n);
    const out = [];
    const start = Math.ceil(min / st - 1e-9) * st;
    for (let v = start; v <= max + st * 1e-6; v += st) out.push(Math.abs(v) < st * 1e-9 ? 0 : +v.toPrecision(12));
    return out;
  }
  function defaultFmt(v) {
    const a = Math.abs(v);
    if (a === 0) return "0";
    if (a >= 1000) return Math.round(v).toLocaleString("en-US");
    if (a >= 100) return v.toFixed(0);
    if (a >= 10) return +v.toFixed(1) + "";
    if (a >= 1) return +v.toFixed(2) + "";
    return +v.toPrecision(3) + "";
  }
  function el(tag, attrs, parent) {
    const e = document.createElementNS(SVGNS, tag);
    for (const k in attrs) if (attrs[k] !== undefined && attrs[k] !== null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function bisect(xs, x) {
    let lo = 0,
      hi = xs.length - 1;
    if (hi < 0) return -1;
    while (hi - lo > 1) {
      const m = (lo + hi) >> 1;
      if (xs[m] < x) lo = m;
      else hi = m;
    }
    return Math.abs(xs[lo] - x) <= Math.abs(xs[hi] - x) ? lo : hi;
  }
  /** 画素あたり min/max を残して間引く（急峻な透析中の低下を潰さない） */
  function decimate(xs, ys, x2px, maxPts) {
    const n = xs.length;
    if (n <= maxPts) return xs.map((x, i) => [x, ys[i]]);
    const out = [];
    let curPx = null,
      bucket = [];
    const flush = () => {
      if (!bucket.length) return;
      let mi = bucket[0],
        ma = bucket[0];
      for (const i of bucket) {
        if (ys[i] < ys[mi]) mi = i;
        if (ys[i] > ys[ma]) ma = i;
      }
      const idx = Array.from(new Set([bucket[0], mi, ma, bucket[bucket.length - 1]])).sort((a, b) => a - b);
      idx.forEach((i) => out.push([xs[i], ys[i]]));
      bucket = [];
    };
    for (let i = 0; i < n; i++) {
      const px = Math.round(x2px(xs[i]));
      if (px !== curPx) {
        flush();
        curPx = px;
      }
      bucket.push(i);
    }
    flush();
    return out;
  }

  NT.chart = function (container, opts) {
    container.classList.add("chart-wrap");
    container.__opts = opts;
    if (!container.__ro) {
      container.innerHTML = "";
      const title = document.createElement("div");
      title.className = "chart-title";
      const legend = document.createElement("div");
      legend.className = "chart-legend";
      const box = document.createElement("div");
      box.className = "chart";
      container.append(title, legend, box);
      container.__parts = { title, legend, box };
      let lastW = 0;
      container.__ro = new ResizeObserver(() => {
        const w = box.clientWidth;
        if (w && w !== lastW) {
          lastW = w;
          draw(container);
        }
      });
      container.__ro.observe(box);
    }
    draw(container);
  };

  function draw(container) {
    const opts = container.__opts;
    const { title, legend, box } = container.__parts;
    const W = box.clientWidth || 600;
    if (!box.clientWidth && container.offsetParent === null) return; // 非表示タブ内
    const H = opts.height || 380;
    const series = opts.series || [];
    const xFmt = opts.xFmt || defaultFmt;
    const yFmt = opts.yFmt || defaultFmt;
    title.textContent = opts.title || "";
    title.style.display = opts.title ? "" : "none";

    // ---- 範囲 ----
    let xmin = Infinity,
      xmax = -Infinity,
      ymin = Infinity,
      ymax = -Infinity;
    series.forEach((s) => {
      for (let i = 0; i < s.x.length; i++) {
        const x = s.x[i],
          y = s.y[i];
        if (!isFinite(x) || !isFinite(y)) continue;
        if (x < xmin) xmin = x;
        if (x > xmax) xmax = x;
        if (y < ymin) ymin = y;
        if (y > ymax) ymax = y;
      }
    });
    (opts.hlines || []).forEach((h) => {
      if (h.y < ymin) ymin = h.y;
      if (h.y > ymax) ymax = h.y;
    });
    (opts.hbands || []).forEach((h) => {
      if (h.inRange) {
        ymin = Math.min(ymin, h.y0);
        ymax = Math.max(ymax, h.y1);
      }
    });
    if (!isFinite(xmin)) {
      xmin = 0;
      xmax = 1;
    }
    if (!isFinite(ymin)) {
      ymin = 0;
      ymax = 1;
    }
    if (opts.xRange) [xmin, xmax] = opts.xRange;
    if (opts.yZero !== false && ymin > 0) ymin = 0;
    if (ymax === ymin) ymax = ymin + 1;
    if (!opts.yRange) ymax += (ymax - ymin) * 0.06;
    if (opts.yRange) [ymin, ymax] = opts.yRange;
    if (xmax === xmin) xmax = xmin + 1;

    const yt = ticks(ymin, ymax, Math.max(3, Math.round(H / 70)));
    const ylabW = Math.max(...yt.map((v) => yFmt(v).length)) * 7 + 10;
    const M = { l: Math.max(40, ylabW + (opts.yLabel ? 18 : 0)), r: 14, t: 12, b: opts.xLabel ? 46 : 30 };
    const pw = W - M.l - M.r,
      ph = H - M.t - M.b;
    const X = (x) => M.l + ((x - xmin) / (xmax - xmin)) * pw;
    const Y = (y) => M.t + (1 - (y - ymin) / (ymax - ymin)) * ph;

    box.innerHTML = "";
    const svg = el("svg", { viewBox: "0 0 " + W + " " + H, height: H, role: "img" }, box);
    const clipId = "clip" + Math.random().toString(36).slice(2, 8);
    const defs = el("defs", {}, svg);
    el("rect", { x: M.l, y: M.t, width: pw, height: ph }, el("clipPath", { id: clipId }, defs));

    // 背景バンド
    (opts.vbands || []).forEach((b) => {
      const x0 = Math.max(X(b.x0), M.l),
        x1 = Math.min(X(b.x1), M.l + pw);
      if (x1 > x0) el("rect", { x: x0, y: M.t, width: x1 - x0, height: ph, fill: b.color || "red", "fill-opacity": b.opacity ?? 0.1 }, svg);
    });
    (opts.hbands || []).forEach((b) => {
      const y0 = Math.max(Y(b.y1), M.t),
        y1 = Math.min(Y(b.y0), M.t + ph);
      if (y1 > y0) {
        el("rect", { x: M.l, y: y0, width: pw, height: y1 - y0, fill: b.color || "green", "fill-opacity": b.opacity ?? 0.1 }, svg);
        if (b.label) {
          const t = el("text", { x: M.l + 6, y: y0 + 13, "font-size": 11, fill: b.labelColor || "#166534" }, svg);
          t.textContent = b.label;
        }
      }
    });

    // グリッドと軸
    const g = el("g", { "font-size": 11, fill: "#64748b" }, svg);
    yt.forEach((v) => {
      const y = Y(v);
      if (y < M.t - 0.5 || y > M.t + ph + 0.5) return;
      el("line", { x1: M.l, x2: M.l + pw, y1: y, y2: y, stroke: "#e5e9f0" }, g);
      const t = el("text", { x: M.l - 6, y: y + 4, "text-anchor": "end" }, g);
      t.textContent = yFmt(v);
    });
    let xt;
    if (opts.xTicks) xt = opts.xTicks.filter((t) => t.v >= xmin - 1e-9 && t.v <= xmax + 1e-9);
    else xt = ticks(xmin, xmax, Math.max(3, Math.round(pw / 90))).map((v) => ({ v, t: xFmt(v) }));
    // ラベルが重なる場合は間引く
    const maxLab = Math.max(2, Math.floor(pw / (Math.max(...xt.map((t) => String(t.t).length), 1) * 6.5 + 12)));
    const every = Math.ceil(xt.length / maxLab);
    xt.forEach((t, i) => {
      const x = X(t.v);
      el("line", { x1: x, x2: x, y1: M.t, y2: M.t + ph, stroke: "#eef1f6" }, g);
      if (i % every === 0) {
        const tx = el("text", { x, y: M.t + ph + 16, "text-anchor": "middle" }, g);
        tx.textContent = t.t;
      }
    });
    el("line", { x1: M.l, x2: M.l + pw, y1: M.t + ph, y2: M.t + ph, stroke: "#94a3b8" }, g);
    el("line", { x1: M.l, x2: M.l, y1: M.t, y2: M.t + ph, stroke: "#94a3b8" }, g);
    if (opts.xLabel) {
      const t = el("text", { x: M.l + pw / 2, y: H - 6, "text-anchor": "middle", "font-size": 12, fill: "#334155" }, svg);
      t.textContent = opts.xLabel;
    }
    if (opts.yLabel) {
      const t = el("text", { x: 12, y: M.t + ph / 2, "text-anchor": "middle", "font-size": 12, fill: "#334155", transform: "rotate(-90 12 " + (M.t + ph / 2) + ")" }, svg);
      t.textContent = opts.yLabel;
    }

    // 水平線（閾値）
    (opts.hlines || []).forEach((h) => {
      const y = Y(h.y);
      if (y < M.t || y > M.t + ph) return;
      el("line", { x1: M.l, x2: M.l + pw, y1: y, y2: y, stroke: h.color || "red", "stroke-opacity": h.opacity ?? 0.35, "stroke-width": 1.5, "stroke-dasharray": h.dash }, svg);
      if (h.label) {
        const t = el("text", { x: M.l + 6, y: y - 4, "font-size": 11, "font-weight": 700, fill: h.color || "red", "fill-opacity": 0.85 }, svg);
        t.textContent = h.label;
      }
    });

    // 系列
    const plot = el("g", { "clip-path": "url(#" + clipId + ")" }, svg);
    series.forEach((s) => {
      if (s.type === "points") return;
      const pts = decimate(s.x, s.y, X, Math.max(200, pw * 4));
      let d = "",
        pen = false;
      for (const [x, y] of pts) {
        if (!isFinite(y)) {
          pen = false;
          continue;
        }
        d += (pen ? "L" : "M") + X(x).toFixed(1) + " " + Y(y).toFixed(1);
        pen = true;
      }
      el("path", { d, fill: "none", stroke: s.color, "stroke-width": s.width || 2, "stroke-dasharray": s.dash || null, "stroke-opacity": s.opacity ?? 1, "stroke-linejoin": "round" }, plot);
    });
    series.forEach((s) => {
      if (s.type !== "points") return;
      s.x.forEach((x, i) => {
        const px = X(x),
          py = Y(s.y[i]),
          r = (s.size || 10) / 2;
        if (s.symbol === "x") {
          el("path", { d: `M${px - r} ${py - r}L${px + r} ${py + r}M${px - r} ${py + r}L${px + r} ${py - r}`, stroke: s.color, "stroke-width": 3, "stroke-linecap": "round" }, svg);
        } else el("circle", { cx: px, cy: py, r, fill: s.color }, svg);
        if (s.label) {
          const t = el("text", { x: px, y: py - r - 6, "text-anchor": "middle", "font-size": 12, "font-weight": 700, fill: s.color }, svg);
          t.textContent = s.label;
        }
      });
    });

    // 凡例
    legend.innerHTML = "";
    const leg = series.filter((s) => s.name && s.legend !== false);
    legend.style.display = opts.legend === false || !leg.length ? "none" : "";
    leg.forEach((s) => {
      const sp = document.createElement("span");
      sp.innerHTML =
        s.type === "points"
          ? '<svg viewBox="0 0 26 10"><circle cx="13" cy="5" r="4" fill="' + s.color + '"/></svg>'
          : '<svg viewBox="0 0 26 10"><line x1="0" x2="26" y1="5" y2="5" stroke="' + s.color + '" stroke-width="3" ' + (s.dash ? 'stroke-dasharray="' + s.dash + '"' : "") + "/></svg>";
      sp.appendChild(document.createTextNode(s.name));
      legend.appendChild(sp);
    });

    // ホバー
    if (opts.hover === false) return;
    const tip = document.createElement("div");
    tip.className = "tip";
    box.appendChild(tip);
    const cross = el("line", { y1: M.t, y2: M.t + ph, stroke: "#64748b", "stroke-dasharray": "3 3", visibility: "hidden" }, svg);
    const dots = el("g", {}, svg);
    const hoverX = opts.hoverX || ((x) => xFmt(x));
    function move(ev) {
      const r = svg.getBoundingClientRect();
      const px = ((ev.clientX - r.left) / r.width) * W;
      if (px < M.l || px > M.l + pw) return leave();
      const xv = xmin + ((px - M.l) / pw) * (xmax - xmin);
      dots.innerHTML = "";
      let rows = "",
        snapX = null;
      series.forEach((s) => {
        if (s.hover === false || !s.x.length) return;
        const i = bisect(s.x, xv);
        if (i < 0) return;
        if (s.type === "points" && Math.abs(X(s.x[i]) - px) > 14) return;
        if (snapX === null || s.type !== "points") snapX = snapX === null ? s.x[i] : snapX;
        const y = s.y[i];
        if (!isFinite(y)) return;
        el("circle", { cx: X(s.x[i]), cy: Y(y), r: 4, fill: s.color, stroke: "#fff", "stroke-width": 1.5 }, dots);
        rows += '<div><span class="sw" style="background:' + s.color + '"></span>' + NT.esc(s.name || "") + (s.name ? ": " : "") + "<b>" + (s.hoverFmt ? s.hoverFmt(y) : yFmt(y)) + "</b></div>";
      });
      if (!rows) return leave();
      const cx = X(snapX ?? xv);
      cross.setAttribute("x1", cx);
      cross.setAttribute("x2", cx);
      cross.setAttribute("visibility", "visible");
      tip.innerHTML = "<div>" + NT.esc(hoverX(snapX ?? xv)) + "</div>" + rows;
      tip.style.display = "block";
      const scale = r.width / W;
      const tw = tip.offsetWidth;
      let left = cx * scale + 12;
      if (left + tw > r.width) left = cx * scale - tw - 12;
      tip.style.left = Math.max(0, left) + "px";
      tip.style.top = M.t * scale + 4 + "px";
    }
    function leave() {
      tip.style.display = "none";
      cross.setAttribute("visibility", "hidden");
      dots.innerHTML = "";
    }
    svg.addEventListener("pointermove", move);
    svg.addEventListener("pointerdown", move);
    svg.addEventListener("pointerleave", leave);
  }
})();
