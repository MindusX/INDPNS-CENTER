(function () {
  "use strict";
  var dict = window.I18N, langs = ["en", "fr", "es"], current = "en";
  var ATTRS = ["aria-label", "placeholder", "alt", "content"];
  function read() { try { return localStorage.getItem("indpns-lang"); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem("indpns-lang", v); } catch (e) { /* storage unavailable */ } }
  function t(key) { return (dict[current] && dict[current][key]) || dict.en[key] || ""; }
  function apply(lang) {
    current = langs.indexOf(lang) > -1 ? lang : "en";
    document.documentElement.lang = current;
    document.querySelectorAll("[data-i18n]").forEach(function (el) { if (el.hasAttribute("data-html")) el.innerHTML = t(el.getAttribute("data-i18n")); else el.textContent = t(el.getAttribute("data-i18n")); });
    ATTRS.forEach(function (attr) {
      document.querySelectorAll("[data-i18n-" + attr + "]").forEach(function (el) { el.setAttribute(attr, t(el.getAttribute("data-i18n-" + attr))); });
    });
    document.querySelectorAll("[data-lang]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.lang === current)); });
    document.querySelectorAll("img[data-img]").forEach(function (im) { im.src = "/assets/images/products/" + im.dataset.img + "-" + current + ".webp"; });
    document.dispatchEvent(new CustomEvent("site:lang"));
  }
  window.siteT = t;
  document.querySelectorAll("[data-lang]").forEach(function (b) {
    b.addEventListener("click", function () { save(b.dataset.lang); apply(b.dataset.lang); });
  });
  var asked = new URLSearchParams(location.search).get("lang");
  if (langs.indexOf(asked) > -1) save(asked);
  var nav = String(navigator.language || "en").slice(0, 2), start = asked || read() || (langs.indexOf(nav) > -1 ? nav : null);
  if (start && start !== "en") apply(start);
})();
