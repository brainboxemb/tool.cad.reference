{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "library.entry.favorite — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-library.entry.favorite.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/library.entry.favorite.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/entry/description ` | `` "The entry's id, `<library id>/<entry id>`. Only an entry the session's libraries can use is\nstarred; any star can be taken away." `` | `` "The entry's id, `<library id>/<entry id>`. Only an entry the session's libraries can use is\nstarred. Any material's star can be taken away; an appearance's only while its entry can be\nread, since it is kept by the look." `` |

Native metadata comparison only; runtime compatibility is not verified.
