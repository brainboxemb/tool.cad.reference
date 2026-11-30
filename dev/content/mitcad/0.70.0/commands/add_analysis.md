{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "add_analysis",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/add_analysis.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/add_analysis.json)

Commands \> Analyses

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/add_analysis.json)

## Native command JSON Schema

Adds a section, print or draft analysis, shown (the others hidden); no geometry changes. Result: name. Its reference: model\_reference \{"command": "add\_analysis"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_analysis" ` | Yes |  |  |
| ` def ` | ` object ` \| ` object ` \| ` object ` | Yes | What the analysis is, by its type: section, print or draft |  |
| ` name ` | ` string ` | No | Its name; the next free Section\<n\>, Print\<n\> or Draft\<n\> when left out |  |


### Structure: ` def `

- ` oneOf 1 ` — ` object `: The bodies cut at a plane: the side the section's normal points to is cut away
    - ` angle ` — ` number `: How far the plane is turned about axis before the offset, radians, right-handed; default: ` 0 `
    - ` axis ` — ` string \| object `: The line the plane turns about (a straight edge, a sketch line, a construction or origin axis); needed for an angle unless the plane is a face or an edge with an axis of its own: an origin datum ("xy", "xz", "yz", "x", "y", "z"), a construction feature "F5", or an object such as \{"body", "face"\}, \{"body", "edge"\} or \{"sketch", "curve"\} (model\_reference \{"section": "Geometric references"\})
    - ` axis_occurrence ` — ` string `: The axis' occurrence, a path from the root
    - ` flip ` — ` boolean `: The other side is cut away; default: ` false `
    - ` occurrence ` — ` string `: The plane's occurrence, a path from the root (O1/O4)
    - ` offset ` — ` number `: How far the section is from the plane along its normal, mm; default: ` 0 `
    - ` plane ` — ` string \| object ` (required in this object): The plane: an origin plane, a construction plane, a planar face or a fixed plane: an origin datum ("xy", "xz", "yz", "x", "y", "z"), a construction feature "F5", or an object such as \{"body", "face"\}, \{"body", "edge"\} or \{"sketch", "curve"\} (model\_reference \{"section": "Geometric references"\})
    - ` type ` — ` "section" ` (required in this object)
- ` oneOf 2 ` — ` object `: Where bodies will print badly and what they will take, printed with the bed face down (or along -Z without one)
    - ` bed_face ` — ` object `: A planar face of one of the bodies on the bed, \{"body", "face"\}; it only sets the direction
    - ` bodies ` — ` array ` of (` string `) (required in this object): The bodies (uids, F2.b0); minItems: ` 1 `
        - ` Array item ` — ` string `
    - ` estimate ` — ` object `: The print estimate
        - ` enabled ` — ` boolean `: The estimate is made; default: ` true `
        - ` filament_diameter ` — ` number `: mm (default 1.75); exclusiveMinimum: ` 0 `
        - ` infill ` — ` number `: A fraction; default: ` 0.15 `; minimum: ` 0 `; maximum: ` 1 `
        - ` layer_height ` — ` number `: mm (default 0.2); exclusiveMinimum: ` 0 `
        - ` line_width ` — ` number `: mm (default 0.4); exclusiveMinimum: ` 0 `
        - ` material ` — ` string \| null `: A material by its id (pla) or name; null: each body's own, else PLA
        - ` price_per_kg ` — ` number \| null `: Null: no cost
        - ` top_bottom_layers ` — ` integer `: default: ` 4 `; minimum: ` 0 `
        - ` walls ` — ` integer `: default: ` 2 `; minimum: ` 0 `
    - ` min_gap ` — ` object `: Narrow gaps between the bodies
        - ` enabled ` — ` boolean `: The check is made; default: ` true `
        - ` gap ` — ` number \| null `: Pairs of the bodies closer than this, mm, which fuse when printed in place; null: the parameter print\_in\_place\_gap, else 0.3
    - ` overhang ` — ` object `: Overhangs
        - ` angle ` — ` number `: Faces steeper than this from the vertical, degrees; default: ` 45 `; minimum: ` 0 `; maximum: ` 90 `
        - ` enabled ` — ` boolean `: The check is made; default: ` true `
    - ` thin_wall ` — ` object `: Thin walls
        - ` enabled ` — ` boolean `: The check is made; default: ` true `
        - ` minimum ` — ` number `: Walls thinner than this, mm (default 0.8); exclusiveMinimum: ` 0 `
    - ` type ` — ` "print" ` (required in this object)
- ` oneOf 3 ` — ` object `: The bodies' faces by their draft from a pull direction: enough draft towards the pull, too little either way, enough the other way (the other mold half)
    - ` angle ` — ` number `: The least draft a face needs, degrees; default: ` 1 `; minimum: ` 0 `; exclusiveMaximum: ` 90 `
    - ` bodies ` — ` array ` of (` string `) (required in this object): The bodies (uids, F2.b0); minItems: ` 1 `
        - ` Array item ` — ` string `
    - ` flip ` — ` boolean `: The pull direction reversed; default: ` false `
    - ` occurrence ` — ` string `: The pull reference's occurrence, a path from the root (O1/O4)
    - ` pull ` — ` string \| object \| null `: The pull direction: a plane's normal (an origin or construction plane, a planar face) or a line's direction (an origin or construction axis, a straight edge, a sketch line); null: the design's +Z (model\_reference \{"section": "Geometric references"\})
    - ` type ` — ` "draft" ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_analysis",
    "def": {
      "offset": 10,
      "plane": "xz",
      "type": "section"
    }
  },
  {
    "cmd": "add_analysis",
    "def": {
      "bodies": [
        "F2.b0"
      ],
      "overhang": {
        "angle": 50
      },
      "type": "print"
    },
    "name": "Print1"
  },
  {
    "cmd": "add_analysis",
    "def": {
      "angle": 2,
      "bodies": [
        "F2.b0"
      ],
      "pull": "xy",
      "type": "draft"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a section, print or draft analysis, shown (the others hidden); no geometry changes. Result: name. Its reference: model_reference {\"command\": \"add_analysis\"}.",
  "examples": [
    {
      "cmd": "add_analysis",
      "def": {
        "offset": 10,
        "plane": "xz",
        "type": "section"
      }
    },
    {
      "cmd": "add_analysis",
      "def": {
        "bodies": [
          "F2.b0"
        ],
        "overhang": {
          "angle": 50
        },
        "type": "print"
      },
      "name": "Print1"
    },
    {
      "cmd": "add_analysis",
      "def": {
        "angle": 2,
        "bodies": [
          "F2.b0"
        ],
        "pull": "xy",
        "type": "draft"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_analysis"
    },
    "def": {
      "description": "What the analysis is, by its type: section, print or draft",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "The bodies cut at a plane: the side the section's normal points to is cut away",
          "properties": {
            "angle": {
              "default": 0,
              "description": "How far the plane is turned about axis before the offset, radians, right-handed",
              "type": "number"
            },
            "axis": {
              "description": "The line the plane turns about (a straight edge, a sketch line, a construction or origin axis); needed for an angle unless the plane is a face or an edge with an axis of its own: an origin datum (\"xy\", \"xz\", \"yz\", \"x\", \"y\", \"z\"), a construction feature \"F5\", or an object such as {\"body\", \"face\"}, {\"body\", \"edge\"} or {\"sketch\", \"curve\"} (model_reference {\"section\": \"Geometric references\"})",
              "type": [
                "string",
                "object"
              ]
            },
            "axis_occurrence": {
              "description": "The axis' occurrence, a path from the root",
              "type": "string"
            },
            "flip": {
              "default": false,
              "description": "The other side is cut away",
              "type": "boolean"
            },
            "occurrence": {
              "description": "The plane's occurrence, a path from the root (O1/O4)",
              "type": "string"
            },
            "offset": {
              "default": 0,
              "description": "How far the section is from the plane along its normal, mm",
              "type": "number"
            },
            "plane": {
              "description": "The plane: an origin plane, a construction plane, a planar face or a fixed plane: an origin datum (\"xy\", \"xz\", \"yz\", \"x\", \"y\", \"z\"), a construction feature \"F5\", or an object such as {\"body\", \"face\"}, {\"body\", \"edge\"} or {\"sketch\", \"curve\"} (model_reference {\"section\": \"Geometric references\"})",
              "type": [
                "string",
                "object"
              ]
            },
            "type": {
              "const": "section"
            }
          },
          "required": [
            "type",
            "plane"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Where bodies will print badly and what they will take, printed with the bed face down (or along -Z without one)",
          "properties": {
            "bed_face": {
              "description": "A planar face of one of the bodies on the bed, {\"body\", \"face\"}; it only sets the direction",
              "type": "object"
            },
            "bodies": {
              "description": "The bodies (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "minItems": 1,
              "type": "array"
            },
            "estimate": {
              "additionalProperties": false,
              "description": "The print estimate",
              "properties": {
                "enabled": {
                  "default": true,
                  "description": "The estimate is made",
                  "type": "boolean"
                },
                "filament_diameter": {
                  "description": "mm (default 1.75)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "infill": {
                  "default": 0.15,
                  "description": "A fraction",
                  "maximum": 1,
                  "minimum": 0,
                  "type": "number"
                },
                "layer_height": {
                  "description": "mm (default 0.2)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "line_width": {
                  "description": "mm (default 0.4)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "material": {
                  "description": "A material by its id (pla) or name; null: each body's own, else PLA",
                  "type": [
                    "string",
                    "null"
                  ]
                },
                "price_per_kg": {
                  "description": "Null: no cost",
                  "type": [
                    "number",
                    "null"
                  ]
                },
                "top_bottom_layers": {
                  "default": 4,
                  "minimum": 0,
                  "type": "integer"
                },
                "walls": {
                  "default": 2,
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "type": "object"
            },
            "min_gap": {
              "additionalProperties": false,
              "description": "Narrow gaps between the bodies",
              "properties": {
                "enabled": {
                  "default": true,
                  "description": "The check is made",
                  "type": "boolean"
                },
                "gap": {
                  "description": "Pairs of the bodies closer than this, mm, which fuse when printed in place; null: the parameter print_in_place_gap, else 0.3",
                  "type": [
                    "number",
                    "null"
                  ]
                }
              },
              "type": "object"
            },
            "overhang": {
              "additionalProperties": false,
              "description": "Overhangs",
              "properties": {
                "angle": {
                  "default": 45,
                  "description": "Faces steeper than this from the vertical, degrees",
                  "maximum": 90,
                  "minimum": 0,
                  "type": "number"
                },
                "enabled": {
                  "default": true,
                  "description": "The check is made",
                  "type": "boolean"
                }
              },
              "type": "object"
            },
            "thin_wall": {
              "additionalProperties": false,
              "description": "Thin walls",
              "properties": {
                "enabled": {
                  "default": true,
                  "description": "The check is made",
                  "type": "boolean"
                },
                "minimum": {
                  "description": "Walls thinner than this, mm (default 0.8)",
                  "exclusiveMinimum": 0,
                  "type": "number"
                }
              },
              "type": "object"
            },
            "type": {
              "const": "print"
            }
          },
          "required": [
            "type",
            "bodies"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The bodies' faces by their draft from a pull direction: enough draft towards the pull, too little either way, enough the other way (the other mold half)",
          "properties": {
            "angle": {
              "default": 1,
              "description": "The least draft a face needs, degrees",
              "exclusiveMaximum": 90,
              "minimum": 0,
              "type": "number"
            },
            "bodies": {
              "description": "The bodies (uids, F2.b0)",
              "items": {
                "type": "string"
              },
              "minItems": 1,
              "type": "array"
            },
            "flip": {
              "default": false,
              "description": "The pull direction reversed",
              "type": "boolean"
            },
            "occurrence": {
              "description": "The pull reference's occurrence, a path from the root (O1/O4)",
              "type": "string"
            },
            "pull": {
              "description": "The pull direction: a plane's normal (an origin or construction plane, a planar face) or a line's direction (an origin or construction axis, a straight edge, a sketch line); null: the design's +Z (model_reference {\"section\": \"Geometric references\"})",
              "type": [
                "string",
                "object",
                "null"
              ]
            },
            "type": {
              "const": "draft"
            }
          },
          "required": [
            "type",
            "bodies"
          ],
          "type": "object"
        }
      ],
      "type": "object"
    },
    "name": {
      "description": "Its name; the next free Section<n>, Print<n> or Draft<n> when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "def"
  ],
  "title": "add_analysis",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Analyses

| Command | Fields | Result |
|---|---|---|
| `add_analysis` | `def`, `name` (the next free `Section<n>`, `Print<n>` for a print analysis or `Draft<n>` for a draft analysis, when left out) | `name`; undo step `Add Section1`. It is shown and the others are hidden |

### Commands > Analyses

A `def` is `{"type": "section", "plane": <plane reference>, "offset": mm,
"flip": bool}` (`offset` default 0, `flip` default false): the bodies cut
at `plane` moved by `offset` along its normal, the side the normal points
to cut away; `flip` reverses the normal. The plane is a [plane
reference](#references-to-geometry) (origin plane, construction plane,
planar face, fixed plane); `add_analysis` and `edit_analysis` refuse one
that is no plane at the marker, and other fields than these.

A section can be turned by an angle about an axis (mitcad#823): `angle`
(radians, default 0, not written when 0), `axis` (a line reference: a
straight edge, a sketch line, a construction axis or an origin axis) and
`axis_occurrence` (the axis' UID path from the design root, as
`occurrence` is the plane's; inferred and checked the same way). The
picked plane is first turned rigidly by `angle` about the axis,
right-handed about the axis' direction, in design coordinates after both
occurrence paths; then it is moved by `offset` along the turned normal;
`flip` then reverses only the normal. An axis with angle 0 leaves the
plane as it is. `add_analysis` and `edit_analysis` refuse a non-zero
`angle` without an `axis`, and an axis along the plane's normal; an
analysis whose axis cannot be found at the marker gets the `analyses`
query's `error` and cuts nothing, as a plane that cannot be found. The
`section_plane` query takes the same three fields and then also returns
`axis` (`{"origin", "direction"}` in design coordinates) and the resolved
`axis_occurrence`. Analyses without an angle are written as before; a
MitCad older than mitcad#823 refuses a design with these fields. Drawing
section views cut by a Section Analysis follow its angle.

## Print analysis

Fields left out take these defaults, also inside `overhang`, `thin_wall`
and `estimate`; other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse settings out of range, an
unknown material, a body that is not there at the marker and a bed face
that is not a planar face of one of the analysis' bodies. The `analyses`
query gives each print analysis its file form with `down` (the unit print
direction in design coordinates at the marker) or `error` (why a body or
the bed face is not there; the analysis stays and the application shows
it red with the reason). `enabled` is the application's: the queries
below are asked for the parts that are on.

## Draft analysis

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an angle out of range, no
body, a body that is not there at the marker, and a pull reference that
is neither a plane nor a line there (an origin point, a curved face, a
circular edge). The `analyses` query gives each draft analysis its file
form with `pull_direction` (the unit pull, flipped when it says so, in
design coordinates at the marker) or `error` (why a body or the pull
reference is not there, in words: "the pull direction: …"; the analysis
stays and the application shows it red with the reason). A design turned
by Reorient keeps its pull with the bodies: the design's +Z, an origin
datum or a fixed plane or axis becomes the one the turn takes it to.
