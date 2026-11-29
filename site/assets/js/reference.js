/* Progressive enhancement of ordinary Goldmark-rendered Markdown. */
(() => {
  const root = document.querySelector('.reference-body');
  const body = root?.querySelector('.reference-markdown');
  if (!body) return;

  // Without JS the native disclosure stays usable at every viewport.
  const sidebar = document.querySelector('.reference-sidebar > details');
  const desktop = matchMedia('(min-width: 901px)');
  const setSidebar = () => { if (sidebar) sidebar.open = desktop.matches; };
  setSidebar();
  desktop.addEventListener('change', setSidebar);

  function revealAnchor() {
    if (!location.hash) return;
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
    const target = document.getElementById(id);
    if (!target || !body.contains(target)) return;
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
    while (cell.firstChild) content.append(cell.firstChild);
    summary.append(preview, action);
    details.append(summary, content);
    cell.append(details);
  }

  if (root.dataset.kind === 'overview') {
    for (const table of body.querySelectorAll('table')) wrapTable(table, 'release-table');
  }

  if (root.dataset.kind === 'catalog') {
    const solid = root.dataset.backend === 'solidcraft';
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
      if (name === 'Input JSON Schema' || name === 'Output JSON Schema') {
        const section = groupHeading(heading, 'section', 'api-section');
        section.id = name.startsWith('Input') ? 'input' : 'output';
      } else if (name === 'Registry metadata') {
        disclosure(heading, 'api-disclosure').id = 'registry';
      } else if (name === 'Version history') {
        groupHeading(heading, 'section', 'api-section').id = 'history';
      } else if (name === 'Native reference text') {
        groupHeading(heading, 'section', 'native-markdown');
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
      if (labels.join('|') === 'Field|Type|Required here|Description / constraints') {
        for (const row of table.querySelectorAll('tbody tr')) {
          const cells = row.cells;
          if (cells.length !== 4) continue;
          const badge = document.createElement('span');
          const required = cells[2].textContent.trim() === 'Yes';
          badge.className = required ? 'required-badge' : 'optional-badge';
          badge.textContent = required ? 'Required' : 'Not required here';
          cells[0].append(document.createElement('br'), badge);
          cells[2].remove();
        }
        table.querySelector('thead tr').cells[2].remove();
        wrapTable(table, 'field-table');
      } else wrapTable(table, 'reference-table');
    }
    if (body.querySelector('#input')) {
      const nav = document.createElement('nav');
      nav.className = 'section-links';
      for (const [id,label] of [['input','Input'],['output','Output'],['registry','Registry'],['history','Version history']]) {
        if (!body.querySelector('#'+id)) continue;
        const a = document.createElement('a');
        a.href = '#'+id; a.textContent = label;
        nav.append(a);
      }
      body.prepend(nav);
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
})();
