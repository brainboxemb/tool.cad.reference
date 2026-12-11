{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-route.list.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.list.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/RouteAcceptedListed ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteAnchorShown/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/RouteShown/properties/accepted ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/RouteAcceptedListed"}, {"type": "null"}], "description": "The installation the user accepted, or `null`: none was (the solve starts cold)."} `` |
| ` /$defs/RouteShown/properties/lengths ` | **Not present** | `` {"description": "The cable's length on each span, in mm, or `null`: the route is a path.", "items": {"format": "double", "type": "number"}, "type": ["array", "null"]} `` |
| ` /$defs/RouteShown/required ` | ` ["route", "name", "od", "anchors"] ` | ` ["route", "name", "od", "anchors", "lengths", "accepted"] ` |

#### Value pair 1: ` /$defs/RouteAcceptedListed `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "An accepted installation, as `route.list` reads it back.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "length_mm": {
      "description": "Its whole length, in mm.",
      "format": "double",
      "type": "number"
    },
    "spans": {
      "description": "How many spans its centreline lists.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "spans",
    "length_mm"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/RouteAnchorShown/oneOf `

**0.57.0**

```json
[
  {
    "description": "The anchor resolves: the occurrence it sits on, by name, and its world point.",
    "properties": {
      "anchor": {
        "description": "The anchor's place in the route's list (0 first).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "at": {
        "description": "The anchor's world point, in mm, at the shown placement. Pass this as `point`.",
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
      "occurrence": {
        "description": "The occurrence the anchor sits on, by name (\"root\" for the root).",
        "type": "string"
      },
      "path": {
        "description": "The exact occurrence path from the root (empty for the root itself). Pass this as\n`occurrence` when creating or editing a route from these anchors.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "radius": {
        "description": "The anchor's own bend radius in mm, or `null` if none was given.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "round": {
        "description": "Whether the cable may round past this corner instead of passing through it.",
        "type": "boolean"
      },
      "state": {
        "const": "at",
        "type": "string"
      }
    },
    "required": [
      "state",
      "anchor",
      "occurrence",
      "path",
      "at",
      "radius",
      "round"
    ],
    "type": "object"
  },
  {
    "description": "The anchor is broken: its part was deleted, suppressed, reparented or replaced, or the\nlinked source under it was re-read. The route keeps it until it is re-attached.",
    "properties": {
      "anchor": {
        "description": "The anchor's place in the route's list (0 first).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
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
      "anchor",
      "reason"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "description": "The anchor resolves: the occurrence it sits on, by name, and its world point.",
    "properties": {
      "anchor": {
        "description": "The anchor's place in the route's list (0 first).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "at": {
        "description": "The anchor's world point, in mm, at the shown placement. Pass this as `point`.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "direction": {
        "description": "The cable's direction at the anchor, as a world direction at the shown placement,\nor `null`: none was given. Pass this as `direction`.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrence": {
        "description": "The occurrence the anchor sits on, by name (\"root\" for the root).",
        "type": "string"
      },
      "path": {
        "description": "The exact occurrence path from the root (empty for the root itself). Pass this as\n`occurrence` when creating or editing a route from these anchors.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "radius": {
        "description": "The anchor's own bend radius in mm, or `null` if none was given.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "round": {
        "description": "Whether the cable may round past this corner instead of passing through it.",
        "type": "boolean"
      },
      "slides": {
        "description": "Whether the cable slides through the anchor instead of being tied there.",
        "type": "boolean"
      },
      "state": {
        "const": "at",
        "type": "string"
      }
    },
    "required": [
      "state",
      "anchor",
      "occurrence",
      "path",
      "at",
      "radius",
      "round",
      "direction",
      "slides"
    ],
    "type": "object"
  },
  {
    "description": "The anchor is broken: its part was deleted, suppressed, reparented or replaced, or the\nlinked source under it was re-read. The route keeps it until it is re-attached.",
    "properties": {
      "anchor": {
        "description": "The anchor's place in the route's list (0 first).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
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
      "anchor",
      "reason"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
