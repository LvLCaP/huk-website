const toggle = document.querySelector(".menu-toggle");
const nav = document.querySelector(".nav");

if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(open));
  });

  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => nav.classList.remove("is-open"));
  });
}

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) entry.target.classList.add("is-visible");
    });
  },
  { threshold: 0.12 }
);

document.querySelectorAll("[data-reveal]").forEach((el) => observer.observe(el));

document.querySelectorAll("[data-filter]").forEach((btn) => {
  btn.addEventListener("click", () => {
    const kind = btn.dataset.filter;
    document.querySelectorAll("[data-filter]").forEach((item) => {
      item.classList.toggle("is-active", item === btn);
      item.setAttribute("aria-pressed", String(item === btn));
    });
    document.querySelectorAll(".project-card").forEach((card) => {
      card.hidden = kind !== "all" && card.dataset.kind !== kind;
    });
  });
});

// Count-up only when the visitor has not asked for reduced motion; the final number is already in the HTML.
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

document.querySelectorAll("[data-count]").forEach((el) => {
  if (reduceMotion) return;
  const end = Number(el.dataset.count);
  if (!Number.isFinite(end)) return;
  let frame = 0;
  const ticks = 20;
  const step = () => {
    frame += 1;
    el.textContent = String(Math.round((end * frame) / ticks));
    if (frame < ticks) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
});
