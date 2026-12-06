(function () {
  var root = document.documentElement;
  var btn = document.querySelector(".theme-toggle");

  function systemDark() {
    return window.matchMedia("(prefers-color-scheme: dark)").matches;
  }

  function isDark() {
    var explicit = root.getAttribute("data-theme");
    if (explicit === "dark" || explicit === "light") return explicit === "dark";
    return systemDark();
  }

  function sync() {
    if (!btn) return;
    var dark = isDark();
    btn.setAttribute("aria-pressed", dark ? "true" : "false");
    var label = dark ? btn.getAttribute("data-label-light") : btn.getAttribute("data-label-dark");
    var text = btn.querySelector(".theme-toggle__text");
    if (text && label) text.textContent = label;
  }

  if (btn) {
    sync();
    btn.addEventListener("click", function () {
      var next = isDark() ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("theme", next);
      } catch (e) {}
      sync();
    });
  }

  var nodes = document.querySelectorAll(".yt-lite");
  for (var i = 0; i < nodes.length; i++) {
    nodes[i].addEventListener("click", function (event) {
      var el = this;
      if (el.classList.contains("is-active")) return;
      var id = el.getAttribute("data-id");
      if (!id) return;
      event.preventDefault();
      var iframe = document.createElement("iframe");
      iframe.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1";
      iframe.title = el.getAttribute("data-title") || "YouTube";
      iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      iframe.allowFullscreen = true;
      iframe.referrerPolicy = "strict-origin-when-cross-origin";
      el.textContent = "";
      el.appendChild(iframe);
      el.classList.add("is-active");
    });
  }
})();
