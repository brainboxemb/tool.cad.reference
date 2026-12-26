{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.rename.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.rename.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warning ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/warning `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A warning when `view.apply` turns to a standard view or the Home view first for the new\nname, so the renamed view cannot be restored by its name (#30302); left out when the name\nis the view's own.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
