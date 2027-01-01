{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "file.new — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-file.new.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.new.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"name?; new_tab?: bool (true opens the design in a tab of its own after the active one and shows it, so the design that was open stays open and every later command acts on the new one; default false: the active design is replaced and its unsaved changes are lost, with no Undo; the desktop window only) → name, document_id"
```

**0.79.0**

```json
"name?; new_tab?: bool (true opens the design in a tab of its own after the active one and shows it, so the design that was open stays open and every later command acts on the new one; the desktop window only; default false: the active design is replaced, but in the desktop window one with unsaved changes stays open and the new design gets a tab of its own; the command line and headless servers hold one design, so there unsaved changes are lost, with no Undo) → name, document_id; kept_open {document_id, name} names the design left open"
```

Native metadata comparison only; runtime compatibility is not verified.
