{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "generator.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-generator.insert.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/generator.insert.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/generator/description ` | ` "The generator: an installed package's id, or the path of its folder." ` | `` "The generator: an installed package's id, or the path of its folder. Omit with `code` to\npick the installed generator whose prefixes match the code." `` |
| ` /properties/generator/type ` | ` "string" ` | ` ["string", "null"] ` |
| ` /required ` | ` ["generator"] ` | **Not present** |

Native metadata comparison only; runtime compatibility is not verified.
