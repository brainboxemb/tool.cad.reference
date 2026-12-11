{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "view.pick — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-view.pick.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.pick.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/sketch ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/sketch `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "A sketch, by id (#14352): each point-cloud hit also gets `sketch_point` [x, y], where the\npicked point projects straight onto that sketch's plane (sketch coordinates, mm), and\n`off_plane`, its signed distance from the plane along the normal (mm). Headless and in\nthe running app alike.",
  "format": "uint64",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
