(function () {
  var root = document.documentElement;
  var button = document.querySelector("[data-theme-toggle]");
  if (!button) return;

  var saved;
  try { saved = localStorage.getItem("growly-theme"); } catch (_) { saved = null; }
  var theme = saved === "dark" || saved === "light" ? saved : "light";

  function apply(next) {
    theme = next;
    root.dataset.theme = theme;
    button.textContent = theme === "dark" ? "Light mode" : "Dark mode";
    button.setAttribute("aria-label", "Switch to " + (theme === "dark" ? "light" : "dark") + " mode");
    try { localStorage.setItem("growly-theme", theme); } catch (_) { /* Storage can be disabled. */ }
  }

  apply(theme);
  button.addEventListener("click", function () {
    apply(theme === "dark" ? "light" : "dark");
  });
})();
