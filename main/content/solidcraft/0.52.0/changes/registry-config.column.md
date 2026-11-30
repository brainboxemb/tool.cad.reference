{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.column — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-config.column.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.column.md)

[Current command](../commands/config.column.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` params ` | ` "param? \| feature? \| material? \| appearance? (target name); delete?: bool" ` | ` "param? \| feature? \| joint? \| material? \| appearance? \| folder? (target name or id); delete?: bool" ` |

Native metadata comparison only; runtime compatibility is not verified.
