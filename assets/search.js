(() => {
  'use strict';
  const controls = document.getElementById('search-controls');
  const query = document.getElementById('research-query');
  const kind = document.getElementById('research-kind');
  const count = document.getElementById('search-count');
  const entries = Array.from(document.querySelectorAll('#research-results > li'));
  if (!controls || !query || !kind || !count) return;
  const normalize = value => value.normalize('NFKC').toLowerCase();
  const index = entries.map(entry => ({entry, text: normalize(entry.textContent)}));
  function filter() {
    const terms = normalize(query.value).trim().split(/\s+/).filter(Boolean);
    let visible = 0;
    for (const {entry, text} of index) {
      const match = (kind.value === 'all' || entry.dataset.kind === kind.value) && terms.every(term => text.includes(term));
      entry.hidden = !match;
      if (match) visible++;
    }
    count.textContent = visible === 0 ? 'No matching results.' : visible + ' matching result' + (visible === 1 ? '' : 's') + '.';
  }
  query.addEventListener('input', filter);
  kind.addEventListener('change', filter);
  controls.hidden = false;
  filter();
})();
