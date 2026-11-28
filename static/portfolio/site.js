(() => {
  const root = document.documentElement;
  const saved = localStorage.getItem("portfolio-theme");
  if (saved) root.dataset.theme = saved;
  document.querySelector(".theme-toggle")?.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    localStorage.setItem("portfolio-theme", root.dataset.theme);
  });
  const menuButton = document.querySelector(".menu-button");
  menuButton?.addEventListener("click", () => {
    const open = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!open));
    document.querySelector(".nav-links")?.classList.toggle("menu-open", !open);
  });
  document.querySelectorAll(".nav-links a").forEach(link => link.addEventListener("click", () => {
    menuButton?.setAttribute("aria-expanded", "false");
    document.querySelector(".nav-links")?.classList.remove("menu-open");
  }));
  const topButton = document.querySelector(".back-top");
  window.addEventListener("scroll", () => topButton?.classList.toggle("visible", window.scrollY > 500), { passive: true });
  topButton?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
  const role = document.querySelector("[data-roles]");
  if (role) {
    const roles = role.dataset.roles.split("|"); let index = 0;
    window.setInterval(() => { index = (index + 1) % roles.length; role.classList.add("role-fade"); window.setTimeout(() => { role.textContent = roles[index]; role.classList.remove("role-fade"); }, 220); }, 2800);
  }
  const progress = document.createElement("div"); progress.className = "scroll-progress"; document.body.append(progress);
  window.addEventListener("scroll", () => { const max = document.documentElement.scrollHeight - innerHeight; progress.style.width = `${max > 0 ? scrollY / max * 100 : 0}%`; }, { passive: true });
  document.querySelectorAll("[data-api-form]").forEach(form => form.addEventListener("submit", async event => {
    event.preventDefault(); const button = form.querySelector("button[type=submit],button:not([type])"); const status = form.querySelector(".form-status");
    const values = Object.fromEntries(new FormData(form).entries()); delete values.csrfmiddlewaretoken;
    button.disabled = true; status.textContent = "Sending…"; status.className = "form-status";
    try { const response = await fetch(form.action, { method: "POST", headers: { "Content-Type": "application/json", "X-CSRFToken": form.querySelector("[name=csrfmiddlewaretoken]")?.value || "" }, body: JSON.stringify(values) }); const raw = await response.text(); let data; try { data = raw ? JSON.parse(raw) : {}; } catch { throw new Error(`The server returned an unexpected response (${response.status}). Refresh and try again.`); } if (!response.ok) throw new Error(data.error ? Object.values(data.error).flat().join(" ") : data.message || `Request failed (${response.status}).`); status.textContent = data.message || (form.action.includes("newsletter") ? "Subscribed — thanks for reading." : "Message sent."); status.classList.add("success"); form.reset(); }
    catch (error) { status.textContent = error.message || "Something went wrong — email me directly instead."; status.classList.add("error"); }
    finally { button.disabled = false; }
  }));
  const revealObserver = new IntersectionObserver(entries => entries.forEach(entry => { if (entry.isIntersecting) { entry.target.classList.add("revealed"); revealObserver.unobserve(entry.target); } }), { threshold: 0.08 });
  document.querySelectorAll(".reveal").forEach(node => revealObserver.observe(node));
  document.querySelectorAll("[data-tab]").forEach(button => button.addEventListener("click", () => {
    document.querySelectorAll("[data-tab]").forEach(tab => tab.setAttribute("aria-selected", String(tab === button)));
    document.querySelectorAll("[data-panel]").forEach(panel => { panel.hidden = panel.dataset.panel !== button.dataset.tab; });
  }));
  const palette = document.querySelector(".command-overlay");
  const paletteInput = palette?.querySelector("input");
  const openPalette = () => { if (!palette) return; palette.hidden = false; paletteInput?.focus(); };
  const closePalette = () => { if (palette) palette.hidden = true; };
  document.querySelector(".command-trigger")?.addEventListener("click", openPalette);
  palette?.addEventListener("click", event => { if (event.target === palette) closePalette(); });
  paletteInput?.addEventListener("input", () => { const query = paletteInput.value.toLowerCase(); palette?.querySelectorAll(".command-results a").forEach(link => { link.hidden = !link.textContent.toLowerCase().includes(query); }); });
  palette?.querySelectorAll(".command-results a").forEach(link => link.addEventListener("click", closePalette));
  document.addEventListener("keydown", event => { if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") { event.preventDefault(); openPalette(); } if (event.key === "Escape") closePalette(); });
})();
