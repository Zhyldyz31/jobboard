const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;

// --- Dark / light toggle, remembered between visits ---
const toggle = document.getElementById("theme-toggle");
if (toggle) {
    toggle.checked = document.documentElement.dataset.theme === "dark";
    toggle.addEventListener("change", () => {
        const theme = toggle.checked ? "dark" : "light";
        document.documentElement.dataset.theme = theme;
        try { localStorage.setItem("theme", theme); } catch (e) {}
    });
}

// --- Rotating word in the hero headline ---
document.querySelectorAll("[data-words]").forEach((el) => {
    if (reduceMotion) return;
    const words = el.dataset.words.split(",");
    let i = 0;
    setInterval(() => {
        el.style.opacity = 0;
        setTimeout(() => {
            i = (i + 1) % words.length;
            el.textContent = words[i];
            el.style.opacity = 1;
        }, 300);
    }, 2500);
});

// --- Count-up numbers ---
function countUp(el) {
    const target = parseInt(el.dataset.count, 10);
    if (reduceMotion || Number.isNaN(target)) return;
    const start = performance.now();
    const duration = 1200;
    const step = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        el.textContent = Math.round(target * progress).toLocaleString();
        if (progress < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
}

// --- Reveal sections on scroll (and start counters inside them) ---
const observer = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add("is-visible");
            entry.target.querySelectorAll("[data-count]").forEach(countUp);
            observer.unobserve(entry.target);
        });
    },
    { threshold: 0.15 }
);
document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));