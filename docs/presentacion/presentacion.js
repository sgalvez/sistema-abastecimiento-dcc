const slides = Array.from(document.querySelectorAll('.slide'));
const index = document.querySelector('#indice');
const previous = document.querySelector('#anterior');
const next = document.querySelector('#siguiente');
const fullscreen = document.querySelector('#pantalla');
let position = 0;

for (const [number, slide] of slides.entries()) {
  index.add(new Option((number + 1) + '/' + slides.length + ' · ' + slide.dataset.title, slide.id));
}
for (const control of [index, previous, next]) control.hidden = false;

function update() {
  const selected = slides.findIndex(slide => slide.id === location.hash.slice(1));
  position = Math.max(0, selected);
  slides.forEach((slide, i) => { slide.hidden = i !== position; });
  const slide = slides[position];
  index.value = slide.id;
  previous.disabled = position === 0;
  next.disabled = position === slides.length - 1;
  document.title = slide.dataset.title + ' · Tarea 4';
  document.querySelector('#posicion').textContent = 'Lámina ' + (position + 1) + ' de ' + slides.length + '. ' + slide.dataset.title;
  window.scrollTo(0, 0);
}
function go(number) {
  if (number >= 0 && number < slides.length) location.hash = slides[number].id;
}
previous.addEventListener('click', () => go(position - 1));
next.addEventListener('click', () => go(position + 1));
index.addEventListener('change', () => { location.hash = index.value; });
window.addEventListener('hashchange', update);
document.addEventListener('keydown', event => {
  if (event.target.closest('select, input, textarea') || event.altKey || event.metaKey || event.ctrlKey || event.shiftKey) return;
  const targets = {ArrowLeft:position - 1, ArrowRight:position + 1, PageUp:position - 1, PageDown:position + 1, Home:0, End:slides.length - 1};
  if (Object.hasOwn(targets, event.key)) { event.preventDefault(); go(targets[event.key]); }
});
if (document.fullscreenEnabled) {
  fullscreen.hidden = false;
  fullscreen.addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch { fullscreen.hidden = true; }
  });
  document.addEventListener('fullscreenchange', () => {
    fullscreen.textContent = document.fullscreenElement ? 'Salir de pantalla completa' : 'Pantalla completa';
  });
}
update();

const figureSelector = document.querySelector('.figure-selector');
const figureButtons = Array.from(figureSelector.querySelectorAll('button'));
function selectFigure(id) {
  for (const button of figureButtons) {
    const selected = button.dataset.figure === id;
    button.setAttribute('aria-pressed', String(selected));
    document.getElementById(button.dataset.figure).hidden = !selected;
  }
}
figureSelector.hidden = false;
for (const button of figureButtons) {
  button.addEventListener('click', () => selectFigure(button.dataset.figure));
}
selectFigure('tarjetas');
