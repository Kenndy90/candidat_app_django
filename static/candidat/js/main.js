// Toggle menu mobile
function toggleMenu() {
  const nav = document.querySelector('.main-nav');
  nav.classList.toggle('open');
}

// Auto-fermer les messages après 5 secondes
document.addEventListener('DOMContentLoaded', function () {
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      alert.style.transition = 'opacity .5s';
      alert.style.opacity = '0';
      setTimeout(function () { alert.remove(); }, 500);
    }, 5000);
  });

  // Animation au scroll
  const observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.style.animation = 'fadeUp .6s ease both';
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1 });

  document.querySelectorAll('[data-animate="fadeUp"]').forEach(function (el) {
    el.style.opacity = '0';
    observer.observe(el);
  });
});
