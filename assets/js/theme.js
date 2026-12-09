(() => {
  const root = document.documentElement;
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  const storageKey = "planning-notes.theme";
  let preference;
  let toggle;

  function render() {
    const dark = preference === "dark" || (preference !== "light" && system.matches);
    root.dataset.theme = dark ? "dark" : "light";
    if (toggle) toggle.setAttribute("aria-pressed", String(dark));
  }

  function restore() {
    try {
      preference = localStorage.getItem(storageKey);
    } catch {
      // Use the current preference if browser storage is unavailable.
    }
    render();
  }

  restore();
  system.addEventListener("change", render);
  window.addEventListener("storage", (event) => {
    if (event.key === storageKey || event.key === null) restore();
  });
  window.addEventListener("pageshow", (event) => {
    if (event.persisted) restore();
  });

  document.addEventListener("DOMContentLoaded", () => {
    toggle = document.getElementById("theme-toggle");
    toggle.addEventListener("click", () => {
      preference = root.dataset.theme === "dark" ? "light" : "dark";
      render();
      try {
        localStorage.setItem(storageKey, preference);
      } catch {
        // The selection still applies to the current page.
      }
    });
    render();
    toggle.hidden = false;
  });
})();
