(() => {
  const toggle = document.getElementById("sidebar-toggle");
  const sidebar = document.getElementById("site-sidebar");
  const layout = sidebar.closest(".wrapper");
  const narrowScreen = window.matchMedia("(max-width: 900px)");
  const storageKey = "planning-notes.sidebar";
  let preference;

  function render(animate = false) {
    const expanded = preference === "open" || (preference !== "closed" && !narrowScreen.matches);
    if (!expanded && sidebar.contains(document.activeElement)) toggle.focus();
    layout.classList.toggle("animate-sidebar", animate);
    layout.classList.toggle("sidebar-collapsed", !expanded);
    sidebar.inert = !expanded;
    toggle.setAttribute("aria-expanded", String(expanded));
    const label = expanded ? toggle.dataset.collapseLabel : toggle.dataset.expandLabel;
    toggle.setAttribute("aria-label", label);
    toggle.title = label;
  }

  function restore() {
    try {
      preference = localStorage.getItem(storageKey);
    } catch {
      // Keep the current page usable when browser storage is unavailable.
    }
    render();
  }

  toggle.addEventListener("click", () => {
    preference = toggle.getAttribute("aria-expanded") === "true" ? "closed" : "open";
    render(true);
    try {
      localStorage.setItem(storageKey, preference);
    } catch {
      // The selection still applies to the current page.
    }
  });
  narrowScreen.addEventListener("change", () => render());
  window.addEventListener("pageshow", (event) => {
    if (event.persisted) restore();
  });
  restore();
  toggle.hidden = false;
})();
