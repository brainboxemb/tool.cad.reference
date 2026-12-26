{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "occurrence.ground — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-occurrence.ground.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.ground.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Position", "in_menu": false, "label": "Ground", "tab": "Assemble"}, {"group": "Position", "in_menu": false, "label": "Ground", "tab": "Assemble Mode"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"occurrence; grounded?: bool (default toggles) → grounded; transform: placement within its parent; moved: names of occurrences whose world placement changed; errors, conflicts: joint issues in the assembly solve"
```

**0.73.0**

```json
"occurrence; path?: exact placement (only checked); grounded?: bool (default toggles) → grounded; transform: placement within its parent; moved: names of occurrences whose world placement changed; errors, conflicts: joint issues in the assembly solve"
```

Native metadata comparison only; runtime compatibility is not verified.
