{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.section.show — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-inspect.section.show.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/inspect.section.show.md)

[Current command](../commands/inspect.section.show.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /description ` | `` "Show a saved section in place of the one on show (`inspect.section.show`)." `` | `` "Show a saved section (`inspect.section.show`): in place of the one on show, or with `add`\nbeside the planes on show." `` |
| ` /properties/add ` | **Not present** | ` {"description": "Add its planes to the section on show (a plane already there stays as it is) instead of\nreplacing the section.", "type": ["boolean", "null"]} ` |
| ` /title ` | ` "SectionNamedParams" ` | ` "SectionShowParams" ` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/SectionPlaneState/properties/slice ` | **Not present** | ` {"description": "A slice's thickness.", "format": "double", "type": ["number", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
