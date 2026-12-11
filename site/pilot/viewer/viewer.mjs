import {loadMarkdown, parseDocument, renderDocument} from './markdown.mjs';

const root = document.querySelector('[data-pilot-object]');
const body = document.getElementById('document');
const status = document.getElementById('status');
const scope = new URL(root.dataset.scope, location.origin);

async function render() {
  const {markdown} = parseDocument(await loadMarkdown(root.dataset.pilotObject));
  await renderDocument(body, markdown, root.dataset.source, scope);
  status.textContent = '';
  root.dataset.ready = 'true';
  if (location.hash) {
    try { document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView(); }
    catch (_) { /* Invalid URL fragment. */ }
  }
}

render().catch(error => {
  status.textContent = 'Reference could not be loaded: ' + error.message;
  root.dataset.ready = 'error';
});
