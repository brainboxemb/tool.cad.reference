import {loadMarkdown, parseDocument, renderDocument} from './markdown.mjs';
import {createNativeResolver} from './native.mjs';

const root = document.querySelector('[data-pilot-shell]');
const body = root.querySelector('.reference-markdown');
const status = root.querySelector('[role="status"]');
const scope = new URL(root.dataset.scope, location.origin);

async function loadPacked(digest) {
  const base = new URL(root.dataset.documentRoot, location.origin);
  const indexResponse = await fetch(new URL(digest.slice(0, 2) + '.json', base));
  if (!indexResponse.ok) throw new Error('Document index unavailable');
  const index = await indexResponse.json();
  if (!Object.hasOwn(index, digest)) throw new Error('Document missing from pack index');
  const [name, offset, length] = index[digest];
  if (!/^[a-f0-9]{64}\.txt$/.test(name) ||
      !Number.isSafeInteger(offset) || offset < 0 ||
      !Number.isSafeInteger(length) || length <= 0) {
    throw new Error('Invalid document pack descriptor');
  }
  const response = await fetch(new URL(name, base));
  if (!response.ok) throw new Error('Document pack unavailable');
  const bytes = new Uint8Array(await response.arrayBuffer());
  if (offset + length > bytes.length) throw new Error('Invalid document pack range');
  const document = bytes.subarray(offset, offset + length);
  const hash = new Uint8Array(await crypto.subtle.digest('SHA-256', document));
  if (Array.from(hash, b => b.toString(16).padStart(2, '0')).join('') !== digest) {
    throw new Error('Document digest mismatch');
  }
  return new TextDecoder('utf-8', {fatal: true}).decode(document);
}

async function loadNativeReference(front, resolveNative) {
  const descriptor = front.pilotReference;
  const expected = 'mitcad/' + front.referenceVersion + '/reference.md';
  if (!descriptor || front.referenceBackend !== 'mitcad' ||
      !/^\d+\.\d+\.\d+$/.test(front.referenceVersion) ||
      descriptor.source !== expected || !Number.isSafeInteger(descriptor.bytes) ||
      descriptor.bytes < 1 || !/^[a-f0-9]{64}$/.test(descriptor.sha256)) {
    throw new Error('Invalid full native reference descriptor');
  }
  const source = new URL(expected, scope);
  const target = resolveNative ? await resolveNative(source) : source;
  const response = await fetch(target, {credentials: 'same-origin'});
  if (!response.ok) throw new Error('Native reference unavailable');
  const bytes = new Uint8Array(await response.arrayBuffer());
  const hash = new Uint8Array(await crypto.subtle.digest('SHA-256', bytes));
  if (bytes.length !== descriptor.bytes ||
      Array.from(hash, b => b.toString(16).padStart(2, '0')).join('') !== descriptor.sha256) {
    throw new Error('Native reference digest mismatch');
  }
  return new TextDecoder('utf-8', {fatal: true}).decode(bytes);
}

async function render() {
  const params = new URLSearchParams(location.search);
  const digest = params.get('object') || '';
  if (!/^[a-f0-9]{64}$/.test(digest)) throw new Error('Invalid document identifier');
  if (!root.dataset.pilotAllowed.split(' ').includes(digest)) {
    throw new Error('Document is not part of this lane and navigation context');
  }
  const url = new URL(digest + '.md', new URL(root.dataset.documentRoot, location.origin));
  const {front, markdown} = parseDocument(root.dataset.pilotPacked === "true" ? await loadPacked(digest) : await loadMarkdown(url));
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
  const resolveNative = root.dataset.nativeRoot ? createNativeResolver(scope, root.dataset.nativeRoot) : null;
  const content = front.referenceKind === 'native-reference' ? await loadNativeReference(front, resolveNative) : markdown;
  if (front.referenceKind === 'native-reference' && /^[a-f0-9]{40}$/.test(front.nativeUpstreamCommit || '')) {
    root.dataset.nativeUpstreamCommit = front.nativeUpstreamCommit;
  }
  await renderDocument(body, content, 'content/' + route.slice(0, -5) + '.md', scope,
    {hextra: true, nativeBlocks: front.pilotNativeBlocks || [], resolveNative,
      upstreamCommit: front.referenceKind === 'native-reference' ? front.nativeUpstreamCommit : null});
  history.replaceState(null, '', target.href);
  status.remove();
  root.dataset.viewerPending = 'false';
  document.dispatchEvent(new Event('reference:rendered'));
}

render().catch(error => {
  body.replaceChildren();
  status.textContent = 'Reference could not be loaded: ' + error.message;
  root.dataset.viewerPending = 'error';
});
