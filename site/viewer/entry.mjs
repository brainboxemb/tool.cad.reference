const entry = document.getElementById('open-reference');
const target = new URL(entry.href);
target.searchParams.set('query', location.search);
target.hash = location.hash;
location.replace(target.href);
