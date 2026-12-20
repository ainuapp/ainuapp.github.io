const menu = document.querySelector('.menu');
const nav = document.querySelector('nav');
const languages = document.querySelector('details');
function toggleMenu(open) {
  nav.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
}
document.addEventListener('click',event => {
  if (!languages.contains(event.target)) languages.open = false;
  toggleMenu(menu.contains(event.target) && !nav.classList.contains('open'));
});
document.addEventListener('keydown',event => {
  if (event.key === 'Escape') {
    if (languages.open) languages.querySelector('summary').focus();
    if (nav.classList.contains('open')) menu.focus();
    languages.open = false;
    toggleMenu(false);
  }
});
const slides = [...document.querySelectorAll('.slide')];
let current = 0;
function step(delta) {
  slides[current].hidden = true;
  current = (current + delta + slides.length) % slides.length;
  slides[current].hidden = false;
}
document.querySelectorAll('.controls button').forEach((button,i) => {
  button.onclick = () => step(i ? 1 : -1);
});
