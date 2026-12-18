document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".teacher-img[data-fallback]").forEach((img) => {
    img.addEventListener("error", () => {
      const fallback = img.dataset.fallback;
      if (fallback && img.src !== fallback) {
        img.src = fallback;
      }
    });
  });
});