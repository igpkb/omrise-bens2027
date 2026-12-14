const menu = document.querySelector('.menu');
const panel = document.getElementById('menupanel');
function closeMenu() { if (panel) panel.hidden = true; menu?.setAttribute('aria-expanded', 'false'); }
menu?.addEventListener('click', () => { panel.hidden = !panel.hidden; menu.setAttribute('aria-expanded', String(!panel.hidden)); });
panel?.addEventListener('click', closeMenu);
document.addEventListener('keydown', event => { if (event.key === 'Escape' && panel && !panel.hidden) {closeMenu(); menu.focus();} });
const slides = [...document.querySelectorAll('.slide')];
let current = 0;
document.querySelectorAll('[data-step]').forEach(button => button.addEventListener('click', () => {
  slides[current].classList.remove('active');
  current = (current + Number(button.dataset.step) + slides.length) % slides.length;
  slides[current].classList.add('active');
  document.querySelector('.photo-caption').textContent = slides[current].dataset.label;
  document.querySelector('.counter').textContent = (current + 1) + ' / ' + slides.length;
}));
document.querySelectorAll('.lang a').forEach(link => {
  if (location.hash) link.hash = location.hash;
  link.addEventListener('click', () => { link.hash = location.hash; });
});
if (window.BENS_REGISTRATION_URL) {
  try {
    const url = new URL(window.BENS_REGISTRATION_URL);
    if (url.origin === 'https://docs.google.com' && url.pathname.startsWith('/forms/') && url.pathname.endsWith('/viewform')) {
      const section = document.getElementById('registration');
      const fallback = section?.querySelector('[data-form-fallback]');
      if (fallback) fallback.href = url.href;
      const frame = section?.querySelector('iframe');
      if (frame) {
        url.searchParams.set('embedded', 'true');
        url.searchParams.set('hl', document.documentElement.lang);
        if (frame.src !== url.href) frame.src = url.href;
      }
    }
  } catch { /* Keep the registration form supplied in the page. */ }
}
