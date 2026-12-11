// Resolve the optional content-addressed native delivery interface.
// Old native URLs are not aliases in this explicitly incompatible experiment.
export function createNativeResolver(scope, assetRoot) {
  const root = new URL(assetRoot, location.origin);
  if (root.origin !== scope.origin || !scope.pathname.startsWith(root.pathname)) {
    throw new Error('Invalid shared native root');
  }
  const manifests = new Map();
  return async function resolveNative(url) {
    if (url.origin !== scope.origin || !url.pathname.startsWith(scope.pathname)) return url;
    const relative = url.pathname.slice(scope.pathname.length);
    const match = /^(solidcraft|mitcad)\/(\d+\.\d+\.\d+)\/([A-Za-z0-9_./-]+)$/.exec(relative);
    if (!match || relative.endsWith('/') || relative.endsWith('.html')) return url;
    const [, backend, version, path] = match;
    if (path.split('/').includes('..')) throw new Error('Invalid native path');
    const key = backend + '/' + version;
    if (!manifests.has(key)) {
      const request = fetch(new URL('_native-manifests/' + key + '.json', scope)).then(async response => {
        if (!response.ok) throw new Error('Native manifest unavailable');
        const manifest = await response.json();
        if (manifest.format !== 1 || manifest.backend !== backend || manifest.version !== version) {
          throw new Error('Native manifest identity mismatch');
        }
        return manifest.files;
      });
      manifests.set(key, request);
    }
    const records = await manifests.get(key);
    if (!Object.hasOwn(records, path)) throw new Error('Native record missing from manifest: ' + relative);
    const {object, sha256, bytes} = records[path];
    if (!/^[a-f0-9]{64}$/.test(sha256) || !Number.isSafeInteger(bytes) || bytes < 0 ||
        !new RegExp('^_native/objects/' + sha256.slice(0, 2) + '/' + sha256 + '\\.(json|md|txt|bin)$').test(object)) {
      throw new Error('Invalid native object descriptor');
    }
    const target = new URL(object, root);
    target.hash = url.hash;
    target.search = url.search;
    if (target.origin !== scope.origin || !target.pathname.startsWith(root.pathname)) {
      throw new Error('Native object escapes shared root');
    }
    return target;
  };
}

// Present exact native byte ranges; never round numbers through JavaScript JSON.
export async function installNativeBlocks(body, descriptors, scope, resolveNative = null) {
  if (!descriptors.length) return;
  const cache = new Map();
  const loaders = new Map();
  const links = [...body.querySelectorAll('a[title^="cad-reference-native:"]')];
  if (links.length !== descriptors.length) throw new Error('Native block coverage mismatch');

  function fetchBytes(url) {
    if (!cache.has(url)) {
      const promise = fetch(url, {credentials: 'same-origin'}).then(response => {
        if (!response.ok) throw new Error('HTTP ' + response.status);
        return response.arrayBuffer();
      }).catch(error => {
        cache.delete(url);
        throw error;
      });
      cache.set(url, promise);
    }
    return cache.get(url);
  }

  for (const link of links) {
    const index = Number(link.title.slice('cad-reference-native:'.length));
    const descriptor = descriptors[index];
    if (!Number.isInteger(index) || !descriptor || loaders.has(index)) {
      throw new Error('Invalid native block identifier');
    }
    const {source, offset, length, sha256} = descriptor;
    if (typeof source !== 'string' || !/^[A-Za-z0-9_./-]+\.json$/.test(source) ||
        source.startsWith('/') || source.split('/').includes('..') ||
        !Number.isSafeInteger(offset) || offset < 0 ||
        !Number.isSafeInteger(length) || length <= 0 ||
        !Number.isSafeInteger(offset + length) || !/^[a-f0-9]{64}$/.test(sha256)) {
      throw new Error('Invalid native block range');
    }
    const original = new URL(source, scope);
    if (original.origin !== location.origin || !original.pathname.startsWith(scope.pathname)) {
      throw new Error('Native block source escapes its lane');
    }
    const url = resolveNative ? await resolveNative(original) : original;
    if (url.origin !== location.origin || url.href !== link.href) {
      throw new Error('Native block source does not match the lane');
    }
    const paragraph = link.parentElement;
    if (paragraph.tagName !== 'P' || paragraph.childElementCount !== 1) {
      throw new Error('Native block marker must be an isolated paragraph');
    }
    const wrapper = document.createElement('div');
    wrapper.className = 'native-block';
    wrapper.dataset.nativeBlock = String(index);
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = 'Load exact JSON';
    const pre = document.createElement('pre');
    pre.hidden = true;
    const code = document.createElement('code');
    code.className = 'language-json';
    pre.append(code);
    const status = document.createElement('span');
    status.setAttribute('role', 'status');
    link.removeAttribute('title');
    paragraph.replaceWith(wrapper);
    wrapper.append(link, button, status, pre);

    async function load() {
      if (wrapper.dataset.loaded === 'true' || button.disabled) return;
      button.disabled = true;
      status.textContent = 'Loading exact native JSON…';
      try {
        const bytes = new Uint8Array(await fetchBytes(url.href));
        if (offset + length > bytes.length) throw new Error('Native source is shorter than expected');
        const selected = bytes.subarray(offset, offset + length);
        if (!globalThis.crypto?.subtle) throw new Error('Secure context required for integrity verification');
        const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', selected));
        const actual = Array.from(digest, value => value.toString(16).padStart(2, '0')).join('');
        if (actual !== sha256) throw new Error('Native source digest mismatch');
        code.textContent = new TextDecoder('utf-8', {fatal: true}).decode(selected);
        pre.hidden = false;
        button.hidden = true;
        status.textContent = '';
        wrapper.dataset.loaded = 'true';
      } catch (error) {
        status.textContent = 'Native JSON could not be loaded: ' + error.message;
      } finally {
        button.disabled = false;
      }
    }
    loaders.set(index, {wrapper, load});
    button.addEventListener('click', load);
  }

  // Existing Hextra disclosure enhancement wraps the exact schema sections after
  // rendering. Load only when the nearest enclosing disclosure is opened.
  body.addEventListener('toggle', event => {
    if (event.target.tagName !== 'DETAILS' || !event.target.open) return;
    for (const {wrapper, load} of loaders.values()) {
      if (wrapper.closest('details') === event.target) load();
    }
  }, true);
}
