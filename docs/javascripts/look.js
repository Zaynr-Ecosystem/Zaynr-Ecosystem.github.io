/* Copyright (c) 2026 Zar - Zaynr-Ecosystem */
/* Calm motion for the look in stylesheets/extra-look.css, only for people who have not asked for less motion:
   - on the home page the header logo and name stay hidden while the big title is on screen and fade in once it scrolls away;
   - section titles, tables, figures and lists fade in once, as they come into view.
   Without JavaScript, or with reduced motion, nothing is hidden and the page simply shows in its final state. */
(function () {
  var root = document.documentElement;
  if (!window.matchMedia || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var home = document.querySelector(".zp-banner .zp-lead");
  if (home) {
    var onScroll = function () {
      if (window.scrollY < 140) root.setAttribute("data-w-top", ""); else root.removeAttribute("data-w-top");
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }
  if (!("IntersectionObserver" in window)) return;
  var sel = ".md-typeset > :is(h2, h3, table, figure, ul, ol, .zp-cards, .zp-groups, .zp-paths, .zp-quick, .admonition, details), .md-typeset .zp-group, .md-typeset .zp-path, .md-typeset .zp-card";
  var items = Array.prototype.slice.call(document.querySelectorAll(sel)).filter(function (el) {
    return el.getBoundingClientRect().top > window.innerHeight * 0.9;
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("w-in"); io.unobserve(e.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px" });
  items.forEach(function (el) { el.classList.add("w-reveal"); io.observe(el); });
  root.classList.add("w-js");
  setTimeout(function () { items.forEach(function (el) { if (el.getBoundingClientRect().top < window.innerHeight * 2) el.classList.add("w-in"); }); }, 3000);
})();
/* Image and file links (art PNGs live outside /es/) open the file itself: the theme's language
   handler would otherwise send them to the English page. */
window.addEventListener("click", function (e) {
  if (e.target.closest && e.target.closest('a[href$=".png"]')) e.stopPropagation();
}, true);
