{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_measurement",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_measurement.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_measurement.json)

Measurement objects

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_measurement.json)

## Native command JSON Schema

Keeps a measurement (a dimension annotation) of one or two picks, measured at the timeline marker whenever asked. Result: name, kind. Its reference: model\_reference \{"command": "add\_measurement"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` object ` | Yes | The first pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), or, for a note's first pick only, a sketch ("F3", planar or 3D) with one curve ("c4") or point ("p2") of it, construction geometry too, with the occurrence that places it ("O1/O4"; left out in the root) |  |
| ` cmd ` | ` "add_measurement" ` | Yes |  |  |
| ` b ` | ` object ` | No | The second pick: a body ("F2.b0") with an optional face, edge or vertex by its name, or a datum ("F5", "xy"), or, for a note's first pick only, a sketch ("F3", planar or 3D) with one curve ("c4") or point ("p2") of it, construction geometry too, with the occurrence that places it ("O1/O4"; left out in the root) |  |
| ` color ` | ` string ` | No | #rrggbb, or auto (the automatic color) |  |
| ` kind ` | ` string ` | No | What it measures; left out: what the picks give first | enum: ` ["distance", "angle", "offset", "axis_distance", "center_distance", "radius", "diameter"] ` |
| ` name ` | ` string ` | No | Its name; default the next free \<Kind\>\<n\> (Distance1) |  |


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

### Upstream examples (not replay-verified)

```json
[
  {
    "a": {
      "datum": "xy"
    },
    "b": {
      "datum": "yz"
    },
    "cmd": "add_measurement",
    "kind": "angle"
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
    "cmd": "add_measurement",
    "color": "#ff8000",
    "kind": "offset"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keeps a measurement (a dimension annotation) of one or two picks, measured at the timeline marker whenever asked. Result: name, kind. Its reference: model_reference {\"command\": \"add_measurement\"}.",
  "examples": [
    {
      "a": {
        "datum": "xy"
      },
      "b": {
        "datum": "yz"
      },
      "cmd": "add_measurement",
      "kind": "angle"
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
      "cmd": "add_measurement",
      "color": "#ff8000",
      "kind": "offset"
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
      "const": "add_measurement"
    },
    "color": {
      "description": "#rrggbb, or auto (the automatic color)",
      "type": "string"
    },
    "kind": {
      "description": "What it measures; left out: what the picks give first",
      "enum": [
        "distance",
        "angle",
        "offset",
        "axis_distance",
        "center_distance",
        "radius",
        "diameter"
      ],
      "type": "string"
    },
    "name": {
      "description": "Its name; default the next free <Kind><n> (Distance1)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "a"
  ],
  "title": "add_measurement",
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

Measurement objects

| Command | Fields | Result |
|---|---|---|
| `add_measurement` | `a`, `b` (optional), `kind` (optional), `name` (the next free `<Kind><n>` when left out), `color` (`auto` when left out) | `name`, `kind`; undo step `Add Distance1` |

## Measurement objects

The kinds (`kind`) and the picks they take:

- **Kept.** `add_measurement` measures the picks first and refuses those
  that are not there (`the measurement's picks: …`) and a kind they do not
  have (`the picks have no offset; they have distance, angle`). Without a
  `kind` it takes the first the picks have of: a circle's `diameter` (an
  arc's `radius`); of two picks `offset`, then `axis_distance`, then
  `center_distance`, then `distance` (each when longer than 1e-6 mm), then
  `angle` (two picks that touch), else `distance`. One pick without a
  circle has nothing to keep. Names are the measurements' own (an
  analysis or a body may have the same). `set_measurement_kind` refuses a
  kind the picks do not have now. The picks are placed and refused as the
  `measure` query's ([Selections by names and as
  entities](#selections-by-names-and-as-entities)).

## Annotations

**Checked.** A note points at one pick, which gives it a point (a body
picked without `at` gives none), and needs a text; it has no format or
tolerance, a dimension no `text`; a note stays a note and a dimension a
dimension (a datum, a frame and a note keep their kind: `a frame stays a
frame, a dimension a dimension`). A fit code is a length's (`a fit code
is a length's tolerance`); codes not covered are refused with the
reason. Other picks or another kind draw the dimension afresh (its places
back to the defaults; between an angle and a length its tolerance
dropped too, here and in `set_measurement_kind`); picks whose kind is gone
take their first (as `add_measurement`'s default). Another first pick
drops a `plane` direction and a note's `at` (kept in the old pick's
coordinates) unless given anew; a note edited so must still give a point,
as when added. Errors besides the measurement's: `the plane: its pick is
not there: …`, `the plane: its pick is not a planar face or a datum
plane`, `the note's pick has no point to point at: …` (a body picked
without a point).

### Annotations > `add_annotation`

| Command | Fields | Result |
|---|---|---|
| `add_annotation` | `a`, `b`, `kind` (as `add_measurement` chooses it when left out; `note` when a `text` is given; `datum` when a `letter` is given; `frame` when a `frame` is given; `hole_callout`, `material` and `process_note` only when given), `name` (the kind's next free one: `Distance1`, `Note1`, `DatumA`, `Frame1`, `HoleCallout1`), `color` (`#rrggbb` or `auto`, the default), `group`, `visible`, the fields of [Annotations](#annotations), `view`, `preview` | `name`, `kind`; undo step `Add Distance1`; with `preview`, the annotation it would add, nothing stored |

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
