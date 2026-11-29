/* Home headline (29 Nov 2026): words only, one of six, changing once a day (Indian time) so a returning
   visitor sees a new one on another day and the same one on a reload. The proof line under it is filled
   from the same data file as every other page. Nothing is stored and nothing is sent. */
(function () {
  "use strict";
  var H = [
    "So close you can see it. So far you have to drive around.",
    "Your neighbour is across the road. The way there isn’t.",
    "The road between neighbours has no way across.",
    "Crossing your own road shouldn’t mean a long way round.",
    "The road splits your street in two. We measured the cost.",
    "The other side is right there. Getting to it isn’t."
  ];
  var h1 = document.querySelector("[data-hero]");
  if (h1) {
    var day = Math.floor((Date.now() + 19800000) / 86400000);
    h1.textContent = H[day % H.length];
  }
  var proof = document.querySelector("[data-proof]");
  if (!proof || !window.fetch) return;
  var MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"];
  fetch("globe/data/places.json").then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    if (!d || !d.spots) return;
    var s = d.spots.filter(function (x) { return x.id === "S18"; })[0];
    if (!s || !s.driven || !s.driven.ab) return;
    var m = String(s.driven.ab.date || "").split("-");
    var when = m.length > 1 ? MONTHS[+m[1] - 1] + " " + m[0] : "";
    proof.textContent = "At KPHB Colony: " + Math.round(s.straight) + " m across, " + (s.driven.ab.m / 1000).toFixed(2) + " km by road." + (when ? " Driven in " + when + "." : "");
  }).catch(function () {});
})();
;(globalThis.__ar=globalThis.__ar||[]).push("ar-32d79c1dc03a");
