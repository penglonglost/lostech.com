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

  var carousel = document.querySelector("[data-carousel]");
  if (carousel) {
    var slides = Array.prototype.slice.call(carousel.querySelectorAll("[data-slide]"));
    var dots = Array.prototype.slice.call(carousel.querySelectorAll("[data-slide-to]"));
    var pauseBtn = carousel.querySelector("[data-slide-pause]");
    var index = 0;
    var timer = null;
    var paused = false;
    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    function show(next) {
      index = (next + slides.length) % slides.length;
      slides.forEach(function (slide, i) {
        var active = i === index;
        slide.classList.toggle("is-active", active);
        if (active) {
          slide.removeAttribute("aria-hidden");
        } else {
          slide.setAttribute("aria-hidden", "true");
        }
      });
      dots.forEach(function (dot, i) {
        dot.classList.toggle("is-active", i === index);
      });
    }

    function stop() {
      if (timer) {
        window.clearInterval(timer);
        timer = null;
      }
    }

    function start() {
      stop();
      if (paused || reduceMotion || slides.length < 2) {
        return;
      }
      timer = window.setInterval(function () {
        show(index + 1);
      }, 6000);
    }

    function setPaused(nextPaused) {
      paused = nextPaused;
      if (pauseBtn) {
        pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
        pauseBtn.textContent = paused
          ? pauseBtn.getAttribute("data-label-play")
          : pauseBtn.getAttribute("data-label-pause");
      }
      if (paused) {
        stop();
      } else {
        start();
      }
    }

    carousel.querySelector("[data-slide-prev]").addEventListener("click", function () {
      show(index - 1);
      start();
    });
    carousel.querySelector("[data-slide-next]").addEventListener("click", function () {
      show(index + 1);
      start();
    });
    dots.forEach(function (dot) {
      dot.addEventListener("click", function () {
        show(Number(dot.getAttribute("data-slide-to")));
        start();
      });
    });
    if (pauseBtn) {
      pauseBtn.addEventListener("click", function () {
        setPaused(!paused);
      });
    }

    var startX = null;
    carousel.addEventListener("touchstart", function (event) {
      startX = event.changedTouches[0].clientX;
    }, { passive: true });
    carousel.addEventListener("touchend", function (event) {
      if (startX === null) {
        return;
      }
      var delta = event.changedTouches[0].clientX - startX;
      startX = null;
      if (Math.abs(delta) < 40) {
        return;
      }
      show(index + (delta < 0 ? 1 : -1));
      start();
    }, { passive: true });

    if (reduceMotion) {
      setPaused(true);
    } else {
      start();
    }
  }

  document.querySelectorAll("[data-video-play]").forEach(function (button) {
    button.addEventListener("click", function () {
      var frame = button.closest(".video-frame");
      var video = frame && frame.querySelector("[data-video]");
      if (!video) {
        return;
      }
      var src = video.getAttribute("data-src");
      if (!src) {
        button.setAttribute("aria-pressed", "true");
        return;
      }
      video.hidden = false;
      video.removeAttribute("hidden");
      button.hidden = true;
      if (!video.getAttribute("src")) {
        video.setAttribute("src", src);
      }
      var playPromise = video.play();
      if (playPromise && playPromise.catch) {
        playPromise.catch(function () {});
      }
    });
  });
})();
