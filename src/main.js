/* Starlightz Adobes — interactions */
(function () {
  "use strict";
  var WA = "919960007326";
  var doc = document, root = doc.documentElement, body = doc.body;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Header: scroll state + progress bar */
  var header = doc.querySelector(".site-header"), bar = doc.querySelector(".progress");
  var ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      var y = window.scrollY, h = root.scrollHeight - window.innerHeight;
      if (header) header.classList.toggle("scrolled", y > 8);
      if (bar) bar.style.transform = "scaleX(" + (h > 0 ? Math.min(y / h, 1) : 0) + ")";
      ticking = false;
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* Mobile menu */
  var btn = doc.querySelector(".menu-btn");
  function setMenu(open) {
    body.classList.toggle("menu-open", open);
    if (btn) { btn.setAttribute("aria-expanded", open); btn.setAttribute("aria-label", open ? "Close menu" : "Open menu"); }
  }
  if (btn) {
    btn.addEventListener("click", function () { setMenu(!body.classList.contains("menu-open")); });
    doc.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
    window.matchMedia("(min-width:1000px)").addEventListener("change", function (m) { if (m.matches) setMenu(false); });
  }

  /* Page transitions */
  doc.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var u = a.getAttribute("href");
    if (!u || u.charAt(0) === "#" || a.target === "_blank" || /^(tel:|mailto:|https?:|javascript:)/i.test(u) || reduce) return;
    e.preventDefault(); setMenu(false); body.classList.add("leaving");
    setTimeout(function () { location.href = a.href; }, 240);
  });
  window.addEventListener("pageshow", function () { body.classList.remove("leaving"); });

  /* Reveal on scroll */
  var items = [].slice.call(doc.querySelectorAll(".rv"));
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: .12, rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else items.forEach(function (el) { el.classList.add("in"); });

  /* Counters */
  var counters = doc.querySelectorAll("[data-count]");
  function run(el) {
    var end = parseFloat(el.dataset.count), suf = el.dataset.suffix || "", t0 = null, dur = 1600;
    if (reduce) { el.textContent = end + suf; return; }
    (function step(t) {
      if (!t0) t0 = t; var p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(end * e) + suf; if (p < 1) requestAnimationFrame(step);
    })(performance.now());
  }
  if ("IntersectionObserver" in window) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { run(en.target); co.unobserve(en.target); } });
    }, { threshold: .6 });
    counters.forEach(function (c) { co.observe(c); });
  } else counters.forEach(function (c) { c.textContent = c.dataset.count + (c.dataset.suffix || ""); });

  /* Hero parallax (light) */
  var hbg = doc.querySelector(".hero-bg");
  if (hbg && !reduce) window.addEventListener("scroll", function () {
    if (window.scrollY < 900) hbg.style.translate = "0 " + (window.scrollY * .12) + "px";
  }, { passive: true });

  /* FAQ */
  doc.querySelectorAll(".faq-item").forEach(function (it) {
    var q = it.querySelector(".faq-q");
    q.addEventListener("click", function () {
      var open = !it.classList.contains("open");
      it.parentNode.querySelectorAll(".faq-item.open").forEach(function (o) { o.classList.remove("open"); o.querySelector(".faq-q").setAttribute("aria-expanded", "false"); });
      it.classList.toggle("open", open); q.setAttribute("aria-expanded", open);
    });
  });

  /* Project filter */
  var chips = doc.querySelectorAll(".chip[data-filter]");
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c); });
      var f = c.dataset.filter;
      doc.querySelectorAll(".proj-item").forEach(function (p) {
        var show = f === "all" || p.dataset.type === f;
        p.classList.toggle("hide", !show);
        if (show) { p.classList.add("in"); }
      });
      var n = doc.querySelectorAll(".proj-item:not(.hide)").length, e = doc.getElementById("empty");
      if (e) e.hidden = n > 0;
    });
  });

  /* EMI calculator */
  var calc = doc.getElementById("emi");
  if (calc) {
    var fmt = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
    var $ = function (id) { return doc.getElementById(id); };
    var upd = function () {
      var P = +$("amt").value * 100000, r = +$("rate").value / 12 / 100, n = +$("yrs").value * 12;
      var emi = r === 0 ? P / n : P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1);
      var total = emi * n, interest = total - P;
      $("amt-o").textContent = "₹" + $("amt").value + " Lakh";
      $("rate-o").textContent = $("rate").value + "%";
      $("yrs-o").textContent = $("yrs").value + " years";
      $("emi-v").textContent = fmt(emi); $("int-v").textContent = fmt(interest); $("tot-v").textContent = fmt(total);
      $("donut").style.setProperty("--p", (P / total * 100).toFixed(1));
    };
    calc.addEventListener("input", upd); upd();
  }

  /* WhatsApp enquiry form */
  var form = doc.getElementById("wa-form");
  if (form) form.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = new FormData(form), name = (d.get("name") || "").toString().trim(), ph = (d.get("phone") || "").toString().trim();
    var err = doc.getElementById("form-err");
    if (name.length < 2 || ph.replace(/\D/g, "").length < 10) {
      err.textContent = "Please enter your name and a valid 10-digit phone number."; err.hidden = false; return;
    }
    err.hidden = true;
    var msg = "Hello Starlightz Adobes,\nName: " + name + "\nPhone: " + ph +
      "\nLooking for: " + (d.get("type") || "-") + "\nBudget: " + (d.get("budget") || "-") +
      "\nMessage: " + ((d.get("message") || "").toString().trim() || "-");
    window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(msg), "_blank", "noopener");
  });
})();
