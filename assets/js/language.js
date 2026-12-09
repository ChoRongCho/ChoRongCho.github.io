(() => {
  const links = document.querySelectorAll(".language-switch a:not([data-blog-index])");
  function preserveLocation() {
    for (const link of links) {
      const url = new URL(link.href);
      url.search = window.location.search;
      url.hash = window.location.hash;
      link.href = url.href;
    }
  }
  preserveLocation();
  window.addEventListener("hashchange", preserveLocation);
})();
