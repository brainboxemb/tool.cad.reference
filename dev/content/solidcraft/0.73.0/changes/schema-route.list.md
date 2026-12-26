{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "route.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-route.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.list.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RouteAnchorShown/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteSectionParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/RouteShown/properties/section ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/RouteSectionParam"}, {"type": "null"}], "description": "The cable's cross-section when it is flat, or `null`: a round cable of `od`."} `` |
| ` /$defs/RouteShown/required ` | ` ["route", "name", "od", "anchors", "lengths", "accepted"] ` | ` ["route", "name", "od", "anchors", "lengths", "section", "accepted"] ` |

#### Value pair 1: ` /$defs/RouteAnchorShown/oneOf `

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

**0.73.0**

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
      "normal": {
        "description": "A flat cable's face normal at the anchor, as a world direction at the shown\nplacement, or `null`: none was given. Pass this as `normal`.",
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
      "slides",
      "normal"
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

#### Value pair 2: ` /$defs/RouteSectionParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A cable's cross-section that is not round.",
  "oneOf": [
    {
      "description": "A flat cable (a ribbon): `width` across its face and `thickness` through it, in mm,\neach above 0, the width at least the thickness. It bends over its face; `route.check`\nflags a bend in its own plane (edgewise) and reports its twist.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "const": "ribbon",
          "type": "string"
        },
        "thickness": {
          "description": "Through it, mm.",
          "format": "double",
          "type": "number"
        },
        "width": {
          "description": "Across its face, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "kind",
        "width",
        "thickness"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
