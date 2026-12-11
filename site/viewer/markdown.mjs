import MarkdownIt from './markdown-it.mjs';
import {installNativeBlocks} from './native.mjs';

const parser = new MarkdownIt({html: false, linkify: false, typographer: false});
parser.disable('image');

export async function loadMarkdown(url) {
  const response = await fetch(url, {credentials: 'same-origin'});
  if (!response.ok) throw new Error('HTTP ' + response.status);
  return response.text();
}

export function parseDocument(raw) {
  const boundary = raw.indexOf('\n\n');
  if (boundary < 0) throw new Error('Missing document front matter');
  return {front: JSON.parse(raw.slice(0, boundary)), markdown: raw.slice(boundary + 2)};
}

export function resolveLink(href, sourcePath, scope, upstreamCommit = null) {
  const match = /^([a-zA-Z0-9_./-]+)(#.*)?$/.exec(href);
  if (!match || href.startsWith('/')) return href;
  const [, relative, fragment = ''] = match;
  if (upstreamCommit && /^[a-f0-9]{40}$/.test(upstreamCommit) && relative.startsWith('../')) {
    const upstream = new URL('https://github.com/mitcad/Mitcad/blob/' + upstreamCommit + '/');
    const target = new URL(relative + fragment, new URL('core/model-api/src/commands.md', upstream));
    return target.pathname.startsWith(upstream.pathname) ? target.href : href;
  }
  const source = new URL(sourcePath, scope);
  const target = new URL(relative, source);
  if (!target.pathname.startsWith(scope.pathname)) return href;
  const path = target.pathname.slice(scope.pathname.length);
  if (!path.startsWith('content/')) return target.href + fragment;
  const document = path.slice('content/'.length);
  if (document.endsWith('/_index.md') || document === '_index.md') {
    return new URL(document.slice(0, -'_index.md'.length), scope).href + fragment;
  }
  if (document.endsWith('.md')) {
    return new URL(document.slice(0, -3) + '.html', scope).href + fragment;
  }
  return href;
}

function headingIds(body) {
  const used = new Set();
  for (const heading of body.querySelectorAll('h1,h2,h3,h4,h5,h6')) {
    // Match the pinned Hugo Goldmark github ID character rules, including
    // individual spaces, Unicode letters/digits, and the empty-heading fallback.
    const base = [...heading.textContent.trim()].map(ch =>
      ch === ' ' || ch === '-' ? '-' : /[\p{L}\p{Nd}_]/u.test(ch) ? ch.toLowerCase() : ''
    ).join('') || 'heading';
    let id = base, index = 1;
    while (used.has(id)) id = base + '-' + index++;
    used.add(id);
    heading.id = id;
  }
}

export async function renderDocument(body, markdown, sourcePath, scope, {hextra = false, nativeBlocks = [], resolveNative = null, upstreamCommit = null} = {}) {
  // The parser rejects unsafe link protocols and treats raw HTML as text.
  body.innerHTML = parser.render(markdown);
  const links = [...body.querySelectorAll('a[href]')];
  for (const a of links) {
    a.setAttribute('href', resolveLink(a.getAttribute('href'), sourcePath, scope, upstreamCommit));
  }
  if (resolveNative) {
    await Promise.all(links.map(async a => {
      const original = new URL(a.href, scope);
      const target = await resolveNative(original);
      if (target.href !== original.href) a.href = target.href;
    }));
  }
  headingIds(body);
  if (hextra) {
    // Match the existing reference enhancement's code-block boundary.
    for (const pre of body.querySelectorAll('pre')) {
      const wrapper = document.createElement('div');
      wrapper.className = 'hextra-code-block';
      pre.before(wrapper);
      wrapper.append(pre);
    }
  }
  await installNativeBlocks(body, nativeBlocks, scope, resolveNative);
}
