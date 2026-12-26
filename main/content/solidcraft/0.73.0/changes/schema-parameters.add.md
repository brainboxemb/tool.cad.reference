{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.add.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.add.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/name/description ` | `` "The new parameter's name: a letter or `_`, then letters, digits or `_`; not a unit's,\nfunction's or constant's name, nor another parameter's." `` | ` "A free user name or an existing namespace followed by a dot and a free name.\nEach segment starts with a letter or underscore. Reserved words and\nqualified coordinate suffixes .x and .y are unavailable." ` |

Native metadata comparison only; runtime compatibility is not verified.
