/* Progressive enhancement of ordinary Goldmark-rendered Markdown. */
(() => {
  function enhanceReference() {
  const root = document.querySelector('.reference-body');
  const body = root?.querySelector('.reference-markdown');
  if (!body || root.dataset.viewerPending === 'true' || root.dataset.viewerPending === 'error' || root.dataset.enhanced === 'true') return;
  root.dataset.enhanced = 'true';

  // Without JS the native disclosure stays usable at every viewport.
  const sidebar = document.querySelector('.reference-sidebar > details');
  const desktop = matchMedia('(min-width: 901px)');
  const setSidebar = () => { if (sidebar) sidebar.open = desktop.matches; };
  setSidebar();
  desktop.addEventListener('change', setSidebar);

  const nativeNotice = root.dataset.kind === 'native-reference' ? document.createElement('p') : null;
  if (nativeNotice) {
    nativeNotice.hidden = true;
    nativeNotice.setAttribute('role', 'status');
    nativeNotice.className = 'native-anchor-notice';
    body.before(nativeNotice);
  }
  function revealAnchor() {
    if (nativeNotice) nativeNotice.hidden = true;
    if (!location.hash) return;
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
    const target = document.getElementById(id);
    if (!target || !body.contains(target)) {
      if (nativeNotice) {
        nativeNotice.textContent = 'The captured native reference does not resolve this fragment: #' + id +
          '. The full version-specific text is shown below; no replacement target has been inferred.';
        const commit = root.dataset.nativeUpstreamCommit;
        if (/^[a-f0-9]{40}$/.test(commit || '')) {
          const upstream = document.createElement('a');
          upstream.href = 'https://github.com/mitcad/Mitcad/blob/' + commit +
            '/core/model-api/src/commands.md#' + encodeURIComponent(id);
          upstream.textContent = 'Inspect the recorded upstream source';
          nativeNotice.append(' ', upstream, '.');
        }
        nativeNotice.hidden = false;
        nativeNotice.scrollIntoView({block: 'start'});
      }
      return;
    }
    for (let node = target; node && node !== body; node = node.parentElement) {
      if (node.tagName === 'DETAILS') node.open = true;
    }
    const heading = target.closest('h2,h3,h4,h5,h6') || target;
    requestAnimationFrame(() => heading.scrollIntoView({block: 'start', behavior: 'instant'}));
  }
  window.addEventListener('hashchange', revealAnchor);
  body.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (!link || !link.hash || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    if (!document.getElementById(decodeURIComponent(link.hash.slice(1)))) return;
    event.preventDefault();
    if (location.hash !== link.hash) history.pushState(null, '', link.hash);
    revealAnchor();
  });

  function groupHeading(heading, tag, className) {
    const group = document.createElement(tag);
    group.className = className;
    const level = Number(heading.tagName.slice(1));
    heading.before(group);
    group.append(heading);
    while (group.nextElementSibling) {
      const next = group.nextElementSibling;
      if (/^H[1-6]$/.test(next.tagName) && Number(next.tagName.slice(1)) <= level) break;
      group.append(next);
    }
    return group;
  }

  function disclosure(heading, className) {
    const group = groupHeading(heading, 'details', className);
    const summary = document.createElement('summary');
    summary.textContent = heading.textContent;
    const anchor = heading.id || heading.querySelector("[id]")?.id;
    if (anchor) group.id = anchor;
    heading.remove();
    group.prepend(summary);
    return group;
  }

  function wrapTable(table, className) {
    const wrapper = document.createElement('div');
    wrapper.className = 'table-scroll';
    table.classList.add(className);
    table.before(wrapper);
    wrapper.append(table);
  }

  // This is a visual projection of prose, not a parameter grammar.
  // Keep every character and avoid breaks inside bracketed or quoted values.
  function parameterClauses(full) {
    const stack = [];
    const closing = {'(': ')', '[': ']', '{': '}'};
    let quote = '', start = 0;
    const parts = [];
    for (let i = 0; i < full.length; i++) {
      const ch = full[i];
      if (quote) {
        if (ch === '\\' && quote === '"') i++;
        else if (ch === quote) quote = '';
        continue;
      }
      if (ch === '"' || ch === '“') {
        quote = ch === '“' ? '”' : ch;
        continue;
      }
      if (closing[ch]) {
        stack.push(closing[ch]);
        continue;
      }
      if (stack.length && ch === stack[stack.length - 1]) {
        stack.pop();
        continue;
      }
      if (stack.length) continue;
      const sentence = /[.!?]/.test(ch) && /^\s+[A-Z]/.test(full.slice(i + 1));
      if ((ch === ';' || sentence) && full.slice(i + 1).trim()) {
        parts.push(full.slice(start, i + 1));
        start = i + 1;
      }
    }
    parts.push(full.slice(start));
    return parts;
  }

  function readableParameters(full) {
    const block = document.createElement('div');
    block.className = 'parameter-clauses';
    for (const part of parameterClauses(full)) {
      const line = document.createElement('span');
      line.className = 'parameter-clause';
      const head = part.match(/^(\s*)([A-Za-z_][\w.]*\??:)/);
      if (head) {
        const name = document.createElement('strong');
        name.className = 'parameter-name';
        name.textContent = head[2];
        line.append(document.createTextNode(head[1]), name,
                    document.createTextNode(part.slice(head[0].length)));
      } else {
        line.textContent = part;
      }
      block.append(line);
    }
    return block;
  }

  // Keep the original text in the DOM for expanded reading and full-text search.
  function compactParameterSummary(row) {
    const cell = row.cells[2];
    if (!cell) return;
    row.dataset.searchText = row.textContent.toLowerCase();
    const full = cell.textContent.trim();
    if (full.length <= 120) return;
    const details = document.createElement('details');
    details.className = 'parameter-summary';
    const summary = document.createElement('summary');
    const preview = document.createElement('span');
    preview.className = 'parameter-preview';
    // Avoid cutting through the middle of a word where a useful boundary exists.
    const cut = full.lastIndexOf(' ', 120);
    preview.textContent = full.slice(0, cut > 60 ? cut : 120) + '…';
    const action = document.createElement('span');
    action.className = 'parameter-action';
    const command = row.cells[0].textContent.trim();
    const setLabel = () => {
      action.textContent = details.open ? 'Less' : 'More';
      summary.setAttribute('aria-label', (details.open ? 'Collapse' : 'Expand') + ' parameter summary for ' + command);
    };
    details.addEventListener('toggle', setLabel);
    setLabel();
    const content = document.createElement('div');
    content.className = 'parameter-full';
    // Registry table cells contain plain native prose; the projection keeps its text verbatim.
    content.append(readableParameters(cell.textContent));
    cell.replaceChildren();
    summary.append(preview, action);
    details.append(summary, content);
    cell.append(details);
  }

  if (root.dataset.kind === 'native-reference') {
    for (const table of body.querySelectorAll('table')) wrapTable(table, 'reference-table');
  }

  if (root.dataset.kind === 'overview') {
    for (const table of body.querySelectorAll('table')) wrapTable(table, 'release-table');
  }

  if (root.dataset.kind === 'catalog') {
    const solid = root.dataset.backend === 'solidcraft';
    if (solid) {
      const gaps = [...body.children].find(e => e.tagName === 'H2' && e.textContent.trim().startsWith('Schema gaps ('));
      if (gaps) {
        const section = disclosure(gaps, 'api-disclosure');
        section.id = 'schema-gaps';
        section.querySelectorAll('table').forEach(t => wrapTable(t, 'reference-table'));
      }
    }
    const headings = [...body.children].filter(e => e.tagName === (solid ? 'H3' : 'H2'));
    const groups = headings.map(heading => {
      const name = heading.textContent.split(' (')[0].trim();
      const group = groupHeading(heading, 'section', 'group');
      group.dataset.namespace = name;
      if (!solid) group.id = 'category-' + name.toLowerCase();
      if (solid) {
        group.querySelectorAll('tbody tr').forEach(row => {
          row.classList.add('command');
          compactParameterSummary(row);
        });
        group.querySelectorAll('table').forEach(t => wrapTable(t, 'catalog-table'));
      } else {
        group.querySelectorAll(':scope > ul').forEach(ul => {
          ul.classList.add('native-catalog');
          ul.querySelectorAll(':scope > li').forEach(li => li.classList.add('entry'));
        });
      }
      return group;
    });
    const commands = [...body.children].find(e => e.tagName === 'H2' && e.textContent.trim() === 'Command registry');
    if (commands) commands.id = 'commands';
    const filter = document.getElementById('filter');
    const ns = document.getElementById('namespace');
    const requested = new URLSearchParams(location.search).get('namespace');
    if (ns && requested && [...ns.options].some(o => o.value === requested)) ns.value = requested;
    function apply() {
      const q = filter.value.trim().toLowerCase();
      let total = 0;
      for (const group of groups) {
        let count = 0;
        group.querySelectorAll(solid ? '.command' : '.entry').forEach(row => {
          row.hidden = !!(ns?.value && ns.value !== group.dataset.namespace) || !(row.dataset.searchText ?? row.textContent.toLowerCase()).includes(q);
          if (!row.hidden) count++;
        });
        group.hidden = !count;
        total += count;
      }
      document.getElementById('result-count').textContent = total + ' matching entries';
    }
    filter.addEventListener('input', apply);
    ns?.addEventListener('change', apply);
    apply();
  }

  if (root.dataset.kind === 'command') {
    for (const heading of [...body.children].filter(e => e.tagName === 'H2')) {
      const name = heading.textContent.trim();
      const schemaSections = {
        'Input JSON Schema': 'input',
        'Output JSON Schema': 'output',
        'Native command JSON Schema': 'native-schema',
        'MCP inputSchema': 'input',
        'MCP outputSchema': 'output'
      };
      if (Object.hasOwn(schemaSections, name)) {
        const section = groupHeading(heading, 'section', 'api-section');
        section.id = schemaSections[name];
      } else if (name === 'Derived parameter reference') {
        groupHeading(heading, 'section', 'api-section').id = 'parameter-reference';
      } else if (name === 'Registry metadata') {
        const registry = disclosure(heading, 'api-disclosure');
        registry.id = 'registry';
        const raw = registry.querySelector('code.language-text');
        const codeBlock = raw?.closest('.hextra-code-block');
        if (raw && codeBlock) {
          const formatted = readableParameters(raw.textContent);
          formatted.classList.add('parameter-reading');
          codeBlock.before(formatted);
          const exact = document.createElement('details');
          exact.className = 'api-disclosure raw-parameter-summary';
          const title = document.createElement('summary');
          title.textContent = 'Exact native parameter text';
          codeBlock.before(exact);
          exact.append(title, codeBlock);
        }
      } else if (name === 'Version history') {
        groupHeading(heading, 'section', 'api-section').id = 'history';
      } else if (name === 'Native reference text') {
        groupHeading(heading, 'section', 'native-markdown').id = 'native-reference';
      }
    }
    for (const heading of [...body.querySelectorAll('h3')]) {
      const name = heading.textContent.trim();
      if (name.startsWith('Structure:')) disclosure(heading, 'api-disclosure nested-schema');
      else if (name === 'Referenced types') disclosure(heading, 'api-disclosure');
      else if (name.startsWith('Exact ')) disclosure(heading, 'api-disclosure raw-schema');
    }
    for (const table of body.querySelectorAll('table')) {
      const labels = [...table.querySelectorAll('th')].map(th => th.textContent.trim());
      const separate = labels.join('|') === 'Field|Type|Required here|Description|Constraints';
      if (separate || labels.join('|') === 'Field|Type|Required here|Description / constraints') {
        for (const row of table.querySelectorAll('tbody tr')) {
          const cells = row.cells;
          if (cells.length !== (separate ? 5 : 4)) continue;
          const badge = document.createElement('span');
          const required = cells[2].textContent.trim() === 'Yes';
          badge.className = required ? 'required-badge' : 'optional-badge';
          badge.textContent = required ? 'Required' : 'Optional';
          badge.title = required ? 'Required in this object' : 'Not required in this object';
          cells[0].append(document.createElement('br'), badge);
          if (separate) {
            cells[4].classList.add('field-constraints');
            if (!cells[4].textContent.trim()) cells[4].classList.add('field-constraints-empty');
          }
          cells[2].remove();
        }
        table.querySelector('thead tr').cells[2].remove();
        if (separate) table.classList.add('field-table-separated');
        wrapTable(table, 'field-table');
      } else wrapTable(table, 'reference-table');
    }
    // Scope links to the current input/output/native section. Goldmark may
    // suffix duplicate heading IDs, so use the actual disclosure ID.
    for (const section of body.querySelectorAll('.api-section')) {
      const structures = new Map();
      for (const details of section.querySelectorAll(':scope > .nested-schema')) {
        const name = details.querySelector('summary')?.textContent.trim();
        if (details.id && name?.startsWith('Structure: ')) {
          structures.set(name.slice('Structure: '.length).trim(), details.id);
        }
      }
      for (const row of section.querySelectorAll(':scope > .table-scroll > .field-table > tbody > tr')) {
        const field = row.cells[0]?.querySelector('code')?.textContent.trim();
        const target = structures.get(field);
        if (!target) continue;
        const link = document.createElement('a');
        link.className = 'field-structure-link';
        link.href = '#' + target;
        link.textContent = 'Structure';
        link.setAttribute('aria-label', 'View structure of ' + field);
        row.cells[0].append(document.createElement('br'), link);
      }
    }
    {
      const nav = document.createElement('nav');
      nav.className = 'section-links';
      nav.setAttribute('aria-label', 'Jump to API sections');
      for (const [id,label] of [['input','Input'],['parameter-reference','Parameters'],['output','Output'],['native-schema','Schema'],
                                ['native-reference','Native reference'],['registry','Registry'],['history','Version history']]) {
        if (!body.querySelector('#'+id)) continue;
        const a = document.createElement('a');
        a.href = '#'+id; a.textContent = label;
        nav.append(a);
      }
      if (nav.childElementCount) body.prepend(nav);
    }
  }
  if (root.dataset.kind === 'changes') {
    const nav = document.createElement('nav');
    nav.className = 'section-links change-links';
    nav.setAttribute('aria-label', 'Jump to version changes');
    for (const heading of [...body.children].filter(e => e.tagName === 'H3')) {
      const label = heading.textContent.trim();
      const group = disclosure(heading, 'api-disclosure change-group');
      // Keep nonempty command lists directly visible; users can collapse them.
      group.open = !label.endsWith('(0)');
      if (group.open) {
        const match = label.match(/^(Registry|Typed schema): (added|removed|changed) /);
        if (match) {
          const anchor = group.id || match[1].toLowerCase().replace(' ', '-') + '-' + match[2];
          group.id = anchor;
          const link = document.createElement('a');
          link.href = '#' + anchor;
          link.textContent = label;
          nav.append(link);
        }
      }
      for (const table of group.querySelectorAll('table')) wrapTable(table, 'change-table');
    }
    if (nav.childElementCount) body.prepend(nav);
  }
  if (root.dataset.kind === 'change-detail') {
    for (const table of body.querySelectorAll('table')) {
      const headers = [...table.querySelectorAll('thead th')].map(th => th.textContent.trim());
      for (const row of table.querySelectorAll('tbody tr')) {
        [...row.cells].forEach((cell, index) => {
          const label = document.createElement('span');
          label.className = 'change-cell-label';
          label.setAttribute('aria-hidden', 'true');
          label.textContent = headers[index] || '';
          cell.prepend(label);
        });
      }
      wrapTable(table, 'change-table');
    }
  }
  revealAnchor();
  }
  document.addEventListener('reference:rendered', enhanceReference);
  enhanceReference();
})();
