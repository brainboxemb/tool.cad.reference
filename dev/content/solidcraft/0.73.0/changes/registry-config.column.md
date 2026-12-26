{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.column — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-config.column.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.column.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "param? \| feature? \| joint? \| material? \| appearance? \| folder? (target name or id); delete?: bool" ` | ` "param? \| feature? \| joint? \| occurrence? (id) \| material? \| appearance? \| folder? (target name or id) \| weld? (weld id); delete?: bool" ` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
