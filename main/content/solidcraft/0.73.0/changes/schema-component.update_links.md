{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.update_links — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-component.update_links.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.update_links.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/allow_failing_features ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/allow_failing_features `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Allow linked designs that currently have failing features to update using their surviving\nsolid bodies instead of refusing them, reporting those failing features in `warnings`.\nDefault `false`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
