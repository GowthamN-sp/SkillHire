/* ═══════════════════════════════════════════════════════════
   static/js/main.js — SkillHire Global JS
   ═══════════════════════════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', () => {

  /* ── 1. Dark Mode ──────────────────────────────────────── */
  const html       = document.documentElement;
  const darkToggle = document.getElementById('darkToggle');
  const darkIcon   = document.getElementById('darkIcon');

  const applyTheme = (theme) => {
    html.setAttribute('data-theme', theme);
    if (darkIcon) {
      darkIcon.className = theme === 'dark' ? 'ri-sun-line' : 'ri-moon-line';
    }
  };

  // Load saved preference
  const savedTheme = localStorage.getItem('skillhire-theme') || 'light';
  applyTheme(savedTheme);

  darkToggle?.addEventListener('click', () => {
    const current = html.getAttribute('data-theme');
    const next = current === 'dark' ? 'light' : 'dark';
    localStorage.setItem('skillhire-theme', next);
    applyTheme(next);
  });


  /* ── 2. Navbar scroll shadow ───────────────────────────── */
  const navbar = document.getElementById('navbar');
  window.addEventListener('scroll', () => {
    navbar?.classList.toggle('scrolled', window.scrollY > 10);
  }, { passive: true });


  /* ── 3. Mobile hamburger menu ──────────────────────────── */
  const hamburger  = document.getElementById('hamburger');
  const navLinks   = document.getElementById('navLinks');
  const navOverlay = document.getElementById('navOverlay');

  const closeMenu = () => {
    hamburger?.classList.remove('open');
    navLinks?.classList.remove('open');
    navOverlay?.classList.remove('open');
    document.body.style.overflow = '';
  };

  hamburger?.addEventListener('click', () => {
    const isOpen = navLinks?.classList.toggle('open');
    hamburger?.classList.toggle('open', isOpen);
    navOverlay?.classList.toggle('open', isOpen);
    document.body.style.overflow = isOpen ? 'hidden' : '';
  });

  navOverlay?.addEventListener('click', closeMenu);


  /* ── 4. Profile dropdown ───────────────────────────────── */
  const dropdownBtn  = document.getElementById('profileDropdownBtn');
  const dropdownMenu = document.getElementById('profileDropdown');
  const navDropdown = dropdownBtn?.closest('.nav-dropdown');

  dropdownBtn?.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropdownMenu?.classList.toggle('open');
    const isOpen = dropdownMenu?.classList.contains('open');
    dropdownBtn.setAttribute('aria-expanded', String(isOpen));
  });

  document.addEventListener('click', (e) => {
    if (navDropdown && !navDropdown.contains(e.target)) {
      dropdownMenu?.classList.remove('open');
      dropdownBtn?.setAttribute('aria-expanded', 'false');
    }
  });


  /* ── 5. Auto-dismiss toast messages ────────────────────── */
  const toasts = document.querySelectorAll('.toast');
  toasts.forEach((toast, i) => {
    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(20px)';
      toast.style.transition = 'all .4s ease';
      setTimeout(() => toast.remove(), 400);
    }, 4000 + i * 500);  // stagger dismissal
  });


  /* ── 6. Active nav link highlight (fallback) ───────────── */
  const currentPath = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(link => {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active');
    }
  });

});