{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "edit.redo — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-edit.redo.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.redo.md)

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
"no parameters → redone: the undo history's label of the step done again; redone_steps?: how many commands that one step did again, when it grouped more than one. Does again the latest step undone in the drawing open when it has focus, otherwise in the model. Refused with nothing to redo"
```

Native metadata comparison only; runtime compatibility is not verified.
