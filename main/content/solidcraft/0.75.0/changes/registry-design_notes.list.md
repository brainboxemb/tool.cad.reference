{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "design_notes.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-design_notes.list.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/design_notes.list.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"no parameters → on, entries: [{id, at: ms since 1970 UTC, agent, request, text, added, edited, deleted: [feature ids], parameters: [{name, from?, from_unit?, to?, to_unit?}]}], oldest first"
```

**0.75.0**

```json
"no parameters → on, entries: [{id, at: ms since 1970 UTC, agent, request, text, added, edited, deleted: [feature ids], about: [feature ids it names without changing them], parameters: [{name, from?, from_unit?, to?, to_unit?}]}], oldest first"
```

Native metadata comparison only; runtime compatibility is not verified.
