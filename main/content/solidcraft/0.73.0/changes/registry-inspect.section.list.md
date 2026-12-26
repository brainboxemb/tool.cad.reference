{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.section.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.section.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.list.md)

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
"no parameters → sections: [{name, planes: [{id, origin, normal, hidden, slice?}], hatch}], the saved sections in the order they were made; shown: the name of the saved section that is on show exactly as saved (its planes shown and hidden, their slices and its hatch), or null, which it is also while the Analysis folder is hidden"
```

Native metadata comparison only; runtime compatibility is not verified.
