(function () {
  "use strict";
  document.documentElement.classList.add("js");
  var cfg = window.SITE_CONFIG || {};
  var social = cfg.social || {}, shown = 0;
  document.querySelectorAll("[data-social]").forEach(function (a) {
    var url = social[a.dataset.social];
    if (url && /^https:\/\//.test(url)) { a.href = url; a.hidden = false; shown++; }
  });
  document.querySelectorAll("[data-social-group]").forEach(function (g) { g.hidden = !shown; });
  document.querySelectorAll("[data-email]").forEach(function (a) {
    if (!cfg.email) return;
    a.href = "mailto:" + cfg.email; a.hidden = false;
    if (a.dataset.email === "show") a.textContent = cfg.email;
  });
  var wa = String(cfg.whatsapp || "").replace(/\D/g, "");
  document.querySelectorAll("[data-whatsapp]").forEach(function (a) { if (wa) { a.href = "https://wa.me/" + wa; a.hidden = false; } });
  var legal = cfg.legal || {};
  document.querySelectorAll("[data-legal]").forEach(function (el) {
    var key = el.dataset.legal;
    var value = key === "formProvider" ? cfg.formProvider : key === "email" ? (legal.privacyEmail || cfg.email) : legal[key];
    if (value) { el.textContent = value; el.classList.remove("todo"); el.removeAttribute("data-i18n"); }
  });
  var year = document.querySelector("[data-year]");
  if (year) year.textContent = new Date().getFullYear();
  var header = document.querySelector(".header");
  if (header) { var onScroll = function () { header.classList.toggle("stuck", window.scrollY > 8); }; onScroll(); window.addEventListener("scroll", onScroll, { passive: true }); }
})();
