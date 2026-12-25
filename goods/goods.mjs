// Keep the shared reading control clear of the catalog and its dialog.
const reading = document.querySelector('.gn-reading-toggle');
if (reading) document.querySelector('.header nav').append(reading);

const en = document.documentElement.lang === 'en';
const filters = [...document.querySelectorAll('[data-filter]')];
const search = document.querySelector('#search');
const count = document.querySelector('#result-count');
const empty = document.querySelector('#empty');
const dialog = document.querySelector('#product-dialog');
let series = 'all';

function normalize(text) {
  return text.normalize('NFKC').toLowerCase().replace(/[\s-]+/g, '');
}

function showConcept(card) {
  dialog.querySelector('#dialog-art').replaceChildren(card.querySelector('.art').cloneNode(true));
  dialog.querySelector('#dialog-title').textContent = card.querySelector('h3').textContent;
  const status = card.querySelector('.meta').lastElementChild.textContent;
  dialog.querySelector('#dialog-status').textContent = status + (en ? ' · Not for sale' : ' · 未开售');
  const details = card.querySelector('.notes').cloneNode(true);
  details.hidden = false;
  dialog.querySelector('#dialog-details').replaceChildren(details);
  dialog.showModal();
  dialog.scrollTop = 0;
}

const catalog = [...document.querySelectorAll('[data-product]')].map(card => {
  const button = card.querySelector('[data-details]');
  button.hidden = false;
  card.querySelector('.notes').hidden = true;
  button.addEventListener('click', () => showConcept(card));
  const keywords = [...card.querySelectorAll('h3, .meta span:first-child, [data-ideas]')]
    .map(node => normalize(node.textContent));
  return {card, keywords};
});

function update() {
  const term = normalize(search.value);
  let visible = 0;
  for (const {card, keywords} of catalog) {
    card.hidden = (series !== 'all' && series !== card.dataset.series)
      || !keywords.some(value => value.includes(term));
    if (!card.hidden) visible++;
  }
  empty.hidden = visible !== 0;
  count.textContent = en ? visible + (visible === 1 ? ' concept' : ' concepts') : visible + ' 款概念';
}

function select(key) {
  series = key;
  for (const button of filters) button.setAttribute('aria-pressed', String(button.dataset.filter === key));
  update();
}

for (const button of filters) button.addEventListener('click', () => select(button.dataset.filter));
document.querySelector('.filters').hidden = false;
search.hidden = false;
search.addEventListener('input', update);
document.querySelector('#reset').addEventListener('click', () => {
  search.value = '';
  select('all');
  search.focus();
});
dialog.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => {
  if (event.target !== dialog) return;
  const box = dialog.getBoundingClientRect();
  if (event.clientX < box.left || event.clientX > box.right ||
      event.clientY < box.top || event.clientY > box.bottom) dialog.close();
});
update();
