import MarkdownIt from './markdown-it.mjs';

const root = document.querySelector('[data-pilot-object]');
const body = document.getElementById('document');
const status = document.getElementById('status');
const scope = new URL(root.dataset.scope, location.origin);
const parser = new MarkdownIt({html: false, linkify: false, typographer: false});
// A reference document cannot introduce executable HTML or remote image requests.
parser.disable('image');

async function load(url, type) {
  const response = await fetch(url, {credentials: 'same-origin'});
  if (!response.ok) throw new Error('HTTP ' + response.status);
  return response[type]();
}

function resolveLink(href) {
  // The build validates the public URL convention for every generated document.
  if (!/^[a-zA-Z0-9_./-]+$/.test(href) || href.startsWith('/')) return href;
  const source = new URL(root.dataset.source, scope);
  const target = new URL(href, source);
  if (!target.pathname.startsWith(scope.pathname)) return href;
  const path = target.pathname.slice(scope.pathname.length);
  if (!path.startsWith('content/')) return target.href;
  const document = path.slice('content/'.length);
  if (document.endsWith('/_index.md') || document === '_index.md') {
    return new URL(document.slice(0, -'_index.md'.length), scope).href;
  }
  if (document.endsWith('.md')) {
    return new URL(document.slice(0, -3) + '.html', scope).href;
  }
  return href;
}

function headingIds() {
  const used = new Set();
  for (const heading of body.querySelectorAll('h1,h2,h3,h4,h5,h6')) {
    const base = heading.textContent.trim().toLowerCase()
      .replace(/[^\p{L}\p{N}\s_-]/gu, '').replace(/\s+/g, '-');
    let id = base, index = 1;
    while (used.has(id)) id = base + '-' + index++;
    used.add(id);
    heading.id = id;
  }
}

async function render() {
  const raw = await load(root.dataset.pilotObject, 'text');
  const boundary = raw.indexOf('\n\n');
  if (boundary < 0) throw new Error('Missing document front matter');
  JSON.parse(raw.slice(0, boundary));
  // Markdown-it disables raw HTML and rejects unsafe link protocols by default.
  body.innerHTML = parser.render(raw.slice(boundary + 2));
  for (const a of body.querySelectorAll('a[href]')) {
    a.setAttribute('href', resolveLink(a.getAttribute('href')));
  }
  headingIds();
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
