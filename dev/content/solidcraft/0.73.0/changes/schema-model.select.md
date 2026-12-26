{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "model.select — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-model.select.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/model.select.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Direction3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
      },
      "GeometryType": {
        "description": "The geometry a face or an edge lies on, as `model.faces` (`surface_type`) and the kernel name it.",
        "oneOf": [
          {
            "const": "plane",
            "description": "A face on a plane.",
            "type": "string"
          },
          {
            "const": "cylinder",
            "description": "A face on a cylinder.",
            "type": "string"
          },
          {
            "const": "cone",
            "description": "A face on a cone.",
            "type": "string"
          },
          {
            "const": "sphere",
            "description": "A face on a sphere.",
            "type": "string"
          },
          {
            "const": "torus",
            "description": "A face on a torus.",
            "type": "string"
          },
          {
            "const": "spline",
            "description": "A face or an edge held as a B-spline or NURBS.",
            "type": "string"
          },
          {
            "const": "line",
            "description": "A straight edge.",
            "type": "string"
          },
          {
            "const": "circle",
            "description": "A circular edge, whole or an arc.",
            "type": "string"
          },
          {
            "const": "ellipse",
            "description": "An elliptical edge, whole or an arc.",
            "type": "string"
          },
          {
            "const": "polyline",
            "description": "An edge of straight pieces end to end.",
            "type": "string"
          },
          {
            "const": "other",
            "description": "Any other face or edge.",
            "type": "string"
          }
        ]
      },
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "Range": {
        "additionalProperties": false,
        "description": "A range of a measure: either end may be left out. Both ends count as inside.",
        "properties": {
          "max": {
            "default": null,
            "description": "The greatest value kept.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "min": {
            "default": null,
            "description": "The least value kept.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "SelectKind": {
        "description": "What to find.",
        "enum": [
          "face",
          "edge"
        ],
        "type": "string"
      },
      "SelectMode": {
        "description": "How many matches the call accepts.",
        "oneOf": [
          {
            "const": "all",
            "description": "Every match, none included.",
            "type": "string"
          },
          {
            "const": "one",
            "description": "Exactly one match. None, or more than one, refuses the call, naming every candidate with\nwhat tells them apart; the first is never picked.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Find faces or edges of the model by what they are and where they lie, on one consistent state\nof the design, and return their persistent names. Every filter given must hold; `furthest`\napplies last, to what the others kept.",
    "properties": {
      "adjacent_to": {
        "default": null,
        "description": "Faces: those that share an edge with every face named here. Edges: those that bound every\nface named here (two names: the edges between those two faces). Persistent face names, as\n`model.faces` and this command return them, of the body searched (1 to 16).",
        "items": {
          "type": "string"
        },
        "maxItems": 16,
        "minItems": 1,
        "type": [
          "array",
          "null"
        ]
      },
      "angle_tolerance": {
        "default": null,
        "description": "How far a direction in `normal` or `axis` may be off, in degrees (default 0.5, at most 45).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "area": {
        "anyOf": [
          {
            "$ref": "#/$defs/Range"
          },
          {
            "type": "null"
          }
        ],
        "description": "Faces only: the area range (mm²)."
      },
      "axis": {
        "anyOf": [
          {
            "$ref": "#/$defs/Direction3"
          },
          {
            "type": "null"
          }
        ],
        "description": "Faces: cylindrical and conical faces whose axis runs this way, either sense. Edges:\nstraight edges that run this way and circular edges whose axis does, either sense."
      },
      "body": {
        "default": null,
        "description": "Only this body (default: every solid body; mesh bodies have no faces or edges to name).",
        "maxLength": 512,
        "minLength": 1,
        "type": [
          "string",
          "null"
        ]
      },
      "feature": {
        "anyOf": [
          {
            "$ref": "#/$defs/IdOrName"
          },
          {
            "type": "null"
          }
        ],
        "description": "Only faces this feature made (a pattern's or mirror's copy counts as the copy's), and the\nedges of such faces: the feature's id or name."
      },
      "furthest": {
        "anyOf": [
          {
            "$ref": "#/$defs/Direction3"
          },
          {
            "type": "null"
          }
        ],
        "description": "Keep only what lies furthest along this direction (`[0, 0, 1]`: the highest; `[0, 0, -1]`:\nthe lowest): the candidates whose furthest point along it is greatest. Of faces tied\nthere, those whose outward normal at that point is this direction win where any does (a\nbox's top, not the sides that meet it at the top edge; a cylinder's side along a radial\ndirection, not its caps); of edges tied there, those whose nearest point is furthest too.\nTies that are left are all kept. A face is measured on its boundary, where a plane's,\ncylinder's or cone's extremes lie, so it must be one of those (filter by `type` first).\nStraight and circular edges are measured in closed form; other curves are sampled, and\n`reach_slack` says by how much the reach may then be short."
      },
      "kind": {
        "$ref": "#/$defs/SelectKind",
        "description": "`face` or `edge`."
      },
      "length": {
        "anyOf": [
          {
            "$ref": "#/$defs/Range"
          },
          {
            "type": "null"
          }
        ],
        "description": "Edges only: the length range (mm)."
      },
      "mode": {
        "anyOf": [
          {
            "$ref": "#/$defs/SelectMode"
          },
          {
            "type": "null"
          }
        ],
        "description": "`all` (default) returns every match; `one` returns exactly one or refuses, naming every\ncandidate and what tells them apart."
      },
      "normal": {
        "anyOf": [
          {
            "$ref": "#/$defs/Direction3"
          },
          {
            "type": "null"
          }
        ],
        "description": "Faces only: planar faces whose outward normal points this way (within `angle_tolerance`)."
      },
      "type": {
        "anyOf": [
          {
            "$ref": "#/$defs/GeometryType"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "Only faces or edges on this geometry: plane, cylinder, cone, sphere, torus, spline or other\nfor a face; line, circle, ellipse, polyline, spline or other for an edge."
      }
    },
    "required": [
      "kind"
    ],
    "title": "SelectParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "GeometryType": {
        "description": "The geometry a face or an edge lies on, as `model.faces` (`surface_type`) and the kernel name it.",
        "oneOf": [
          {
            "const": "plane",
            "description": "A face on a plane.",
            "type": "string"
          },
          {
            "const": "cylinder",
            "description": "A face on a cylinder.",
            "type": "string"
          },
          {
            "const": "cone",
            "description": "A face on a cone.",
            "type": "string"
          },
          {
            "const": "sphere",
            "description": "A face on a sphere.",
            "type": "string"
          },
          {
            "const": "torus",
            "description": "A face on a torus.",
            "type": "string"
          },
          {
            "const": "spline",
            "description": "A face or an edge held as a B-spline or NURBS.",
            "type": "string"
          },
          {
            "const": "line",
            "description": "A straight edge.",
            "type": "string"
          },
          {
            "const": "circle",
            "description": "A circular edge, whole or an arc.",
            "type": "string"
          },
          {
            "const": "ellipse",
            "description": "An elliptical edge, whole or an arc.",
            "type": "string"
          },
          {
            "const": "polyline",
            "description": "An edge of straight pieces end to end.",
            "type": "string"
          },
          {
            "const": "other",
            "description": "Any other face or edge.",
            "type": "string"
          }
        ]
      },
      "MadeBy": {
        "description": "The feature that made a face, as its name says.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "The feature's id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "description": "Its name; `null` when the design has no feature of that id (one deleted since).",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "name"
        ],
        "type": "object"
      },
      "SelectKind": {
        "description": "What to find.",
        "enum": [
          "face",
          "edge"
        ],
        "type": "string"
      },
      "Selected": {
        "description": "One face or edge found.",
        "properties": {
          "area": {
            "description": "A face's area (mm²).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "axis": {
            "description": "A cylindrical or conical face's axis, a straight edge's direction from its start to its\nend, or a circular edge's axis (unit).",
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
          "body": {
            "description": "The body it is on.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "description": "Its index on the body, which changes when the body is rebuilt differently.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "length": {
            "description": "An edge's length (mm).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "made_by": {
            "description": "The feature that made it (a face), as its name says; for an edge, the features that made\nthe faces it bounds.",
            "items": {
              "$ref": "#/$defs/MadeBy"
            },
            "type": "array"
          },
          "name": {
            "description": "Its persistent name: what fillets, sketches on faces, `face.delete` and other commands take,\nand what stays with it through upstream edits. `null` when it has none.",
            "type": [
              "string",
              "null"
            ]
          },
          "name_exact": {
            "description": "Whether the name follows the face's exact history (a face; `false` when it was worked out\nfrom the geometry).",
            "type": [
              "boolean",
              "null"
            ]
          },
          "normal": {
            "description": "A planar face's outward unit normal.",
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
          "point": {
            "description": "A point on it that picks it: a face's interior point, an edge's midpoint.",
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
          "reach": {
            "description": "With `furthest`: how far along that direction its furthest point lies (mm from the origin).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "reach_nearest": {
            "description": "With `furthest`: how far along that direction its nearest point lies (mm from the origin).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "reach_slack": {
            "description": "With `furthest`: how far `reach` may be short of the exact value (mm): 0 when every edge it\nwas measured on is straight or circular, else the sampling chord of the other curves.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "type": {
            "$ref": "#/$defs/GeometryType",
            "description": "The geometry it lies on."
          }
        },
        "required": [
          "body",
          "name",
          "index",
          "point",
          "type",
          "made_by"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `model.select` returns.",
    "properties": {
      "count": {
        "description": "How many matched.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "$ref": "#/$defs/SelectKind",
        "description": "What was searched for."
      },
      "matches": {
        "description": "The matches, by body in the model's order and then by index. With `mode: one`, exactly one.",
        "items": {
          "$ref": "#/$defs/Selected"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "kind",
      "count",
      "matches"
    ],
    "title": "SelectResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
