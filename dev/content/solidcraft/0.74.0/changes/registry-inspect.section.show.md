{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.section.show — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-inspect.section.show.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.show.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"section: a saved section's name; it replaces the section on show, so the planes follow it; add?: bool, add its planes to the section on show instead (a plane already in the section is shown, not added twice; at most 6 planes). One undo step"
```

**0.74.0**

```json
"section: a saved section's name; it replaces the section on show, so the planes follow it; add?: bool, add its planes to the section on show instead (coincident fixed planes share a slot; attached planes share only with the same saved source; at most 6 planes). One undo step"
```

Native metadata comparison only; runtime compatibility is not verified.
