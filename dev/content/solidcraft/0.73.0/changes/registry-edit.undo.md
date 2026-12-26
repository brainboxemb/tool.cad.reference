{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "edit.undo — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-edit.undo.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.undo.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"no parameters → undone: the undo history's label of the step taken back; undone_steps?: how many commands that one step took back, when it grouped more than one. Takes back the latest step of the drawing open when it has focus, otherwise of the model; with a sketch of the model open and nothing done in it, closes the sketch instead (undone: Edit Sketch). Refused with nothing to undo"
```

Native metadata comparison only; runtime compatibility is not verified.
