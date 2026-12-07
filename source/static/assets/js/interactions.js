(function () {
  "use strict";
  /* accordions */
  document.querySelectorAll("[data-acc]").forEach(function (button) {
    var panel = document.getElementById(button.getAttribute("aria-controls"));
    function set(open) { button.setAttribute("aria-expanded", String(open)); panel.hidden = !open; }
    set(button.hasAttribute("data-open"));
    button.addEventListener("click", function () { set(panel.hidden); });
  });
  /* product tabs: all panels are in the HTML, so the content exists without JavaScript */
  var list = document.querySelector("[data-tabs]");
  if (list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll("[role=tab]"));
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
    var select = function (i, focus) {
      tabs.forEach(function (t, j) { t.setAttribute("aria-selected", String(i === j)); t.tabIndex = i === j ? 0 : -1; });
      panels.forEach(function (p, j) { p.hidden = i !== j; p.classList.toggle("show", i === j); });
      if (focus) tabs[i].focus();
    };
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(i); });
      t.addEventListener("keydown", function (e) {
        var n = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (n === undefined) return; e.preventDefault(); select((n + tabs.length) % tabs.length, true);
      });
    });
    var hash = location.hash.replace("#", ""), start = tabs.findIndex(function (t) { return t.dataset.slug === hash; });
    select(start > -1 ? start : 0);
  }
  var still = window.matchMedia("(prefers-reduced-motion:reduce)").matches;
  if (still || !("IntersectionObserver" in window)) return;
  /* principles light up one after another, once */
  var tint = document.querySelector(".tint");
  if (tint) {
    var items = tint.querySelectorAll("li"), watch = new IntersectionObserver(function (en) {
      if (!en[0].isIntersecting) return; watch.disconnect();
      tint.classList.add("armed"); items[0].classList.add("on");
      for (var i = 1; i < items.length; i++) (function (k) { setTimeout(function () { items[k].classList.add("on"); }, 700 * k); })(i);
    }, { threshold: .6 });
    watch.observe(tint);
  }
})();
