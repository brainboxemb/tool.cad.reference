{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.machinability — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.machinability.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.machinability.md)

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
      "Machine": {
        "description": "The kind of milling machine the check judges for: `3axis`, three axes from one side, the\ncutter coming down along +Z (the default setup is `[0, 0, 1]`); `3plus2`, three axes after\nindexing the part to the six cardinal directions (±X, ±Y, ±Z); `5axis`, five axes, whose reach\nstage 1 approximates with the same six cardinal directions as `3plus2` (a face no cardinal\ndirection reaches is reported). (No doc on the variants: they would make the schema a `oneOf`\nof constants instead of a plain `enum`.)",
        "enum": [
          "3axis",
          "3plus2",
          "5axis"
        ],
        "type": "string"
      },
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`inspect.machinability`: check whether bodies can be milled, and which cutters their inside\ncorners ask for.",
    "properties": {
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Bodies to check, by name (default: every visible solid body)."
      },
      "body": {
        "default": null,
        "description": "One body to check (default: every visible solid body).",
        "type": [
          "string",
          "null"
        ]
      },
      "machine": {
        "anyOf": [
          {
            "$ref": "#/$defs/Machine"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "The machine: `3axis` (default), `3plus2` or `5axis`. It only chooses the default\n`setups`."
      },
      "max_ld_ratio": {
        "default": null,
        "description": "The largest cutter reach over diameter, depth / (2 × radius), above 0 and at most 1e6\n(default 5): a deeper round is reported.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "min_internal_radius_mm": {
        "default": null,
        "description": "The smallest inside radius a cutter leaves, in mm from 0 to 1e6 (default 1.5): a\nconcave round under it, and a sharp inside corner (radius 0), are reported. Only\ncorners whose axis runs along a setup count.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "min_wall_mm": {
        "default": null,
        "description": "The thinnest wall, in mm from 0 to 1e6 (default 1.5). Thin-wall detection is limited\nto two opposite parallel planar faces with material between them.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "setups": {
        "description": "The directions the cutter comes from, `[[dx, dy, dz], …]`, one to 64, each not zero.\nDefault: `[[0, 0, 1]]` for `3axis`; the six cardinal directions (+X, -X, +Y, -Y, +Z, -Z)\nfor `3plus2` and `5axis`. Stage 1 approximates a five-axis machine's reach with those six\ndirections.",
        "items": {
          "$ref": "#/$defs/Direction3"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "tool_diameters_mm": {
        "default": null,
        "description": "The shop's cutter diameters in mm, at most 256, each above 0 (default none): each\ninside radius R is matched to the largest cutter of at most 2 R, and the radii that\nalone force a smaller cutter than the rest are reported.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "title": "MachinabilityParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FaceRef": {
        "description": "A face of a body, by its record index (the index `body_topology` and the picks use).",
        "properties": {
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "face": {
            "description": "The face's index in the body.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "body",
          "face"
        ],
        "type": "object"
      },
      "Issue": {
        "description": "One finding.",
        "properties": {
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "edge": {
            "description": "The edge, for a sharp corner.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "face": {
            "description": "The face, for a finding about a face.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "$ref": "#/$defs/IssueKind",
            "description": "What it is."
          },
          "limit": {
            "description": "The limit it was held to: in mm, or the ratio for a high ratio, or the smallest shop\ncutter for a missing tool.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "location": {
            "description": "A point on the face or edge.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "measured_mm": {
            "description": "The measured size in mm: the radius, the depth for a high ratio, the wall's thickness,\n0 for a sharp corner, the largest cutter the radius allows for a missing tool.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "message": {
            "description": "What it means, in words.",
            "type": "string"
          },
          "ratio": {
            "description": "Depth over diameter, for a high ratio.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "setup_index": {
            "description": "The setup the corner runs along, by its index in `setups_used`.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "severity": {
            "$ref": "#/$defs/Severity",
            "description": "How much it matters."
          }
        },
        "required": [
          "kind",
          "severity",
          "body",
          "location",
          "message"
        ],
        "type": "object"
      },
      "IssueKind": {
        "description": "What a finding is.",
        "oneOf": [
          {
            "const": "sharp_internal_corner",
            "description": "An inside corner with no radius along a setup: no round cutter cuts it.",
            "type": "string"
          },
          {
            "const": "small_internal_radius",
            "description": "An inside radius under the limit.",
            "type": "string"
          },
          {
            "const": "high_ld_ratio",
            "description": "An inside radius deeper than the cutter's reach over diameter allows.",
            "type": "string"
          },
          {
            "const": "undercut",
            "description": "A face no setup reaches.",
            "type": "string"
          },
          {
            "const": "thin_wall",
            "description": "A wall thinner than the limit.",
            "type": "string"
          },
          {
            "const": "no_matching_tool",
            "description": "An inside radius smaller than half the smallest shop cutter.",
            "type": "string"
          }
        ]
      },
      "Machine": {
        "description": "The kind of milling machine the check judges for: `3axis`, three axes from one side, the\ncutter coming down along +Z (the default setup is `[0, 0, 1]`); `3plus2`, three axes after\nindexing the part to the six cardinal directions (±X, ±Y, ±Z); `5axis`, five axes, whose reach\nstage 1 approximates with the same six cardinal directions as `3plus2` (a face no cardinal\ndirection reaches is reported). (No doc on the variants: they would make the schema a `oneOf`\nof constants instead of a plain `enum`.)",
        "enum": [
          "3axis",
          "3plus2",
          "5axis"
        ],
        "type": "string"
      },
      "OrphanRadius": {
        "description": "A radius that alone forces the smallest cutter.",
        "properties": {
          "count": {
            "description": "How many rounds have it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "faces": {
            "description": "The rounds.",
            "items": {
              "$ref": "#/$defs/FaceRef"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "forced_tool_mm": {
            "description": "The cutter its radius forces, in mm.",
            "format": "double",
            "type": "number"
          },
          "next_larger_tool_mm": {
            "description": "The next larger cutter in the shop's list, in mm.",
            "format": "double",
            "type": "number"
          },
          "radius_mm": {
            "description": "The radius in mm.",
            "format": "double",
            "type": "number"
          },
          "suggested_radius_mm": {
            "description": "The radius that lets the next larger cutter in: half its diameter, in mm.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "radius_mm",
          "count",
          "forced_tool_mm",
          "next_larger_tool_mm",
          "suggested_radius_mm",
          "faces"
        ],
        "type": "object"
      },
      "RadiusGroup": {
        "description": "The inside radii of one size.",
        "properties": {
          "count": {
            "description": "How many rounds have it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "faces": {
            "description": "The rounds.",
            "items": {
              "$ref": "#/$defs/FaceRef"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "matched_tool_mm": {
            "description": "The largest shop cutter that fits, when `tool_diameters_mm` was given and one does.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "max_depth_mm": {
            "description": "The deepest of them along their axes, in mm.",
            "format": "double",
            "type": "number"
          },
          "max_ld_ratio": {
            "description": "The deepest one's depth over diameter.",
            "format": "double",
            "type": "number"
          },
          "min_tool_diameter_mm": {
            "description": "The largest cutter diameter this radius allows, 2 × the radius, in mm: a cutter of this\ndiameter or smaller fits.",
            "format": "double",
            "type": "number"
          },
          "radius_mm": {
            "description": "The radius in mm, to a thousandth.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "radius_mm",
          "count",
          "max_depth_mm",
          "max_ld_ratio",
          "min_tool_diameter_mm",
          "faces"
        ],
        "type": "object"
      },
      "Severity": {
        "description": "How much a finding matters.",
        "oneOf": [
          {
            "const": "error",
            "description": "The part cannot be milled as it is.",
            "type": "string"
          },
          {
            "const": "warning",
            "description": "The part can be milled, at a cost.",
            "type": "string"
          }
        ]
      },
      "Summary": {
        "description": "The findings counted.",
        "properties": {
          "errors": {
            "description": "The errors among them.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "high_ld": {
            "description": "`high_ld_ratio` findings.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "machinable_in_setups": {
            "description": "Whether every face is reached from at least one setup (no undercut).",
            "type": "boolean"
          },
          "no_matching_tools": {
            "description": "`no_matching_tool` findings.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "sharp_internal_corners": {
            "description": "`sharp_internal_corner` findings.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "small_radii": {
            "description": "`small_internal_radius` findings.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "thin_walls": {
            "description": "`thin_wall` findings.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "total_issues": {
            "description": "All findings.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "undercuts": {
            "description": "`undercut` findings.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "warnings": {
            "description": "The warnings among them.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "total_issues",
          "errors",
          "warnings",
          "sharp_internal_corners",
          "small_radii",
          "high_ld",
          "undercuts",
          "thin_walls",
          "no_matching_tools",
          "machinable_in_setups"
        ],
        "type": "object"
      },
      "ToolRationalization": {
        "description": "The cutters the radii ask for.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "orphan_radii": {
            "description": "The radii that alone force the smallest cutter. A radius is an orphan when the cutters\nthe radii ask for are two or more, the smallest is asked for by at most two rounds and by\nfewer rounds than each other cutter: its rounds are the ones to open up.",
            "items": {
              "$ref": "#/$defs/OrphanRadius"
            },
            "type": "array"
          },
          "required_tools_mm": {
            "description": "The distinct shop cutters the radii are matched to, smallest first.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          }
        },
        "required": [
          "required_tools_mm",
          "orphan_radii"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "`inspect.machinability`'s reply.",
    "properties": {
      "bodies_checked": {
        "description": "The bodies checked.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "internal_radii": {
        "description": "The inside radii by size, smallest first.",
        "items": {
          "$ref": "#/$defs/RadiusGroup"
        },
        "type": "array"
      },
      "issues": {
        "description": "The findings, bodies in order, each body's sharp corners, then its rounds, undercuts\nand thin walls.",
        "items": {
          "$ref": "#/$defs/Issue"
        },
        "type": "array"
      },
      "machine": {
        "$ref": "#/$defs/Machine",
        "description": "The machine judged for."
      },
      "setups_used": {
        "description": "The setups used, as unit directions the cutter comes from.",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "type": "array"
      },
      "shadows_checked": {
        "description": "Whether faces were tested for shadows by their setups. False for a body with too many\nfaces, or one with a face a ray cannot be tested against (a blend round, a torus, a\nspline): faces are then judged by orientation alone, and an extra setup clears no\ninside corner or radius.",
        "type": "boolean"
      },
      "summary": {
        "$ref": "#/$defs/Summary",
        "description": "The findings counted."
      },
      "thin_walls_checked": {
        "description": "Whether the thin-wall pass ran to the end (false: too many planar faces, none reported).",
        "type": "boolean"
      },
      "tool_rationalization": {
        "$ref": "#/$defs/ToolRationalization",
        "description": "The cutters the radii ask for."
      }
    },
    "required": [
      "machine",
      "setups_used",
      "bodies_checked",
      "shadows_checked",
      "thin_walls_checked",
      "issues",
      "internal_radii",
      "tool_rationalization",
      "summary"
    ],
    "title": "Machinability",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
