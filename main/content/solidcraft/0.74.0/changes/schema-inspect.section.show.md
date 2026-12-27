{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.section.show — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-inspect.section.show.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.show.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/add/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/add/description `

**0.73.0**

```json
"Add its planes to the section on show (a plane already there stays as it is) instead of\nreplacing the section."
```

**0.74.0**

```json
"Add instead of replacing. Coincident fixed cuts share a slot. An attached cut shares\na slot only with the same saved plane, since different supports can move apart.\nEach distinct cut counts towards the limit, even when the planes coincide."
```

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/SectionPlaneState/properties/reference ` | **Not present** | ` {"type": ["string", "null"]} ` |
| ` /$defs/SectionPlaneState/properties/stale ` | **Not present** | ` {"description": "Attached planes always report whether this is only their last known location.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
