import {loadMarkdown, parseDocument, renderDocument} from './markdown.mjs';

const root = document.querySelector('[data-pilot-shell]');
const body = root.querySelector('.reference-markdown');
const status = root.querySelector('[role="status"]');
const scope = new URL(root.dataset.scope, location.origin);

async function render() {
  const params = new URLSearchParams(location.search);
  const digest = params.get('object') || '';
  if (!/^[a-f0-9]{64}$/.test(digest)) throw new Error('Invalid document identifier');
  if (!root.dataset.pilotAllowed.split(' ').includes(digest)) {
    throw new Error('Document is not part of this lane and navigation context');
  }
  const url = new URL('../_documents/' + digest + '.md', new URL(root.dataset.assetRoot, location.origin));
  const {front, markdown} = parseDocument(await loadMarkdown(url));
  if (front.referenceBackend !== root.dataset.backend ||
      front.referenceVersion !== root.dataset.version ||
      front.referenceKind !== root.dataset.kind) {
    throw new Error('Document and navigation scope do not match');
  }
  if (!/^\/[A-Za-z0-9_./-]+\.html$/.test(front.url) ||
      front.url.startsWith('//') || front.url.split('/').includes('..')) {
    throw new Error('Invalid document route');
  }
  const route = front.url.slice(1);
  const target = new URL(route, scope);
  if (!target.pathname.startsWith(scope.pathname)) throw new Error('Document escapes its lane');
  const query = params.get('query') || '';
  if (query && !query.startsWith('?')) throw new Error('Invalid document query');
  target.search = query;
  target.hash = location.hash;
  for (const link of document.querySelectorAll('.reference-sidebar [data-reference-category]')) {
    if (link.dataset.referenceCategory === front.referenceCategory) link.setAttribute('aria-current', 'true');
    else link.removeAttribute('aria-current');
  }
  root.querySelector('h1').textContent = front.title;
  document.title = front.title + ' | CAD Reference';
  renderDocument(body, markdown, 'content/' + route.slice(0, -5) + '.md', scope, {hextra: true, nativeBlocks: front.pilotNativeBlocks || []});
  history.replaceState(null, '', target.href);
  status.remove();
  root.dataset.viewerPending = 'false';
  document.dispatchEvent(new Event('reference:rendered'));
}

render().catch(error => {
  status.textContent = 'Reference could not be loaded: ' + error.message;
  root.dataset.viewerPending = 'error';
});
