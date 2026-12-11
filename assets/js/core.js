/* Rupify core: formatting, theme, nav, inputs, charts, share/print. No dependencies. */
(function () {
  "use strict";
  var R = (window.Rupify = window.Rupify || {});
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------- formatting ---------------- */
  var inrFmt = new Intl.NumberFormat("en-IN", { maximumFractionDigits: 0 });
  var dec = function (d) { return new Intl.NumberFormat("en-IN", { minimumFractionDigits: d, maximumFractionDigits: d }); };
  R.fmt = {
    inr: function (n) { n = Math.round(n || 0); return (n < 0 ? "−₹" : "₹") + inrFmt.format(Math.abs(n)); },
    num: function (n) { return inrFmt.format(Math.round(n || 0)); },
    pct: function (n, d) { return dec(d == null ? 2 : d).format(n) + "%"; },
    short: function (n) {
      var a = Math.abs(n), s = n < 0 ? "−₹" : "₹";
      if (a >= 1e7) return s + trim(a / 1e7) + " Cr";
      if (a >= 1e5) return s + trim(a / 1e5) + " L";
      if (a >= 1e3) return s + trim(a / 1e3) + "K";
      return s + Math.round(a);
    },
    lakhCrore: function (n) {
      var a = Math.abs(n);
      if (a >= 1e7) return trim(a / 1e7) + (a >= 2e7 ? " crore" : " crore");
      if (a >= 1e5) return trim(a / 1e5) + " lakh";
      return inrFmt.format(Math.round(a));
    },
    years: function (m) {
      var y = Math.floor(m / 12), mo = Math.round(m % 12);
      if (mo === 12) { y++; mo = 0; }
      var p = [];
      if (y) p.push(y + (y === 1 ? " year" : " years"));
      if (mo) p.push(mo + (mo === 1 ? " month" : " months"));
      return p.join(" ") || "0 months";
    },
    words: words
  };
  function trim(x) { return (x >= 100 ? x.toFixed(0) : x >= 10 ? x.toFixed(1) : x.toFixed(2)).replace(/\.?0+$/, ""); }

  var ONES = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"];
  var TENS = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"];
  function two(n) { return n < 20 ? ONES[n] : TENS[Math.floor(n / 10)] + (n % 10 ? "-" + ONES[n % 10] : ""); }
  function three(n) { var h = Math.floor(n / 100), r = n % 100; return (h ? ONES[h] + " Hundred" + (r ? " " : "") : "") + (r ? two(r) : ""); }
  /* Indian numbering: crore, lakh, thousand, hundred */
  function words(n) {
    n = Math.round(Math.abs(n || 0));
    if (n === 0) return "Zero";
    var out = [], cr = Math.floor(n / 1e7);
    n %= 1e7;
    if (cr) out.push((cr >= 1000 ? words(cr) : cr >= 100 ? three(cr) : two(cr)) + " Crore");
    var l = Math.floor(n / 1e5); n %= 1e5;
    if (l) out.push(two(l) + " Lakh");
    var t = Math.floor(n / 1e3); n %= 1e3;
    if (t) out.push(two(t) + " Thousand");
    if (n) out.push(three(n));
    return out.join(" ");
  }

  /* ---------------- storage (safe) ---------------- */
  R.store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  /* ---------------- theme & nav ---------------- */
  function initChrome() {
    var t = document.querySelector(".theme-toggle");
    if (t) t.addEventListener("click", function () {
      var dark = document.documentElement.getAttribute("data-theme") !== "dark";
      document.documentElement.setAttribute("data-theme", dark ? "dark" : "light");
      R.store.set("rupify-theme", dark ? "dark" : "light");
      t.setAttribute("aria-pressed", String(dark));
      document.dispatchEvent(new Event("rupify:theme"));
    });
    var mb = document.querySelector(".menu-btn");
    if (mb) mb.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      mb.setAttribute("aria-expanded", String(open));
    });
    document.querySelectorAll(".has-menu").forEach(function (m) {
      var b = m.querySelector(".menu-btn-cal");
      b.addEventListener("click", function (e) {
        e.stopPropagation();
        var open = m.classList.toggle("open");
        b.setAttribute("aria-expanded", String(open));
      });
    });
    document.addEventListener("click", function (e) {
      document.querySelectorAll(".has-menu.open").forEach(function (m) { if (!m.contains(e.target)) { m.classList.remove("open"); m.querySelector(".menu-btn-cal").setAttribute("aria-expanded", "false"); } });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") document.querySelectorAll(".has-menu.open").forEach(function (m) { m.classList.remove("open"); });
    });
    var y = document.getElementById("year");
    if (y) y.textContent = new Date().getFullYear();
  }

  /* ---------------- toast ---------------- */
  var toastEl, toastTimer;
  R.toast = function (msg) {
    if (!toastEl) { toastEl = document.createElement("div"); toastEl.className = "toast"; toastEl.setAttribute("role", "status"); document.body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { toastEl.classList.remove("show"); }, 2200);
  };

  /* ---------------- inputs ---------------- */
  /* Field markup is generated by the build: .field[data-key][data-min][data-max][data-step][data-scale] with .num input + range */
  function parseNum(s) { var v = parseFloat(String(s).replace(/[^0-9.\-]/g, "")); return isNaN(v) ? null : v; }
  function decimalsOf(step) { var s = String(step); return s.indexOf(".") >= 0 ? s.split(".")[1].length : 0; }

  R.bindFields = function (root, onChange) {
    var fields = {}, params = new URLSearchParams(location.search);
    root.querySelectorAll(".field[data-key]").forEach(function (f) {
      var key = f.dataset.key, kind = f.dataset.kind || "num";
      var api = { el: f, key: key };
      if (kind === "num") {
        var min = +f.dataset.min, max = +f.dataset.max, step = +f.dataset.step, money = f.dataset.money === "1", log = f.dataset.scale === "log";
        var input = f.querySelector(".num input"), range = f.querySelector("input[type=range]"), hint = f.querySelector(".hint");
        var d = decimalsOf(step), value = +f.dataset.default, k = min > 0 ? 0 : Math.max(step, 1) * 20;
        var fromURL = params.has(key) ? parseNum(params.get(key)) : null;
        if (fromURL !== null) value = fromURL;
        var toSlider = function (v) {
          v = Math.min(max, Math.max(min, v));
          if (!log) return v;
          return Math.round(1000 * (Math.log(v + k) - Math.log(min + k)) / (Math.log(max + k) - Math.log(min + k)));
        };
        var fromSlider = function (s) {
          if (!log) return +s;
          if (+s <= 0) return min;
          var v = Math.exp(Math.log(min + k) + (s / 1000) * (Math.log(max + k) - Math.log(min + k))) - k;
          var mag = Math.pow(10, Math.max(0, Math.floor(Math.log10(v)) - 1));
          return Math.max(min, Math.round(v / Math.max(step, mag)) * Math.max(step, mag));
        };
        if (log) { range.min = 0; range.max = 1000; range.step = 1; }
        else { range.min = min; range.max = max; range.step = step; }
        var show = function (v) { input.value = money ? inrFmt.format(v) : dec(d).format(v).replace(/,/g, ""); };
        var paint = function () {
          var p = ((range.value - range.min) / (range.max - range.min)) * 100;
          range.style.setProperty("--p", p + "%");
        };
        var hintText = function (v, err) {
          if (!hint) return;
          if (err) { hint.textContent = err; hint.style.color = "var(--coral)"; return; }
          hint.style.color = "";
          hint.textContent = money && v >= 1e5 ? "₹" + R.fmt.lakhCrore(v) : (f.dataset.hint || "");
        };
        api.get = function () { return value; };
        api.set = function (v, silent) { value = v; show(v); range.value = toSlider(v); paint(); hintText(v); if (!silent) onChange(); };
        api.setBounds = function (a, b) { min = a; max = b; f.dataset.min = a; f.dataset.max = b; if (!log) { range.min = a; range.max = b; } api.set(Math.min(b, Math.max(a, value)), true); };
        range.addEventListener("input", function () { value = fromSlider(range.value); show(value); paint(); hintText(value); onChange(); });
        input.addEventListener("input", function () {
          var v = parseNum(input.value);
          if (v === null) return;
          if (v < min || v > max) { hintText(v, "Enter a value between " + (money ? R.fmt.inr(min) : min) + " and " + (money ? R.fmt.inr(max) : max)); return; }
          value = v; range.value = toSlider(v); paint(); hintText(v); onChange();
        });
        input.addEventListener("blur", function () { var v = parseNum(input.value); if (v === null || v < min || v > max) v = Math.min(max, Math.max(min, v === null ? value : v)); api.set(v); });
        input.addEventListener("focus", function () { input.value = String(value); input.select(); });
        api.set(value, true);
      } else if (kind === "seg") {
        var btns = f.querySelectorAll(".seg button");
        var cur = params.get(key) || f.dataset.default;
        api.get = function () { return cur; };
        api.set = function (v, silent) {
          cur = v;
          btns.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.v === v)); });
          if (!silent) onChange();
        };
        btns.forEach(function (b) { b.addEventListener("click", function () { api.set(b.dataset.v); }); });
        api.set(cur, true);
      } else if (kind === "select") {
        var sel = f.querySelector("select");
        if (params.has(key)) sel.value = params.get(key);
        api.get = function () { return sel.value; };
        api.set = function (v, silent) { sel.value = v; if (!silent) onChange(); };
        sel.addEventListener("change", onChange);
      } else if (kind === "check") {
        var cb = f.querySelector("input[type=checkbox]");
        if (params.has(key)) cb.checked = params.get(key) === "1";
        api.get = function () { return cb.checked; };
        api.set = function (v, silent) { cb.checked = !!v; if (!silent) onChange(); };
        cb.addEventListener("change", onChange);
      }
      fields[key] = api;
    });
    return fields;
  };
  R.values = function (fields) { var o = {}; for (var k in fields) o[k] = fields[k].get(); return o; };
  R.urlFor = function (fields) {
    var p = new URLSearchParams();
    for (var k in fields) { var v = fields[k].get(); p.set(k, typeof v === "boolean" ? (v ? "1" : "0") : v); }
    return location.origin + location.pathname + "?" + p.toString();
  };

  /* ---------------- count-up ---------------- */
  R.countTo = function (el, to, fmt) {
    var from = +(el.dataset.v || 0);
    el.dataset.v = to;
    if (reduceMotion || !isFinite(from) || Math.abs(to - from) < 1) { el.textContent = fmt(to); return; }
    cancelAnimationFrame(+el.dataset.raf || 0);
    var t0 = performance.now(), dur = 380;
    var step = function (t) {
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = fmt(from + (to - from) * e);
      if (k < 1) el.dataset.raf = requestAnimationFrame(step);
    };
    el.dataset.raf = requestAnimationFrame(step);
  };

  /* ---------------- donut ---------------- */
  R.donut = function (svg, parts) {
    var total = parts.reduce(function (s, p) { return s + Math.max(0, p.v); }, 0) || 1;
    var C = 2 * Math.PI * 52, off = 0;
    if (!svg.dataset.init) {
      svg.setAttribute("viewBox", "0 0 140 140");
      svg.innerHTML = '<circle cx="70" cy="70" r="52" fill="none" stroke="var(--surface-2)" stroke-width="20"/>' +
        parts.map(function (p) { return '<circle class="seg-' + p.cls + '" cx="70" cy="70" r="52" fill="none" stroke="var(--' + (p.cls === "mari" ? "marigold" : p.cls) + ')" stroke-width="20" transform="rotate(-90 70 70)" stroke-dasharray="0 ' + C + '"/>'; }).join("");
      svg.dataset.init = "1";
    }
    var circles = svg.querySelectorAll("circle[class^=seg-]");
    parts.forEach(function (p, i) {
      var len = (Math.max(0, p.v) / total) * C;
      var c = circles[i];
      if (!c) return;
      c.setAttribute("stroke-dasharray", Math.max(0, len - (len > 2 ? 1.5 : 0)) + " " + C);
      c.setAttribute("stroke-dashoffset", String(-off));
      off += len;
    });
  };

  /* ---------------- charts ---------------- */
  function nice(max) {
    if (max <= 0) return { step: 1, top: 4 };
    var raw = max / 4, mag = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / mag;
    var s = n <= 1 ? 1 : n <= 2 ? 2 : n <= 2.5 ? 2.5 : n <= 5 ? 5 : 10;
    var step = s * mag;
    return { step: step, top: Math.ceil(max / step) * step };
  }
  var PL = 62, PR = 12, PT = 14, PB = 34;

  /* spec: {kind:'area'|'bars'|'lines', labels:[], series:[{name, cls, values:[]}], tip:(i)=>html } */
  R.chart = function (wrap, spec) {
    var svgNS = "http://www.w3.org/2000/svg";
    var W = Math.max(300, Math.round(wrap.clientWidth || 720)), H = W < 560 ? 230 : 300;
    wrap._spec = spec;
    if (!wrap._ro && window.ResizeObserver) {
      var lastW = W, tm;
      wrap._ro = new ResizeObserver(function () { clearTimeout(tm); tm = setTimeout(function () { var w = Math.round(wrap.clientWidth); if (Math.abs(w - lastW) > 8) { lastW = w; R.chart(wrap, wrap._spec); } }, 120); });
      wrap._ro.observe(wrap);
    }
    var first = !wrap.dataset.drawn;
    wrap.dataset.drawn = "1";
    var n = spec.labels.length;
    var max = 0;
    if (spec.kind === "bars" && spec.stacked) spec.labels.forEach(function (_, i) { var s = 0; spec.series.forEach(function (se) { s += se.values[i] || 0; }); max = Math.max(max, s); });
    else spec.series.forEach(function (se) { se.values.forEach(function (v) { max = Math.max(max, v); }); });
    var ny = nice(max), iw = W - PL - PR, ih = H - PT - PB;
    var x = function (i) { return spec.kind === "bars" ? PL + (i + 0.5) * (iw / n) : PL + (n === 1 ? iw / 2 : (i * iw) / (n - 1)); };
    var y = function (v) { return PT + ih - (v / ny.top) * ih; };
    var h = '<svg class="chart" width="' + W + '" height="' + H + '" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + (spec.aria || "Chart") + '"><g class="grid">';
    for (var t = 0; t <= ny.top + 1e-9; t += ny.step) {
      h += '<line x1="' + PL + '" x2="' + (W - PR) + '" y1="' + y(t) + '" y2="' + y(t) + '"/><text x="' + (PL - 8) + '" y="' + (y(t) + 4) + '" text-anchor="end">' + (spec.yfmt ? spec.yfmt(t) : R.fmt.short(t)) + "</text>";
    }
    h += "</g>";
    var every = Math.max(1, Math.ceil(n / Math.max(4, Math.floor(W / 70))));
    spec.labels.forEach(function (l, i) { if (i % every === 0 || i === n - 1) h += '<text x="' + x(i) + '" y="' + (H - 10) + '" text-anchor="middle">' + l + "</text>"; });
    if (spec.kind === "area" || spec.kind === "lines") {
      spec.series.forEach(function (se) {
        var pts = se.values.map(function (v, i) { return x(i).toFixed(1) + "," + y(v).toFixed(1); });
        if (spec.kind === "area") h += '<path class="area-' + se.cls + '" d="M' + x(0) + "," + y(0) + " L" + pts.join(" L") + " L" + x(n - 1) + "," + y(0) + ' Z"/>';
        h += '<path class="line-' + se.cls + (first ? " draw" : "") + '" d="M' + pts.join(" L") + '"/>';
      });
    } else if (spec.kind === "bars") {
      var bw = Math.max(3, Math.min(n <= 4 ? 96 : 34, (iw / n) * 0.62));
      spec.labels.forEach(function (_, i) {
        var base = 0;
        spec.series.forEach(function (se) {
          var v = se.values[i] || 0;
          h += '<rect class="bar-' + se.cls + '" x="' + (x(i) - bw / 2).toFixed(1) + '" y="' + y(base + v).toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + Math.max(0, y(base) - y(base + v)).toFixed(1) + '" rx="2"/>';
          base += v;
        });
      });
    }
    h += '<line class="hover-line" x1="0" x2="0" y1="' + PT + '" y2="' + (PT + ih) + '" style="display:none"/></svg><div class="tip"></div>';
    wrap.innerHTML = h;
    var svg = wrap.querySelector("svg"), tip = wrap.querySelector(".tip"), hl = svg.querySelector(".hover-line");
    if (first) svg.querySelectorAll(".draw").forEach(function (p) { var L = p.getTotalLength(); p.style.setProperty("--len", L); });
    var move = function (ev) {
      var r = svg.getBoundingClientRect(), cx = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - r.left) * (W / r.width);
      var i = spec.kind === "bars" ? Math.floor((cx - PL) / (iw / n)) : Math.round(((cx - PL) / iw) * (n - 1));
      i = Math.max(0, Math.min(n - 1, i));
      hl.setAttribute("x1", x(i)); hl.setAttribute("x2", x(i)); hl.style.display = "";
      tip.innerHTML = spec.tip(i);
      tip.classList.add("on");
      var px = (x(i) / W) * r.width, tw = tip.offsetWidth;
      tip.style.left = Math.min(r.width - tw, Math.max(0, px - tw / 2)) + "px";
      tip.style.top = "0px";
    };
    var leave = function () { tip.classList.remove("on"); hl.style.display = "none"; };
    svg.addEventListener("mousemove", move);
    svg.addEventListener("touchstart", move, { passive: true });
    svg.addEventListener("touchmove", move, { passive: true });
    svg.addEventListener("mouseleave", leave);
    svg.addEventListener("touchend", function () { setTimeout(leave, 1500); });
  };

  /* ---------------- tables ---------------- */
  /* rows: [{cells:[], sub:[[...],...]}] */
  R.table = function (wrap, head, rows) {
    var h = '<table class="data"><thead><tr>' + head.map(function (c) { return "<th scope=col>" + c + "</th>"; }).join("") + "</tr></thead><tbody>";
    rows.forEach(function (r, i) {
      var exp = r.sub && r.sub.length;
      h += "<tr" + (exp ? ' class="exp" data-i="' + i + '" tabindex="0" aria-expanded="false"' : "") + ">" + r.cells.map(function (c) { return "<td>" + c + "</td>"; }).join("") + "</tr>";
      if (exp) r.sub.forEach(function (s) { h += '<tr class="sub" data-p="' + i + '" hidden>' + s.map(function (c) { return "<td>" + c + "</td>"; }).join("") + "</tr>"; });
    });
    h += "</tbody></table>";
    wrap.innerHTML = h;
    wrap.querySelectorAll("tr.exp").forEach(function (tr) {
      var toggle = function () {
        var open = !tr.classList.contains("open");
        tr.classList.toggle("open", open); tr.setAttribute("aria-expanded", String(open));
        wrap.querySelectorAll('tr.sub[data-p="' + tr.dataset.i + '"]').forEach(function (s) { s.hidden = !open; });
      };
      tr.addEventListener("click", toggle);
      tr.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } });
    });
  };

  /* ---------------- calculator runner ---------------- */
  /* page: <main data-calc="sip"> ; R.calcs.sip = { compute(v, fields) -> result } */
  R.calcs = R.calcs || {};
  R.run = function () {
    var main = document.querySelector("[data-calc]");
    if (!main) return;
    var calc = R.calcs[main.dataset.calc];
    if (!calc) return;
    var $ = function (s) { return main.querySelector(s); };
    var fields, pending = false, touched = false;
    var update = function () {
      if (pending) return;
      pending = true;
      requestAnimationFrame(function () {
        pending = false;
        var v = R.values(fields);
        if (main.dataset.opts) { var o = JSON.parse(main.dataset.opts); for (var k in o) v[k] = o[k]; }
        if (calc.prepare) calc.prepare(v, fields);
        var res = calc.compute(v, fields);
        render(res);
        if (touched && !main.classList.contains("mini")) { try { history.replaceState(null, "", R.urlFor(fields).replace(location.origin, "")); } catch (e) {} }
        touched = true;
      });
    };
    var render = function (r) {
      var bigFmt = r.bigFmt || R.fmt.inr; // a calculator can show a rate instead of rupees
      var big = $("#big"); R.countTo(big, r.big, bigFmt);
      if (r.bigLabel) $("#big-label").textContent = r.bigLabel;
      var wd = $("#words"); wd.textContent = r.words != null ? r.words : words(r.big); wd.classList.toggle("plain", r.words != null);
      $("#stats").innerHTML = r.stats.map(function (s) { return '<div class="stat"><div class="k">' + (s.dot ? '<i class="dot ' + s.dot + '"></i>' : "") + s.k + '</div><div class="v">' + s.v + "</div></div>"; }).join("");
      if (r.donut) R.donut($("#donut"), r.donut);
      $("#insight").innerHTML = r.insight || "";
      if (r.chart) { R.chart($("#chart"), r.chart); var lg = $("#legend"); if (lg) lg.innerHTML = r.chart.series.map(function (s) { return '<span><i class="dot ' + s.cls + '"></i>' + s.name + "</span>"; }).join(""); }
      if (r.table) R.table($("#table"), r.table.head, r.table.rows);
      var mb = $("#mbar-v");
      if (mb) { mb.textContent = bigFmt(r.big); $("#mbar-label").textContent = r.bigLabel || ""; }
      var ps = $("#print-summary");
      if (ps) ps.innerHTML = "<p><b>" + document.title.split("|")[0] + "</b> — report generated on " + new Date().toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" }) + " at " + location.host + "</p>";
      R.last = r;
    };
    fields = R.bindFields(main, update);
    if (calc.init) calc.init(fields);
    update();
    document.addEventListener("rupify:theme", update);

    var mbar = $("#mbar"), resEl = $(".result"), inEl = $(".inputs");
    if (mbar && resEl && window.IntersectionObserver) {
      var resVis = true, inVis = false;
      var sync = function () { mbar.classList.toggle("on", inVis && !resVis); };
      new IntersectionObserver(function (es) { resVis = es[0].isIntersecting; sync(); }, { threshold: 0.25 }).observe(resEl);
      new IntersectionObserver(function (es) { inVis = es[0].isIntersecting; sync(); }).observe(inEl);
      mbar.addEventListener("click", function () { resEl.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" }); });
    }
    var share = $("[data-act=share]"), pdf = $("[data-act=pdf]"), reset = $("[data-act=reset]");
    if (share) share.addEventListener("click", function () {
      var url = R.urlFor(fields), text = (R.last && R.last.shareText) || document.title;
      if (navigator.share) navigator.share({ title: document.title, text: text, url: url }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { R.toast("Link copied. Anyone who opens it sees these numbers."); });
      else { prompt("Copy this link", url); }
    });
    if (pdf) pdf.addEventListener("click", function () { window.print(); });
    if (reset) reset.addEventListener("click", function () {
      main.querySelectorAll(".field[data-key]").forEach(function (f) {
        var a = fields[f.dataset.key], d = f.dataset.default;
        if (f.dataset.kind === "check") a.set(d === "1", true); else a.set(f.dataset.kind === "num" || !f.dataset.kind ? +d : d, true);
      });
      update(); R.toast("Values reset");
    });
  };

  /* ---------------- ads & affiliates (filled from assets/js/config.js) ---------------- */
  function initMonetisation() {
    var cfg = window.RUPIFY_CONFIG || {};
    var dev = /^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname) || /[?&]slots=1/.test(location.search);
    document.querySelectorAll(".ad-slot").forEach(function (s) {
      var id = cfg.adsenseClient && cfg.adSlots && cfg.adSlots[s.dataset.ad];
      if (id) {
        s.classList.add("filled"); s.textContent = "";
        var ins = document.createElement("ins");
        ins.className = "adsbygoogle"; ins.style.display = "block";
        ins.setAttribute("data-ad-client", cfg.adsenseClient);
        ins.setAttribute("data-ad-slot", id);
        ins.setAttribute("data-ad-format", "auto");
        ins.setAttribute("data-full-width-responsive", "true");
        s.appendChild(ins);
        try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
      } else if (!dev) { s.style.display = "none"; }
      else { s.textContent = "Ad slot: " + s.dataset.ad; }
    });
    document.querySelectorAll("[data-affiliate]").forEach(function (box) {
      var a = cfg.affiliates && cfg.affiliates[box.dataset.affiliate];
      if (a && a.url) {
        box.hidden = false;
        var link = box.querySelector("a");
        link.href = a.url;
        if (a.label) link.textContent = a.label;
        if (a.text) box.querySelector("p").textContent = a.text;
      } else if (dev) { box.hidden = false; }
    });
  }


  /* ---------- contact form: send in the background, show the result ---------- */
  function initContactForm() {
    var f = document.getElementById("contact-form");
    if (!f) return;
    var status = document.getElementById("form-status"), btn = f.querySelector("button[type=submit]");
    if (/[?&]sent=1/.test(location.search)) { status.textContent = "Thanks, your message has been sent. We'll reply soon."; status.className = "form-status ok"; }
    if (!window.fetch || !/formsubmit\.co\//.test(f.action)) return;
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (f._honey && f._honey.value) return;
      var data = {};
      new FormData(f).forEach(function (v, k) { if (k !== "_next") data[k] = v; });
      var email = f.action.split("/").pop();
      // Show success at once; the request carries on in the background (keepalive survives leaving the page).
      f.reset();
      status.textContent = "Thanks, your message has been sent. We'll reply soon.";
      status.className = "form-status ok";
      btn.disabled = true;
      setTimeout(function () { btn.disabled = false; }, 3000);
      // Form-encoded body + Accept header = a "simple" request with no CORS preflight, so it goes out
      // in one step and keepalive lets it finish even if the tab is closed straight away.
      fetch(f.action.replace("formsubmit.co/", "formsubmit.co/ajax/"), {
        method: "POST", keepalive: true, mode: "cors",
        headers: { Accept: "application/json" }, body: new URLSearchParams(data)
      }).then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json().then(function (j) { if (String(j.success) !== "true") throw new Error(j.message || "failed"); });
      }).catch(function () {
        ["name", "email", "message"].forEach(function (k) { if (f[k] && !f[k].value) f[k].value = data[k] || ""; }); // give the visitor their text back
        status.innerHTML = "Sorry, your message couldn't be sent. Please email us at <a href=\"mailto:" + email + "\">" + email + "</a>.";
        status.className = "form-status err";
      });
    });
  }

  /* ---------------- cookie consent (Google consent mode) ---------------- */
  // The page head sets every Google storage type to "denied" unless the visitor
  // accepted earlier. Here we ask once and send the update.
  function initConsent() {
    if (typeof window.gtag !== "function") return;
    var box;
    function choose(yes) {
      R.store.set("rupify-consent", yes ? "yes" : "no");
      var v = yes ? "granted" : "denied";
      window.gtag("consent", "update", { analytics_storage: v, ad_storage: v, ad_user_data: v, ad_personalization: v });
      if (box) { box.remove(); box = null; }
    }
    function show() {
      if (box) return;
      var link = document.querySelector('a[href$="privacy-policy/"]');
      var href = link ? link.getAttribute("href") : "/privacy-policy/";
      box = document.createElement("div");
      box.className = "consent";
      box.setAttribute("role", "dialog");
      box.setAttribute("aria-label", "Cookie choice");
      box.innerHTML = '<p>We\'d like to use cookies to count visits and see which calculators help people. Your calculator inputs never leave your browser. <a href="' + href + '">Privacy policy</a></p>' +
        '<div class="consent-btns"><button type="button" class="btn btn-ghost btn-sm" data-c="no">Decline</button><button type="button" class="btn btn-primary btn-sm" data-c="yes">Accept</button></div>';
      box.addEventListener("click", function (ev) {
        var c = ev.target.getAttribute && ev.target.getAttribute("data-c");
        if (c) choose(c === "yes");
      });
      document.body.appendChild(box);
    }
    if (!R.store.get("rupify-consent")) show();
    document.querySelectorAll("[data-cookie-settings]").forEach(function (b) { b.addEventListener("click", show); });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initConsent();
    initContactForm();
    initChrome();
    initMonetisation();
    R.run();
  });
})();
