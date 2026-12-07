{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "add_annotation",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/add_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/add_annotation.json)

Annotations

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/add_annotation.json)

## Native command JSON Schema

Adds an annotation: a dimension of one or two picks or a leader note (a note, datum label, feature control frame, hole callout, material or process note) on one, ISO 129 style in mm. Result: name, kind; with preview the annotation it would add, nothing stored. Its reference: model\_reference \{"command": "add\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` object ` | Yes | The first pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), with the occurrence that places it ("O1/O4"; left out in the root) |  |
| ` cmd ` | ` "add_annotation" ` | Yes |  |  |
| ` at ` | ` array ` of (` number `) | No | A note's, datum's or frame's point as picked, in the pick's own coordinates | minItems: ` 3 `; maxItems: ` 3 ` |
| ` b ` | ` object ` | No | The second pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), with the occurrence that places it ("O1/O4"; left out in the root) |  |
| ` color ` | ` string ` | No | #rrggbb, or auto (the automatic colour) |  |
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

- ` body ` — ` string `
- ` datum ` — ` string `
- ` edge ` — ` string `
- ` face ` — ` string `
- ` occurrence ` — ` string `
- ` vertex ` — ` string `

### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` b `

- ` body ` — ` string `
- ` datum ` — ` string `
- ` edge ` — ` string `
- ` face ` — ` string `
- ` occurrence ` — ` string `
- ` vertex ` — ` string `

### Structure: ` format `

- ` after ` — ` string `: Own text after the value (THRU)
- ` before ` — ` string `: Own text before the value (4 x)
- ` decimals ` — ` integer \| null `: Decimals shown; left out: up to three without trailing zeros; minimum: ` 0 `; maximum: ` 6 `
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
- ` pick ` — ` object `: A planar face or a datum plane: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), with the occurrence that places it ("O1/O4"; left out in the root)
    - ` body ` — ` string `
    - ` datum ` — ` string `
    - ` edge ` — ` string `
    - ` face ` — ` string `
    - ` occurrence ` — ` string `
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
      "description": "The first pick: a body (\"F2.b0\") with an optional face, edge or vertex by its name, or a datum (\"F5\", \"xy\"), with the occurrence that places it (\"O1/O4\"; left out in the root)",
      "properties": {
        "body": {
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
        "occurrence": {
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
      "description": "The second pick: a body (\"F2.b0\") with an optional face, edge or vertex by its name, or a datum (\"F5\", \"xy\"), with the occurrence that places it (\"O1/O4\"; left out in the root)",
      "properties": {
        "body": {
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
        "occurrence": {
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
      "description": "#rrggbb, or auto (the automatic colour)",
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
          "description": "A planar face or a datum plane: a body (\"F2.b0\") with an optional face, edge or vertex by its name, or a datum (\"F5\", \"xy\"), with the occurrence that places it (\"O1/O4\"; left out in the root)",
          "properties": {
            "body": {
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
            "occurrence": {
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Annotations

| Command | Fields | Result |
|---|---|---|
| `add_annotation` | `a`, `b`, `kind` (as `add_measurement` chooses it when left out; `note` when a `text` is given), `name`, `color`, `group`, `visible`, the fields above, `view`, and `preview` | `name`, `kind`; undo step `Add Distance1`; with `preview`, the annotation it would add (below), nothing stored |

## Annotations

Dimensions and leader notes kept in the design (mitcad#702,
`core/model/src/document/annotations.rs`, `api/annotations.rs`,
`iso286.rs`), grown from the [measurement objects](#measurement-objects):
every measurement object is an annotation and the measurement commands are
short forms of these. ISO 129 style and millimetres. An annotation is a
dimension (`kind` one of the measurement kinds) or a leader note (`kind`
`note`); it has the measurement's `name`, `color`, `visible` and picks, and:

- **A view's suggestion.** `add_annotation`'s `view` is `{"direction"`
  (the way the view looks, from the eye), `"up"`, `"pixel"` (mm a pixel
  near the picks; still taken, no longer used since mitcad#902)`}`: what
  it leaves out is placed as it was seen — a
  note's plane square to the view (its text along the view's right); a
  length's plane a plane of its part (mitcad#894): of the planar faces at
  its picks that hold it (a face picked and the faces it meets, the faces
  of an edge or a vertex) and the coordinate planes turned to hold it, the
  one most facing the view (seen along the length, closer than 1e-6, the
  one most square to the view's up), its normal towards the eye; both kept
  in the first pick's own coordinates; a length's dimension line outside
  its bodies' extent as when left out (the view's upper side when both
  sides are as clear; without a body 2.5 text heights off on the view's
  upper side), stacked outside the parallel lines there — and kept as
  `plane` and `line_offset`. The other places are left to the defaults,
  in text heights, which follow the design's text height (mitcad#902: none
  in the view's pixels frozen when an annotation is added).

- **A preview** (mitcad#1097). `add_annotation` with `"preview": true`
  checks and places the annotation as it would be added (the same
  checks, the same refusals, the same view's suggestion) and returns it
  as the `annotations` query will list it once added — its `name` (the
  next free one), `kind`, `label`, `drawing` laid out after the
  annotations there, its texts' height with it among them — with
  `"preview": true`, without storing anything: the document and the
  undo stack stay as they were (one that would be broken at once is
  refused with why). The Make tab's Annotate panels draw it,
  dimmed, before Add, so the preview and the annotation added come from
  the same code (`core/model-tests/analysis/src/annotation_tests.rs`,
  `a_preview_is_what_add_annotation_adds_and_changes_nothing`).

### Annotations > Datums and feature control frames

`add_annotation` makes a datum of a `letter` (or `kind: "datum"`), a
frame of a `frame`; `edit_annotation` changes `letter`, `frame` (whole)
and `on` (`null` for a leader again). A datum still named by its letter
(`DatumA`) is renamed with a new letter (`DatumD`); frames referring to a
datum whose letter changes refer to the new letter (the same step; refused
when a frame would then refer to a letter twice: `Frame1: datum C is
referred to twice`); the letters a frame refers to and its `on` are
stored trimmed. A datum or a frame on a leader stands on a face, an
edge, an axis or a plane: a vertex or a datum point is refused (`a
datum label stands on a face, an edge, an axis or a plane, not on a
point`). Common datums (`A-B`, one datum from two features) are not
supported yet: a frame's datum is one label's letter. A datum, a frame
and a note keep their kind (`a frame stays a frame, a dimension a
dimension`); a letter in use is refused (`datum A exists`). Files keep
them as `annotations`; a file with one letter on two labels is refused
on load as an edit would refuse it (`annotations[1]: datum A is
lettered on DatumA and on DatumB`, mitcad#713). A frame under a
dimension whose pick is a vertex, a datum point or a whole body goes
onto a leader with another pick in the same edit (`"on": null, "a": …,
"at": …`): the check takes the new pick.

`{"query": "next_datum_letter"}` gives the letter a new datum label
takes when none is given (`{"letter": "C"}`), for an application to
offer: neither a label's nor one a frame refers to; `every datum letter
is in use` when none is left (and so for `add_annotation` without a
letter).

## Annotations' look: text height, Auto colour and placement

**Auto colour.** A new annotation's `color` is `auto` when none is given
(`add_annotation`, `add_measurement`): no colour of its own, the neutral
annotation colour the application draws it in, which follows the view's
background tone (near-black on a light background, light grey on a dark
one). `color` takes `auto` in any case as it takes `#rrggbb`. The six
colours new annotations took in turn before (`#d9480f`, `#1971c2`,
`#2f9e44`, `#c2255c`, `#7048e8`, `#e67700`) were the program's, not the
user's: an annotation stored in a design file with one of them is read as
`auto` (and saved so). A colour given in a command, or any other stored
one, stays the annotation's own.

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
  `F5:hole2.cbore_wall`, … or named after one): the exported drawing's
  callout engine (`mitcad_model_drawing::compose::hole_callout`, there in
  words, here in ISO 129-1's symbols) — the count of the feature's holes
  (`4x`, none for one), the thread of a tapped hole (`M6x1 - 6H`, `LH` for
  a left-handed one, a custom thread's size and starts, `10x1.5 2
  STARTS`) or `Ø` and the drill's diameter (a tapped hole's bore, its
  thread's minor diameter), then `THRU` or `↧` and the depth (a hole to an
  object: its wall's length); a thread along part of the wall has its
  depth on the first line and the drill's size and depth on the second;
  then the counterbore (`⌴ Ø11 ↧ 6.8`; a counterdrill's too) or the
  countersink (`⌵ Ø12 × 90°`). Lengths in the document's unit as the
  drawings write them (two decimals in millimetres at most).

- A round face of a thread feature: its thread (`M10x1.5 - 6g`) and `↧`
  its length when it has one.

- A face of a shaft spline (or an edge between it and another face):
  its designation, `EXT 24z x 2.5m x 30P x f ISO 4156` ([Shaft
  splines](commands.md#shaft-splines), mitcad#2646).

- Any other round face or edge: its diameter (`Ø20`).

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
