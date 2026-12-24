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
  var lang = (document.documentElement.lang || "").toLowerCase();
  var voltage = lang.indexOf("zh") === 0 ? cfg.hvRatedVoltageZh : cfg.hvRatedVoltageEn;
  if (voltage) {
    document.querySelectorAll("[data-hv-voltage]").forEach(function (el) {
      el.textContent = voltage;
    });
  }
})();
