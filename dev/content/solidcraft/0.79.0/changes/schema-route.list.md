{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "route.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-route.list.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.list.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/RouteShown/properties/support ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/RouteSupportShown"}, {"type": "null"}], "description": "The route's rounded-edge support: where it sits now, or why it cannot be read."} ` |
| ` /$defs/RouteShown/required ` | ` ["route", "name", "od", "anchors", "lengths", "section", "accepted"] ` | ` ["route", "name", "od", "anchors", "lengths", "section", "support", "accepted"] ` |
| ` /$defs/RouteSupportShown ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /$defs/RouteSupportShown `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A listed route's rounded-edge support: where it sits now, or why it cannot be read.",
  "oneOf": [
    {
      "description": "The support resolves: the occurrence it sits on, by name, the corner's world point\nand directions at the shown placement, and its rounding.",
      "properties": {
        "along": {
          "description": "Across the edge from the support towards the far side, as a world direction at\nthe shown placement. Pass this as `along`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "at": {
          "description": "The corner's world point, in mm, at the shown placement. Pass this as `point`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "normal": {
          "description": "Out of the support face, as a world direction at the shown placement. Pass this\nas `normal`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "occurrence": {
          "description": "The occurrence the support sits on, by name (\"root\" for the root).",
          "type": "string"
        },
        "path": {
          "description": "The exact occurrence path from the root (empty for the root itself). Pass this as\n`occurrence` when giving the support again.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "radius": {
          "description": "The corner's rounding, in mm.",
          "format": "double",
          "type": "number"
        },
        "state": {
          "const": "at",
          "type": "string"
        }
      },
      "required": [
        "state",
        "occurrence",
        "path",
        "at",
        "along",
        "normal",
        "radius"
      ],
      "type": "object"
    },
    {
      "description": "The support is broken: its part was deleted, suppressed, reparented or replaced, or\nthe linked source under it was re-read. The route keeps it until it is re-attached.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "$ref": "#/$defs/RouteAnchorBroken"
        },
        "state": {
          "const": "broken",
          "type": "string"
        }
      },
      "required": [
        "state",
        "reason"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
