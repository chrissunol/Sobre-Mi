"use strict";
const menuButton = document.querySelector(".menu-toggle");
const mobileNavigation = document.querySelector("#navigation-menu");
function closeMenu() {
  mobileNavigation.classList.remove("open");
  menuButton.setAttribute("aria-expanded", "false");
}
menuButton.addEventListener("click", () => {
  const opened = mobileNavigation.classList.toggle("open");
  menuButton.setAttribute("aria-expanded", String(opened));
});
mobileNavigation.querySelectorAll("a").forEach(link => link.addEventListener("click", closeMenu));
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && mobileNavigation.classList.contains("open")) {
    closeMenu();
    menuButton.focus();
  }
});
document.addEventListener("click", event => {
  if (!mobileNavigation.contains(event.target) && !menuButton.contains(event.target)) closeMenu();
});
window.matchMedia("(min-width: 601px)").addEventListener("change", event => {
  if (event.matches) closeMenu();
});
document.querySelector("#year").textContent = new Date().getFullYear();
