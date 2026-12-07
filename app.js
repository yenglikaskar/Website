'use strict';
// Native links remain functional without JavaScript. Preserve only known section IDs.
const sections = new Set(['home','education','learning','interests','projects','future','contact']);
let current = sections.has(location.hash.slice(1)) ? location.hash.slice(1) : 'home';
function syncLanguageLinks() {
  document.querySelectorAll('a.lang').forEach(link => {
    const path = link.getAttribute('href').split('#')[0];
    link.setAttribute('href', path + '#' + current);
  });
}
window.addEventListener('hashchange', () => {
  if (sections.has(location.hash.slice(1))) current = location.hash.slice(1);
  syncLanguageLinks();
});
syncLanguageLinks();
