// Marca en la barra el menú y la sección que se están viendo.
(() => {
  const mark = (links, id) => {
    for (const a of links) {
      if (a.getAttribute("href") === `#${id}`) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    }
  };

  const watch = (targets, links, onActive) => {
    const io = new IntersectionObserver(
      (entries) => {
        for (const en of entries) {
          if (en.isIntersecting) {
            mark(links, en.target.id);
            onActive?.(en.target.id);
          }
        }
      },
      { rootMargin: "-35% 0px -60% 0px" },
    );
    for (const t of targets) io.observe(t);
  };

  const tabs = [...document.querySelectorAll(".tabs a")];
  watch(document.querySelectorAll(".menu"), tabs);

  for (const nav of document.querySelectorAll(".subnav")) {
    const links = [...nav.querySelectorAll("a")];
    const scroller = nav.querySelector(".scroll-shadow");
    const sections = links.map((a) => document.querySelector(a.getAttribute("href"))).filter(Boolean);
    watch(sections, links, (id) => {
      const a = links.find((l) => l.getAttribute("href") === `#${id}`);
      if (a && scroller) scroller.scrollTo({ left: a.offsetLeft - 16, behavior: "smooth" });
    });
  }
})();
