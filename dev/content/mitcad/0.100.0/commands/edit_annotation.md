{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_annotation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_annotation.json)

Annotations \> \`edit\_annotation\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_annotation.json)

## Native command JSON Schema

Changes one annotation (name) or several (names); null sets a field back to its default. Result: changed. Its reference: model\_reference \{"command": "edit\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_annotation" ` | Yes |  |  |
| ` a ` | ` object ` | No | The first pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), or, for a note's first pick only, a sketch ("F3", planar or 3D) with one curve ("c4") or point ("p2") of it, construction geometry too, with the occurrence that places it ("O1/O4"; left out in the root) |  |
| ` at ` | ` array ` of (` number `) \| ` null ` | No | A note's point; null: the default |  |
| ` b ` | ` object ` \| ` null ` | No | The second pick; null: none |  |
| ` color ` | ` string ` | No | #rrggbb, or auto (the automatic color) |  |
| ` format ` | ` object ` | No | A dimension's format; only the fields given change, null sets one back |  |
| ` frame ` | ` object ` | No | A feature control frame's geometric tolerance (ISO 1101) |  |
| ` group ` | ` string \| null ` | No | A group's name; null: none |  |
| ` kind ` | ` string ` | No | What it is | enum: ` ["distance", "angle", "offset", "axis_distance", "center_distance", "radius", "diameter", "note", "datum", "frame", "hole_callout", "material", "process_note"] ` |
| ` letter ` | ` string ` | No | A datum label's letter |  |
| ` line_offset ` | ` number \| null ` | No | The dimension line's offset or an angle's arc radius, mm; null: automatic |  |
| ` name ` | ` string ` | No | The annotation (measurement) by its name (Distance1) | minLength: ` 1 ` |
| ` names ` | ` array ` of (` string `) | No | Several annotations by their names |  |
| ` new_name ` | ` string ` | No | Its new name |  |
| ` on ` | ` string \| null ` | No | A frame's dimension it stands under; null: a leader again |  |
| ` plane ` | ` object ` \| ` null ` | No | Its plane; null: chosen from the picks |  |
| ` shows ` | ` string ` | No | How it is shown on the model: in full, by its name or by its number; drawings and STEP files always have it in full | enum: ` ["full", "name", "number"] ` |
| ` text ` | ` string ` | No | A note's text |  |
| ` text_offset ` | ` array ` of (` number `) \| ` null ` | No | \[along, across\], mm; null: the default place |  |
| ` tolerance ` | ` object ` \| ` null ` | No | Its tolerance; null: none |  |
| ` visible ` | ` boolean ` | No | Shown |  |


### Structure: ` a `

- ` along ` — ` number `: Where on the sketch's curve the arrow points: the share of the way along it from its start; the middle when left out. A note's at (a click on the curve) sets it; minimum: ` 0 `; maximum: ` 1 `
- ` body ` — ` string `
- ` curve ` — ` string `: The sketch's curve, c\<n\>
- ` datum ` — ` string `
- ` edge ` — ` string `
- ` face ` — ` string `
- ` gone ` — ` boolean `: Set by the model when the sketch's curve or point was deleted; leave it out
- ` occurrence ` — ` string `
- ` point ` — ` string `: The sketch's point, p\<n\>
- ` sketch ` — ` string `: A sketch whose curve or point a note points at
- ` vertex ` — ` string `

### Structure: ` at `

- ` anyOf 1 ` — ` array ` of (` number `): The point; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` null `

### Structure: ` b `

- ` anyOf 1 ` — ` object `: The second pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), or, for a note's first pick only, a sketch ("F3", planar or 3D) with one curve ("c4") or point ("p2") of it, construction geometry too, with the occurrence that places it ("O1/O4"; left out in the root)
    - ` along ` — ` number `: Where on the sketch's curve the arrow points: the share of the way along it from its start; the middle when left out. A note's at (a click on the curve) sets it; minimum: ` 0 `; maximum: ` 1 `
    - ` body ` — ` string `
    - ` curve ` — ` string `: The sketch's curve, c\<n\>
    - ` datum ` — ` string `
    - ` edge ` — ` string `
    - ` face ` — ` string `
    - ` gone ` — ` boolean `: Set by the model when the sketch's curve or point was deleted; leave it out
    - ` occurrence ` — ` string `
    - ` point ` — ` string `: The sketch's point, p\<n\>
    - ` sketch ` — ` string `: A sketch whose curve or point a note points at
    - ` vertex ` — ` string `
- ` anyOf 2 ` — ` null `

### Structure: ` format `

- ` after ` — ` string `: Own text after the value (THRU)
- ` alternate_units ` — ` string \| null `: Alternate Units: the length again after its own, 12 mm / .47 in or 12 mm / 1/2"; off: none; null: the drawing's (none in the model); enum: ` ["off", "fractional_inches", "feet_inches", "mm", "cm", "m", "in", "ft", null] `
- ` before ` — ` string `: Own text before the value (4 x)
- ` decimals ` — ` integer \| null `: Decimals shown; left out: up to three without trailing zeros; minimum: ` 0 `; maximum: ` 6 `
- ` fraction_precision ` — ` integer \| null `: The denominator its fractions are rounded to (1/2 to 1/64 inch); null: the drawing's; enum: ` [2, 4, 8, 16, 32, 64, null] `
- ` length_display ` — ` string \| null `: Its own Length Display over its sheet's: decimals of the sheet's unit, fractional inches (122 1/2"), feet and fractional inches (10' 2 1/2") or decimals of a unit; null: the sheet's (a drawing's Length Display on an inch or foot sheet); enum: ` ["decimal", "fractional_inches", "feet_inches", "mm", "cm", "m", "in", "ft", null] `
- ` prefix ` — ` string \| null `: In place of the kind's (Ø, R); "" for none
- ` replace ` — ` string \| null `: A text in place of the value and its tolerance

### Structure: ` frame `

- ` characteristic ` — ` string ` (required in this object): enum: ` ["straightness", "flatness", "circularity", "cylindricity", "line_profile", "surface_profile", "parallelism", "perpendicularity", "angularity", "position", "concentricity", "symmetry", "circular_runout", "total_runout"] `
- ` datums ` — ` array ` of (` string `): The datums' letters, in order of precedence; maxItems: ` 3 `
    - ` Array item ` — ` string `
- ` diameter ` — ` boolean `: A cylindrical zone (Ø); default: ` false `
- ` modifier ` — ` string `: A material condition (ISO 2692); enum: ` ["M", "L"] `
- ` value ` — ` number ` (required in this object): The zone's width, mm; exclusiveMinimum: ` 0 `

### Structure: ` names `

- ` Array item ` — ` string `

### Structure: ` plane `

- ` anyOf 1 ` — ` object `: The plane it lies in: \{"normal": \[x, y, z\]\} (with "x", the direction a note's or a diameter's text runs along), directions in the first pick's own coordinates; or \{"pick": \<pick\>\}, a planar face or datum plane it lies parallel to. Left out: chosen from the picks
    - ` normal ` — ` array ` of (` number `): A direction its plane is square to; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` pick ` — ` object `: A planar face or a datum plane: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), or, for a note's first pick only, a sketch ("F3", planar or 3D) with one curve ("c4") or point ("p2") of it, construction geometry too, with the occurrence that places it ("O1/O4"; left out in the root)
        - ` along ` — ` number `: Where on the sketch's curve the arrow points: the share of the way along it from its start; the middle when left out. A note's at (a click on the curve) sets it; minimum: ` 0 `; maximum: ` 1 `
        - ` body ` — ` string `
        - ` curve ` — ` string `: The sketch's curve, c\<n\>
        - ` datum ` — ` string `
        - ` edge ` — ` string `
        - ` face ` — ` string `
        - ` gone ` — ` boolean `: Set by the model when the sketch's curve or point was deleted; leave it out
        - ` occurrence ` — ` string `
        - ` point ` — ` string `: The sketch's point, p\<n\>
        - ` sketch ` — ` string `: A sketch whose curve or point a note points at
        - ` vertex ` — ` string `
    - ` x ` — ` array ` of (` number `): The direction its text runs along; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` anyOf 2 ` — ` null `

### Structure: ` text_offset `

- ` anyOf 1 ` — ` array ` of (` number `): \[along, across\], mm in its plane: the text from its default place (a note's from its arrow's point); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

- ` anyOf 1 ` — ` object `: A dimension's tolerance, mm for lengths and degrees for angles: \{"type": "symmetric", "value"\}, \{"type": "deviations" or "limits", "upper", "lower"\}, or \{"type": "fit", "code" (ISO 286, H7, g6), "deviations"\}
    - ` code ` — ` string `
    - ` deviations ` — ` boolean `: default: ` false `
    - ` lower ` — ` number `
    - ` type ` — ` string ` (required in this object): enum: ` ["symmetric", "deviations", "limits", "fit"] `
    - ` upper ` — ` number `
    - ` value ` — ` number `
- ` anyOf 2 ` — ` null `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_annotation",
    "name": "Distance1",
    "new_name": "Gap",
    "tolerance": null
  },
  {
    "cmd": "edit_annotation",
    "group": "Manufacturing",
    "names": [
      "Distance1",
      "Angle1"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes one annotation (name) or several (names); null sets a field back to its default. Result: changed. Its reference: model_reference {\"command\": \"edit_annotation\"}.",
  "examples": [
    {
      "cmd": "edit_annotation",
      "name": "Distance1",
      "new_name": "Gap",
      "tolerance": null
    },
    {
      "cmd": "edit_annotation",
      "group": "Manufacturing",
      "names": [
        "Distance1",
        "Angle1"
      ]
    }
  ],
  "properties": {
    "a": {
      "additionalProperties": false,
      "description": "The first pick: a body (\"F2.b0\") with an optional face, edge or vertex by its name, or a datum (\"F5\", \"xy\"), or, for a note's first pick only, a sketch (\"F3\", planar or 3D) with one curve (\"c4\") or point (\"p2\") of it, construction geometry too, with the occurrence that places it (\"O1/O4\"; left out in the root)",
      "properties": {
        "along": {
          "description": "Where on the sketch's curve the arrow points: the share of the way along it from its start; the middle when left out. A note's at (a click on the curve) sets it",
          "maximum": 1,
          "minimum": 0,
          "type": "number"
        },
        "body": {
          "type": "string"
        },
        "curve": {
          "description": "The sketch's curve, c<n>",
          "type": "string"
        },
        "datum": {
          "type": "string"
        },
        "edge": {
          "type": "string"
        },
        "face": {
          "type": "string"
        },
        "gone": {
          "description": "Set by the model when the sketch's curve or point was deleted; leave it out",
          "type": "boolean"
        },
        "occurrence": {
          "type": "string"
        },
        "point": {
          "description": "The sketch's point, p<n>",
          "type": "string"
        },
        "sketch": {
          "description": "A sketch whose curve or point a note points at",
          "type": "string"
        },
        "vertex": {
          "type": "string"
        }
      },
      "type": "object"
    },
    "at": {
      "anyOf": [
        {
          "description": "The point",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "description": "A note's point; null: the default"
    },
    "b": {
      "anyOf": [
        {
          "additionalProperties": false,
          "description": "The second pick: a body (\"F2.b0\") with an optional face, edge or vertex by its name, or a datum (\"F5\", \"xy\"), or, for a note's first pick only, a sketch (\"F3\", planar or 3D) with one curve (\"c4\") or point (\"p2\") of it, construction geometry too, with the occurrence that places it (\"O1/O4\"; left out in the root)",
          "properties": {
            "along": {
              "description": "Where on the sketch's curve the arrow points: the share of the way along it from its start; the middle when left out. A note's at (a click on the curve) sets it",
              "maximum": 1,
              "minimum": 0,
              "type": "number"
            },
            "body": {
              "type": "string"
            },
            "curve": {
              "description": "The sketch's curve, c<n>",
              "type": "string"
            },
            "datum": {
              "type": "string"
            },
            "edge": {
              "type": "string"
            },
            "face": {
              "type": "string"
            },
            "gone": {
              "description": "Set by the model when the sketch's curve or point was deleted; leave it out",
              "type": "boolean"
            },
            "occurrence": {
              "type": "string"
            },
            "point": {
              "description": "The sketch's point, p<n>",
              "type": "string"
            },
            "sketch": {
              "description": "A sketch whose curve or point a note points at",
              "type": "string"
            },
            "vertex": {
              "type": "string"
            }
          },
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "description": "The second pick; null: none"
    },
    "cmd": {
      "const": "edit_annotation"
    },
    "color": {
      "description": "#rrggbb, or auto (the automatic color)",
      "type": "string"
    },
    "format": {
      "additionalProperties": false,
      "description": "A dimension's format; only the fields given change, null sets one back",
      "properties": {
        "after": {
          "description": "Own text after the value (THRU)",
          "type": "string"
        },
        "alternate_units": {
          "description": "Alternate Units: the length again after its own, 12 mm / .47 in or 12 mm / 1/2\"; off: none; null: the drawing's (none in the model)",
          "enum": [
            "off",
            "fractional_inches",
            "feet_inches",
            "mm",
            "cm",
            "m",
            "in",
            "ft",
            null
          ],
          "type": [
            "string",
            "null"
          ]
        },
        "before": {
          "description": "Own text before the value (4 x)",
          "type": "string"
        },
        "decimals": {
          "description": "Decimals shown; left out: up to three without trailing zeros",
          "maximum": 6,
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "fraction_precision": {
          "description": "The denominator its fractions are rounded to (1/2 to 1/64 inch); null: the drawing's",
          "enum": [
            2,
            4,
            8,
            16,
            32,
            64,
            null
          ],
          "type": [
            "integer",
            "null"
          ]
        },
        "length_display": {
          "description": "Its own Length Display over its sheet's: decimals of the sheet's unit, fractional inches (122 1/2\"), feet and fractional inches (10' 2 1/2\") or decimals of a unit; null: the sheet's (a drawing's Length Display on an inch or foot sheet)",
          "enum": [
            "decimal",
            "fractional_inches",
            "feet_inches",
            "mm",
            "cm",
            "m",
            "in",
            "ft",
            null
          ],
          "type": [
            "string",
            "null"
          ]
        },
        "prefix": {
          "description": "In place of the kind's (Ø, R); \"\" for none",
          "type": [
            "string",
            "null"
          ]
        },
        "replace": {
          "description": "A text in place of the value and its tolerance",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "frame": {
      "additionalProperties": false,
      "description": "A feature control frame's geometric tolerance (ISO 1101)",
      "properties": {
        "characteristic": {
          "enum": [
            "straightness",
            "flatness",
            "circularity",
            "cylindricity",
            "line_profile",
            "surface_profile",
            "parallelism",
            "perpendicularity",
            "angularity",
            "position",
            "concentricity",
            "symmetry",
            "circular_runout",
            "total_runout"
          ],
          "type": "string"
        },
        "datums": {
          "description": "The datums' letters, in order of precedence",
          "items": {
            "type": "string"
          },
          "maxItems": 3,
          "type": "array"
        },
        "diameter": {
          "default": false,
          "description": "A cylindrical zone (Ø)",
          "type": "boolean"
        },
        "modifier": {
          "description": "A material condition (ISO 2692)",
          "enum": [
            "M",
            "L"
          ],
          "type": "string"
        },
        "value": {
          "description": "The zone's width, mm",
          "exclusiveMinimum": 0,
          "type": "number"
        }
      },
      "required": [
        "characteristic",
        "value"
      ],
      "type": "object"
    },
    "group": {
      "description": "A group's name; null: none",
      "type": [
        "string",
        "null"
      ]
    },
    "kind": {
      "description": "What it is",
      "enum": [
        "distance",
        "angle",
        "offset",
        "axis_distance",
        "center_distance",
        "radius",
        "diameter",
        "note",
        "datum",
        "frame",
        "hole_callout",
        "material",
        "process_note"
      ],
      "type": "string"
    },
    "letter": {
      "description": "A datum label's letter",
      "type": "string"
    },
    "line_offset": {
      "description": "The dimension line's offset or an angle's arc radius, mm; null: automatic",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The annotation (measurement) by its name (Distance1)",
      "minLength": 1,
      "type": "string"
    },
    "names": {
      "description": "Several annotations by their names",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "new_name": {
      "description": "Its new name",
      "type": "string"
    },
    "on": {
      "description": "A frame's dimension it stands under; null: a leader again",
      "type": [
        "string",
        "null"
      ]
    },
    "plane": {
      "anyOf": [
        {
          "additionalProperties": false,
          "description": "The plane it lies in: {\"normal\": [x, y, z]} (with \"x\", the direction a note's or a diameter's text runs along), directions in the first pick's own coordinates; or {\"pick\": <pick>}, a planar face or datum plane it lies parallel to. Left out: chosen from the picks",
          "properties": {
            "normal": {
              "description": "A direction its plane is square to",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "pick": {
              "additionalProperties": false,
              "description": "A planar face or a datum plane: a body (\"F2.b0\") with an optional face, edge or vertex by its name, or a datum (\"F5\", \"xy\"), or, for a note's first pick only, a sketch (\"F3\", planar or 3D) with one curve (\"c4\") or point (\"p2\") of it, construction geometry too, with the occurrence that places it (\"O1/O4\"; left out in the root)",
              "properties": {
                "along": {
                  "description": "Where on the sketch's curve the arrow points: the share of the way along it from its start; the middle when left out. A note's at (a click on the curve) sets it",
                  "maximum": 1,
                  "minimum": 0,
                  "type": "number"
                },
                "body": {
                  "type": "string"
                },
                "curve": {
                  "description": "The sketch's curve, c<n>",
                  "type": "string"
                },
                "datum": {
                  "type": "string"
                },
                "edge": {
                  "type": "string"
                },
                "face": {
                  "type": "string"
                },
                "gone": {
                  "description": "Set by the model when the sketch's curve or point was deleted; leave it out",
                  "type": "boolean"
                },
                "occurrence": {
                  "type": "string"
                },
                "point": {
                  "description": "The sketch's point, p<n>",
                  "type": "string"
                },
                "sketch": {
                  "description": "A sketch whose curve or point a note points at",
                  "type": "string"
                },
                "vertex": {
                  "type": "string"
                }
              },
              "type": "object"
            },
            "x": {
              "description": "The direction its text runs along",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its plane; null: chosen from the picks"
    },
    "shows": {
      "description": "How it is shown on the model: in full, by its name or by its number; drawings and STEP files always have it in full",
      "enum": [
        "full",
        "name",
        "number"
      ],
      "type": "string"
    },
    "text": {
      "description": "A note's text",
      "type": "string"
    },
    "text_offset": {
      "anyOf": [
        {
          "description": "[along, across], mm in its plane: the text from its default place (a note's from its arrow's point)",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "description": "[along, across], mm; null: the default place"
    },
    "tolerance": {
      "anyOf": [
        {
          "additionalProperties": false,
          "description": "A dimension's tolerance, mm for lengths and degrees for angles: {\"type\": \"symmetric\", \"value\"}, {\"type\": \"deviations\" or \"limits\", \"upper\", \"lower\"}, or {\"type\": \"fit\", \"code\" (ISO 286, H7, g6), \"deviations\"}",
          "properties": {
            "code": {
              "type": "string"
            },
            "deviations": {
              "default": false,
              "type": "boolean"
            },
            "lower": {
              "type": "number"
            },
            "type": {
              "enum": [
                "symmetric",
                "deviations",
                "limits",
                "fit"
              ],
              "type": "string"
            },
            "upper": {
              "type": "number"
            },
            "value": {
              "type": "number"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its tolerance; null: none"
    },
    "visible": {
      "description": "Shown",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "edit_annotation",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Annotations > `edit_annotation`

| Command | Fields | Result |
|---|---|---|
| `edit_annotation` | `name`, or `names` of several; any of `new_name`, `kind`, `color`, `group`, `visible`, `shows`, `a`, `b`, `plane`, `line_offset`, `text_offset`, `format` (only the format's fields given change), `tolerance`, `text`, `at`, `letter`, `frame` (whole), `on` (`null`: a leader again); `null` sets a field back to its default | `changed`; one undo step `Edit Distance1` / `Edit 3 annotations`, none when nothing changes |

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

### Annotations > Datums and feature control frames

`add_annotation` makes a datum of a `letter` (or `kind: "datum"`), a
frame of a `frame`; `edit_annotation` changes `letter`, `frame` (whole)
and `on`. Frames referring to a datum whose letter changes refer to the
new letter, the model's and every drawing's (the same step; refused when
a frame would then refer to a letter twice: `Frame1: datum C is referred
to twice`); the letters a frame refers to and its `on` are stored
trimmed. A datum or a frame on a leader stands on a face, an edge, an
axis or a plane: a vertex or a datum point is refused (`a datum label
stands on a face, an edge, an axis or a plane, not on a point`), and one
left on a point by a deleted dimension is broken with the reason. A
frame's datum is one label's letter: common datums (`A-B`, one datum from
two features) are not supported. A letter in use is refused: `datum A
exists` (a model datum's), `datum A exists: a datum label of Drawing1` (a
drawing's). The model's and the drawings' datum labels share one set of
letters ([Annotations on drawing views](#annotations-on-drawing-views)).

## Annotations on drawing views

**Datum letters** are one set for the model and its drawings: a datum
label of a drawing takes the first letter that neither the model's nor
any drawing's datum labels have and no frame refers to (the model's
[`next_datum_letter`](#next_datum_letter), which counts the drawings'
too), and a letter in use anywhere is refused (`datum A exists: DatumA`,
`datum B exists: a datum label of Drawing1`), in the model as on a
drawing. An edit that keeps an annotation's letter is no new claim (a file
where two drawings share a letter edits as it is). A copy of a component
(Paste New, Insert Component as a copy) gives its drawings' datum labels
the next free letters where theirs are in use in the design, and their
frames refer to the new letters. A datum's new letter reaches every frame
that refers to its old one, in the same undo step: a model datum's
(`edit_annotation` with `letter`) the model's frames and every
drawing's, a drawing datum's (`edit_drawing_annotation` with `letter`)
its own drawing's frames, the other drawings' and the model's. A frame,
of the model or of a drawing, warns of a datum no label has only when
neither the model nor any drawing has that label.

## Notes on sketch geometry

- **The click becomes the place along the curve.** `add_annotation`'s
  and `edit_annotation`'s `at` (in the sketch's component's coordinates,
  as a body pick's) is turned into the `along` of the curve's point
  nearest it and not kept as `at` (an `at` with a sketch pick in a file is
  refused: *a note on a sketch's curve keeps its place along the curve,
  not a point*). An edit with `at` alone moves the arrow along the same
  curve; with a new `a`, onto another one. The preview (`"preview":
  true`) does the same.

## A length's line dragged

A length without a planar pick has no `line_reach`: both zeros are at its
ends. The line dragged across alone is one `edit_annotation` with the
`line_offset` from the zero of the side it is released on; released between
the two zeros it goes to the nearer one. Moving a length's text with its
line is one `edit_annotation` with `line_offset` and `text_offset`; each
can still be set alone:

```json
{"cmd": "edit_annotation", "name": "Offset1", "line_offset": 18, "text_offset": [4, 0]}
```

Code: `LineReach` (`core/model-api/src/annotations.rs`), `movedLength`,
`movedLengthLine` (`app/view/MeasurementDrawing.cpp`). Tests:
`an_offset_of_planes_leaves_the_body_at_its_outline`
(`core/model-api/src/annotations.rs`),
`a_dimension_is_drawn_in_its_plane_relative_to_its_picks`
(`core/model-tests/analysis/src/annotation_tests.rs`).

### Visibility and display > The eyes of a component's folders

- `annotations`: the root's Annotations folder in the Browser, which holds
  all the design's annotations (the `annotations` query's). Hidden, the
  application draws none of them in the view and none can be picked
  there; each one's own light bulb (`set_measurement_visible`,
  `edit_annotation`'s `visible`) stays as it is and can still be changed,
  and the `annotations` query lists them with their own `visible`. A
  drawing brings in the annotations by their own light bulbs
  (`drawing_model_items`), as a hidden Bodies folder leaves a drawing's
  bodies as they are. Kept in the file as `"display": {"folders": {"C0":
  {"annotations": true}}}`.
