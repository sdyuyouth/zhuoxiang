document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".products img").forEach((img) => {
    img.addEventListener("click", () => img.classList.toggle("zoom"));
  });
});
