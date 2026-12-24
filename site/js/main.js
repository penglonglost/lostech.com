(function () {
  var toggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector("[data-nav]");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var cfg = window.LOSTECH_CONFIG || {};
  if (cfg.hvRatedVoltage) {
    document.querySelectorAll("[data-hv-voltage]").forEach(function (el) {
      el.textContent = cfg.hvRatedVoltage;
    });
  }
})();
