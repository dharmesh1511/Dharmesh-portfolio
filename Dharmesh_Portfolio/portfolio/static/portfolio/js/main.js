// 1. Light/Dark Theme Toggle with localStorage + prefers-color-scheme sync.
(() => {
  const root = document.documentElement;
  const themeColorMeta = document.getElementById("themeColorMeta");
  const toggleButtons = document.querySelectorAll("[data-theme-toggle]");

  const applyTheme = (theme, persist = false) => {
    root.setAttribute("data-theme", theme);
    if (themeColorMeta) {
      themeColorMeta.setAttribute("content", theme === "dark" ? "#0B1120" : "#FFFFFF");
    }
    toggleButtons.forEach((btn) => {
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      btn.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
    });
    if (persist) {
      try {
        localStorage.setItem("portfolio-theme", theme);
      } catch (e) {}
    }
  };

  const currentTheme = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  applyTheme(currentTheme, false);

  toggleButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next, true);
    });
  });

  if (window.matchMedia) {
    const mq = window.matchMedia("(prefers-color-scheme: dark)");
    mq.addEventListener("change", (event) => {
      try {
        if (!localStorage.getItem("portfolio-theme")) {
          applyTheme(event.matches ? "dark" : "light", false);
        }
      } catch (e) {}
    });
  }
})();

// 2. Close mobile navigation drawer after clicking a link or action.
document.querySelectorAll(".navbar-nav .nav-link, .navbar-nav .btn, .navbar-nav .nav-social-btn").forEach((link) => {
  link.addEventListener("click", () => {
    const menu = document.querySelector("#mainNav");
    if (menu && menu.classList.contains("show") && window.bootstrap) {
      window.bootstrap.Collapse.getOrCreateInstance(menu).hide();
    }
  });
});

// 3. Navbar scroll state, top scroll-progress indicator, and Back-to-Top button.
(() => {
  const nav = document.getElementById("portfolioNav");
  const progressBar = document.getElementById("scrollProgress");
  const backToTop = document.getElementById("backToTop");

  let ticking = false;
  const updateScrollUI = () => {
    const scrollY = window.scrollY || window.pageYOffset;
    if (nav) {
      nav.classList.toggle("scrolled", scrollY > 18);
    }
    if (backToTop) {
      backToTop.classList.toggle("is-visible", scrollY > 420);
    }
    if (progressBar) {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const ratio = docHeight > 0 ? Math.min(Math.max(scrollY / docHeight, 0), 1) : 0;
      progressBar.style.transform = `scaleX(${ratio})`;
    }
    ticking = false;
  };

  updateScrollUI();
  window.addEventListener(
    "scroll",
    () => {
      if (!ticking) {
        window.requestAnimationFrame(updateScrollUI);
        ticking = true;
      }
    },
    { passive: true }
  );
})();

// 4. Active-section Scrollspy + Progressive Scroll Reveal via IntersectionObserver.
(() => {
  const navLinks = Array.from(document.querySelectorAll("[data-nav-section]"));
  const sections = navLinks
    .map((link) => document.getElementById(link.getAttribute("data-nav-section")))
    .filter(Boolean);

  if ("IntersectionObserver" in window && sections.length) {
    const spyObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = entry.target.getAttribute("id");
            navLinks.forEach((link) => {
              link.classList.toggle("active", link.getAttribute("data-nav-section") === id);
            });
          }
        });
      },
      { rootMargin: "-35% 0px -55% 0px", threshold: 0 }
    );
    sections.forEach((section) => spyObserver.observe(section));
  }

  const prefersReducedMotion =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const revealEls = Array.from(document.querySelectorAll(".reveal"));
  const revealInOrAboveViewport = () => {
    const thresholdY = window.innerHeight + 120;
    revealEls.forEach((el) => {
      if (!el.classList.contains("is-visible") && el.getBoundingClientRect().top <= thresholdY) {
        el.classList.add("is-visible");
      }
    });
  };

  if ("IntersectionObserver" in window && !prefersReducedMotion && revealEls.length) {
    document.documentElement.classList.add("js-reveal-ready");
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting || entry.boundingClientRect.top <= window.innerHeight) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.05, rootMargin: "0px 0px 40px 0px" }
    );

    revealEls.forEach((el) => revealObserver.observe(el));
    revealInOrAboveViewport();
    window.addEventListener("load", revealInOrAboveViewport);
    window.addEventListener("hashchange", () => setTimeout(revealInOrAboveViewport, 80));
    window.addEventListener("scroll", revealInOrAboveViewport, { passive: true });
  }
})();

// 5. Subtle desktop-only hover tilt on Project cards.
(() => {
  const finePointer = window.matchMedia && window.matchMedia("(pointer: fine)").matches;
  const reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!finePointer || reducedMotion) return;

  document.querySelectorAll(".tilt-card").forEach((card) => {
    card.addEventListener("mousemove", (event) => {
      const rect = card.getBoundingClientRect();
      const px = (event.clientX - rect.left) / rect.width - 0.5;
      const py = (event.clientY - rect.top) / rect.height - 0.5;
      card.style.setProperty("--tilt-y", `${(px * 3).toFixed(2)}deg`);
      card.style.setProperty("--tilt-x", `${(-py * 3).toFixed(2)}deg`);
    });
    card.addEventListener("mouseleave", () => {
      card.style.removeProperty("--tilt-x");
      card.style.removeProperty("--tilt-y");
    });
  });
})();
