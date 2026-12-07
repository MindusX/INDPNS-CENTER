(function () {
  "use strict";
  var burger = document.querySelector(".burger"), drawer = document.getElementById("drawer");
  var wide = window.matchMedia("(min-width:1080px)");
  var outside = [document.querySelector("main"), document.querySelector(".footer")];
  function set(open) {
    if (!burger || !drawer) return;
    burger.setAttribute("aria-expanded", String(open));
    drawer.classList.toggle("open", open);
    document.body.classList.toggle("menu-open", open);
    outside.forEach(function (el) { if (el) el.inert = open; });
  }
  if (burger && drawer) {
    burger.addEventListener("click", function () { set(burger.getAttribute("aria-expanded") !== "true"); });
    drawer.addEventListener("click", function (e) { if (e.target.closest("a")) set(false); });
    wide.addEventListener("change", function () { set(false); });
  }
  var sub = document.querySelector(".has-sub"), toggle = sub && sub.querySelector(".sub-toggle");
  function setSub(open) { sub.classList.toggle("open", open); toggle.setAttribute("aria-expanded", String(open)); }
  if (sub && toggle) {
    toggle.addEventListener("click", function () { setSub(!sub.classList.contains("open")); });
    sub.addEventListener("mouseenter", function () { if (wide.matches) setSub(true); });
    sub.addEventListener("mouseleave", function () { if (wide.matches) setSub(false); });
    sub.addEventListener("focusout", function (e) { if (!sub.contains(e.relatedTarget)) setSub(false); });
    document.addEventListener("click", function (e) { if (!sub.contains(e.target)) setSub(false); });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (sub && toggle) setSub(false);
    if (burger && burger.getAttribute("aria-expanded") === "true") { set(false); burger.focus(); }
  });
})();
