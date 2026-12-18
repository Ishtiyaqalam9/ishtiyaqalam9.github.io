document.addEventListener("DOMContentLoaded", () => {
  /* ---------- mobile navigation ---------- */
  const toggle = document.getElementById("nav-toggle");
  const links = document.getElementById("nav-links");
  const iconOpen = document.getElementById("nav-icon-open");
  const iconClose = document.getElementById("nav-icon-close");
  const setMenu = (open) => {
    links.classList.toggle("hidden", !open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    iconOpen?.classList.toggle("hidden", open);
    iconClose?.classList.toggle("hidden", !open);
  };
  if (toggle && links) {
    toggle.addEventListener("click", () => setMenu(links.classList.contains("hidden")));
    links.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => setMenu(false));
    });
  }

  /* ---------- highlight current section in the mobile bar ---------- */
  const mobileLinks = document.querySelectorAll(".mobile-link");
  const sections = document.querySelectorAll("main section[id]");
  if ("IntersectionObserver" in window && mobileLinks.length) {
    const navObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        mobileLinks.forEach((link) => {
          link.classList.toggle(
            "active",
            link.getAttribute("href")?.endsWith(`#${entry.target.id}`)
          );
        });
      });
    }, { rootMargin: "-25% 0px -60% 0px", threshold: 0 });
    sections.forEach((section) => navObserver.observe(section));
  }

  /* ---------- animated hero roles ---------- */
  const typewriter = document.getElementById("typewriter");
  const rolesNode = document.getElementById("hero-roles");
  let roles = ["CSE Student", "Competitive Programmer", "Django Developer"];
  if (rolesNode) {
    try {
      const parsed = JSON.parse(rolesNode.textContent);
      if (Array.isArray(parsed) && parsed.length) roles = parsed;
    } catch (_) { /* keep defaults */ }
  }
  if (typewriter) {
    let roleIndex = 0;
    let charIndex = 0;
    let deleting = false;
    const tick = () => {
      const current = roles[roleIndex];
      typewriter.textContent = deleting
        ? current.slice(0, charIndex - 1)
        : current.slice(0, charIndex + 1);
      charIndex += deleting ? -1 : 1;
      let delay = deleting ? 35 : 70;
      if (!deleting && charIndex === current.length) { deleting = true; delay = 1600; }
      else if (deleting && charIndex === 0) {
        deleting = false;
        roleIndex = (roleIndex + 1) % roles.length;
        delay = 250;
      }
      window.setTimeout(tick, delay);
    };
    tick();
  }

  /* ---------- reveal on scroll ---------- */
  const revealItems = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -40px 0px", threshold: 0.08 }
    );
    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }

  /* ---------- count-up numbers ---------- */
  const counters = document.querySelectorAll("[data-count]");
  const runCounter = (el) => {
    const target = Number(el.dataset.count || 0);
    const started = performance.now();
    const duration = 1100;
    const frame = (now) => {
      const progress = Math.min((now - started) / duration, 1);
      el.textContent = String(Math.floor(target * (1 - Math.pow(1 - progress, 3))));
      if (progress < 1) requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  };
  if ("IntersectionObserver" in window) {
    const counterObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          runCounter(entry.target);
          counterObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.4 });
    counters.forEach((el) => counterObserver.observe(el));
  } else {
    counters.forEach((el) => { el.textContent = el.dataset.count || "0"; });
  }

  /* ---------- auto dismiss toast messages ---------- */
  document.querySelectorAll(".toast").forEach((toast, index) => {
    window.setTimeout(() => {
      toast.style.transition = "opacity .4s ease, transform .4s ease";
      toast.style.opacity = "0";
      toast.style.transform = "translateY(-8px)";
      window.setTimeout(() => toast.remove(), 400);
    }, 5000 + index * 300);
  });
});
