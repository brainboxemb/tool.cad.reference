{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_annotation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_annotation.json)

Annotations \> \`add\_annotation\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_annotation.json)

## Native command JSON Schema

Adds an annotation: a dimension of one or two picks or a leader note (a note, datum label, feature control frame, hole callout, material or process note) on one, ISO 129 style in mm. Result: name, kind; with preview the annotation it would add, nothing stored. Its reference: model\_reference \{"command": "add\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` object ` | Yes | The first pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), or, for a note's first pick only, a sketch ("F3", planar or 3D) with one curve ("c4") or point ("p2") of it, construction geometry too, with the occurrence that places it ("O1/O4"; left out in the root) |  |
| ` cmd ` | ` "add_annotation" ` | Yes |  |  |
| ` at ` | ` array ` of (` number `) | No | A note's, datum's or frame's point as picked, in the pick's own coordinates | minItems: ` 3 `; maxItems: ` 3 ` |
| ` b ` | ` object ` | No | The second pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), or, for a note's first pick only, a sketch ("F3", planar or 3D) with one curve ("c4") or point ("p2") of it, construction geometry too, with the occurrence that places it ("O1/O4"; left out in the root) |  |
| ` color ` | ` string ` | No | #rrggbb, or auto (the automatic color) |  |
| ` format ` | ` object ` | No | A dimension's format |  |
| ` frame ` | ` object ` | No | A feature control frame's geometric tolerance (ISO 1101) |  |
| ` group ` | ` string ` | No | A group's name (Manufacturing) |  |
| ` kind ` | ` string ` | No | What it is; left out: what the picks give first, note when a text is given | enum: ` ["distance", "angle", "offset", "axis_distance", "center_distance", "radius", "diameter", "note", "datum", "frame", "hole_callout", "material", "process_note"] ` |
| ` letter ` | ` string ` | No | A datum label's letter; default the next free one |  |
| ` line_offset ` | ` number ` | No | A length's dimension line from its ends, mm, signed; an angle's arc radius; left out: placed automatically |  |
| ` name ` | ` string ` | No | Its name; default the next free \<Kind\>\<n\> |  |
| ` on ` | ` string ` | No | A frame: the dimension (its name) it stands under instead of a leader |  |
| ` plane ` | ` object ` | No | The plane it lies in: \{"normal": \[x, y, z\]\} (with "x", the direction a note's or a diameter's text runs along), directions in the first pick's own coordinates; or \{"pick": \<pick\>\}, a planar face or datum plane it lies parallel to. Left out: chosen from the picks |  |
| ` preview ` | ` boolean ` | No | Only what it would add, nothing stored | default: ` false ` |
| ` text ` | ` string ` | No | A note's text, lines split at \\n |  |
| ` text_offset ` | ` array ` of (` number `) | No | \[along, across\], mm in its plane: the text from its default place (a note's from its arrow's point) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` tolerance ` | ` object ` | No | A dimension's tolerance, mm for lengths and degrees for angles: \{"type": "symmetric", "value"\}, \{"type": "deviations" or "limits", "upper", "lower"\}, or \{"type": "fit", "code" (ISO 286, H7, g6), "deviations"\} |  |
| ` view ` | ` object ` | No | The view it is added in, which suggests its plane and side: direction (the way the view looks), up, pixel (taken, not used) |  |
| ` visible ` | ` boolean ` | No | Shown | default: ` true ` |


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

- ` Array item ` — ` number `

### Structure: ` b `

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

### Structure: ` plane `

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

### Structure: ` text_offset `

- ` Array item ` — ` number `

### Structure: ` tolerance `

- ` code ` — ` string `
- ` deviations ` — ` boolean `: default: ` false `
- ` lower ` — ` number `
- ` type ` — ` string ` (required in this object): enum: ` ["symmetric", "deviations", "limits", "fit"] `
- ` upper ` — ` number `
- ` value ` — ` number `

### Structure: ` view `

- ` direction ` — ` array ` of (` number `) (required in this object): The way the view looks, from the eye; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` pixel ` — ` number `
- ` up ` — ` array ` of (` number `): The view's up; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": {
      "datum": "xy"
    },
    "at": [
      0,
      0,
      0
    ],
    "cmd": "add_annotation",
    "kind": "note",
    "text": "Bead blast"
  },
  {
    "a": {
      "body": "F2.b0",
      "face": "F2:top"
    },
    "b": {
      "body": "F2.b0",
      "face": "F2:bottom"
    },
    "cmd": "add_annotation",
    "format": {
      "decimals": 1
    },
    "kind": "offset",
    "tolerance": {
      "type": "symmetric",
      "value": 0.1
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds an annotation: a dimension of one or two picks or a leader note (a note, datum label, feature control frame, hole callout, material or process note) on one, ISO 129 style in mm. Result: name, kind; with preview the annotation it would add, nothing stored. Its reference: model_reference {\"command\": \"add_annotation\"}.",
  "examples": [
    {
      "a": {
        "datum": "xy"
      },
      "at": [
        0,
        0,
        0
      ],
      "cmd": "add_annotation",
      "kind": "note",
      "text": "Bead blast"
    },
    {
      "a": {
        "body": "F2.b0",
        "face": "F2:top"
      },
      "b": {
        "body": "F2.b0",
        "face": "F2:bottom"
      },
      "cmd": "add_annotation",
      "format": {
        "decimals": 1
      },
      "kind": "offset",
      "tolerance": {
        "type": "symmetric",
        "value": 0.1
      }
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
      "description": "A note's, datum's or frame's point as picked, in the pick's own coordinates",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "b": {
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
    "cmd": {
      "const": "add_annotation"
    },
    "color": {
      "description": "#rrggbb, or auto (the automatic color)",
      "type": "string"
    },
    "format": {
      "additionalProperties": false,
      "description": "A dimension's format",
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
      "description": "A group's name (Manufacturing)",
      "type": "string"
    },
    "kind": {
      "description": "What it is; left out: what the picks give first, note when a text is given",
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
      "description": "A datum label's letter; default the next free one",
      "type": "string"
    },
    "line_offset": {
      "description": "A length's dimension line from its ends, mm, signed; an angle's arc radius; left out: placed automatically",
      "type": "number"
    },
    "name": {
      "description": "Its name; default the next free <Kind><n>",
      "type": "string"
    },
    "on": {
      "description": "A frame: the dimension (its name) it stands under instead of a leader",
      "type": "string"
    },
    "plane": {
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
    "preview": {
      "default": false,
      "description": "Only what it would add, nothing stored",
      "type": "boolean"
    },
    "text": {
      "description": "A note's text, lines split at \\n",
      "type": "string"
    },
    "text_offset": {
      "description": "[along, across], mm in its plane: the text from its default place (a note's from its arrow's point)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "tolerance": {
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
    "view": {
      "additionalProperties": false,
      "description": "The view it is added in, which suggests its plane and side: direction (the way the view looks), up, pixel (taken, not used)",
      "properties": {
        "direction": {
          "description": "The way the view looks, from the eye",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "pixel": {
          "type": "number"
        },
        "up": {
          "description": "The view's up",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "direction"
      ],
      "type": "object"
    },
    "visible": {
      "default": true,
      "description": "Shown",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "a"
  ],
  "title": "add_annotation",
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

Annotations > `add_annotation`

| Command | Fields | Result |
|---|---|---|
| `add_annotation` | `a`, `b`, `kind` (as `add_measurement` chooses it when left out; `note` when a `text` is given; `datum` when a `letter` is given; `frame` when a `frame` is given; `hole_callout`, `material` and `process_note` only when given), `name` (the kind's next free one: `Distance1`, `Note1`, `DatumA`, `Frame1`, `HoleCallout1`), `color` (`#rrggbb` or `auto`, the default), `group`, `visible`, the fields of [Annotations](#annotations), `view`, `preview` | `name`, `kind`; undo step `Add Distance1`; with `preview`, the annotation it would add, nothing stored |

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

## Hole callouts and the reference look

**Hole callouts.** An annotation of the `kind` `hole_callout` points at a
hole: its `a` is a body's round face or edge (a hole's wall, its
counterbore's or countersink's face, or a rim between them), with `at`,
where the hole was clicked. It is a leader as a note is (no value, format,
tolerance or text of its own; `name` `HoleCallout1`, …), stored and
listed as the other annotations, edited and deleted by the same commands.
`add_annotation` needs `kind: "hole_callout"`; it is refused for a pick
that is no face or edge (`a hole callout points at a hole: its round face
or edge`) and for a face that gives no hole or circle. Its `label` is
`{"text": "4x Ø6.6 THRU / ⌴ Ø11 ↧ 6.8", "lines": ["4x Ø6.6 THRU", "⌴ Ø11 ↧
6.8"]}`, worked out whenever the annotations are asked for, so it follows
the hole's size, depth and thread:

- A hole of a hole feature (its face named `F5:hole2.wall`,
  `F5:hole2.cbore_wall`, … or named after one): the callout engine of
  drawings (`mitcad_model_drawing::compose::hole_callout`, there in words,
  here in ISO 129-1's symbols) — the count of the feature's holes (`4x`,
  none for one; with the copies of them, below), the thread of a tapped hole (`M6x1 - 6H`, a size of a
  standard without classes alone, `Rp 1/2`, `1/2-14 NPT`; `LH` for a
  left-handed one, a custom thread's size and starts, `10x1.5 2 STARTS`)
  or `Ø` and the drill's diameter (a tapped hole's bore, its thread's
  minor diameter), with the hole's `diameter_tolerance` when it has one
  (`Ø6.6 H7`; not on a copy of another diameter), then `THRU` or `↧` and
  the depth (a hole to an object: its wall's length); a thread along part of the wall has its depth on the
  first line and the drill's size and depth on the second; then the
  counterbore (`⌴ Ø11 ↧ 6.8`; a counterdrill's too) or the countersink
  (`⌵ Ø12 × 90°`). Lengths in the document's unit as the drawings write
  them (two decimals in millimetres at most).

- The count with copies: where a pattern, a mirror or a
  copying move made copies of the feature's holes, every hole of the
  feature on the pick's body, its own and the copies, copies of copies too
  (`F6:inst1(F4:inst2(F3:hole0.wall))`), each once whatever pieces its
  faces are in. Only what the body has counts: a copy left out of the
  pattern, or cut away since, does not. Neither does a copy of another
  size than the hole picked (a Size per Step, a stepped parameter, a
  table's row): not its diameter only, its depth, counterbore,
  countersink and thread too. Copies
  on other bodies are those bodies'. Without copies the count is the
  feature's points.

- A copy of another size than the hole writes its own sizes, as the
  pattern built it (`Document::copied_hole`,
  `core/model/src/document/copied_holes.rs`): a Size per Step's copy its
  diameters times its factor (`Ø7.2 THRU` for the first copy of an 8 mm
  hole at 90 %; a counterbore's, countersink's and counterdrill's too),
  its depths the hole's; a tapped hole's copy the thread size it takes in
  its series, as the `threads` query lists it. A copy built with [stepped
  parameters](solid-features.md#pattern-increments-boundary-and-overrides)
  has their values at that copy. One that a `scale` about the centre of
  mass, a mirror of a scaled copy or a pattern of the body scales whole has
  its depths scaled too, and so has a hole in a body scaled after it, its
  thread at the size it has there ([The thread of a body scaled after
  it](core.md#the-thread-of-a-body-scaled-after-it)). A hole to an object has the length of the copy's
  own wall. A copy of a [table_pattern](solid-features.md#table_pattern) has
  the values its row sets.

- A round face of a thread feature: its thread (`M10x1.5 - 6g`) and `↧`
  its length when it has one.

- The wall of a hole in a sheet that a later sheet feature built again has
  the same callout, threaded or tapped, by either of its names: the cut's
  own (`F5:side(c1)`) or the sheet's (`F3:sheet_side0(F5:sheet_curve(0))`).
  Every annotation and measurement picked by the one is measured by the other.

- A face of a shaft spline (or an edge between it and another face):
  its designation, `EXT 24z x 2.5m x 30P x f ISO 4156` ([Shaft
  splines](holes-machine-elements.md#shaft-splines)).

- A face of a shaft groove (or an edge of one): its designation
  (`DIN 471 - 25`, `DIN 6885-1 - 8 × 7 × 32`), and on the second line its
  width and its bottom's diameter or its depth with their tolerances
  (`1.3 H13 × Ø23.9 h12`, `8 N9 ↧ 4 +0.2/0`; [Shaft
  grooves](holes-machine-elements.md#shaft-grooves)).

- Any other round face or edge: its diameter (`Ø20`).

## Annotations' height, colour and placement

**Auto colour.** A new annotation's `color` is `auto` when none is given
(`add_annotation`, `add_measurement`): no colour of its own, the neutral
annotation colour the application draws it in, which follows the view's
background tone (near-black on a light background, light grey on a dark
one). `color` takes `auto` in any case as it takes `#rrggbb`. An
annotation stored in a design file with one of the program's former
default colours (`#d9480f`, `#1971c2`, `#2f9e44`, `#c2255c`, `#7048e8`,
`#e67700`) is read as `auto` (and saved so). A colour given in a command,
or any other stored one, stays the annotation's own.

## Notes on sketch geometry

```json
{"cmd": "add_annotation", "a": {"sketch": "F1", "curve": "c3"},
 "at": [20, 31, 0], "text": "Bar length less both clearances"}
→ {"name": "Note1", "kind": "note"}
{"query": "annotations"}
→ [{"name": "Note1", "kind": "note",
    "a": {"sketch": "F1", "curve": "c3", "along": 0.75},
    "features": ["F1"], "drawing": {"arrows": [{"tip": [20, 30, 0], …}], …}, …}]
```

- **The click becomes the place along the curve.** `add_annotation`'s
  and `edit_annotation`'s `at` (in the sketch's component's coordinates,
  as a body pick's) is turned into the `along` of the curve's point
  nearest it and not kept as `at` (an `at` with a sketch pick in a file is
  refused: *a note on a sketch's curve keeps its place along the curve,
  not a point*). An edit with `at` alone moves the arrow along the same
  curve; with a new `a`, onto another one. The preview (`"preview":
  true`) does the same.

## Material and process notes

An annotation of the `kind` `material` (a **material note**, `name`
`Material1`, …) or `process_note` (a **process note**, `ProcessNote1`,
…) points at a body: its `a` is a body with an optional face, edge or
vertex (with `at` where it was clicked, as a note's). It is a leader as a
note is (no value, format, tolerance or text of its own), stored and
listed as the other annotations, edited and deleted by the same commands;
no feature control frame stands under it. `add_annotation` needs its
`kind`; a pick that is no body's (a datum) is refused (`a material note
points at a body`, `a process note points at a body`), and so is a `text`
(`a material has no text of its own`).
