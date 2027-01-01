{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.gdt.choices",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.gdt.choices.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.gdt.choices.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.gdt.choices.json)

## Input JSON Schema

What a pick of \`controls\` (or frame \`frame\`'s) may take, for \`characteristic\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` characteristic ` | [` GdtCharacteristic `](#input-json-schema-type-gdtcharacteristic) | Yes |  |  |
| ` pick ` | [` PickKind `](#input-json-schema-type-pickkind) | Yes | \`surface\` (an edge or a face), \`diameter\` (a cylinder's or a circular edge's diameter dimension) or \`size\` (any other size dimension). |  |


### Referenced types

#### Input JSON Schema type GdtCharacteristic

` string `

The geometric characteristic a frame controls; enum: ` ["straightness", "flatness", "roundness", "cylindricity", "line_profile", "surface_profile", "parallelism", "perpendicularity", "angularity", "position", "concentricity", "symmetry", "circular_runout", "total_runout"] `


#### Input JSON Schema type PickKind

` string `

enum: ` ["surface", "size", "diameter"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GdtCharacteristic": {
      "description": "The geometric characteristic a frame controls",
      "enum": [
        "straightness",
        "flatness",
        "roundness",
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
    "PickKind": {
      "enum": [
        "surface",
        "size",
        "diameter"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What a pick of `controls` (or frame `frame`'s) may take, for `characteristic`.",
  "properties": {
    "characteristic": {
      "$ref": "#/$defs/GdtCharacteristic"
    },
    "pick": {
      "$ref": "#/$defs/PickKind",
      "description": "`surface` (an edge or a face), `diameter` (a cylinder's or a circular edge's diameter\ndimension) or `size` (any other size dimension)."
    }
  },
  "required": [
    "pick",
    "characteristic"
  ],
  "title": "ChoicesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` characteristics ` | ` array ` of ([` ChoiceResult `](#output-json-schema-type-choiceresult)) | Yes |  |  |
| ` letters ` | ` array ` of (` string `) | Yes | The datum letters on the drawing, by id. |  |
| ` needs_datum ` | ` boolean ` | Yes |  |  |
| ` options ` | ` array ` of ([` ChoiceResult `](#output-json-schema-type-choiceresult)) | Yes | diameter, maximum/least material, projected and datums, each with why it is closed. |  |
| ` standard ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` next_letter ` | ` string \| null ` | No | The letter a new datum feature gets. |  |


### Structure: ` characteristics `

- ` Array item ` — [` ChoiceResult `](#output-json-schema-type-choiceresult)

### Structure: ` letters `

- ` Array item ` — ` string `

### Structure: ` options `

- ` Array item ` — [` ChoiceResult `](#output-json-schema-type-choiceresult)

### Referenced types

#### Output JSON Schema type ChoiceResult

` object `

One choice and why it is closed, when it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why_not ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ChoiceResult": {
      "description": "One choice and why it is closed, when it is.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "why_not": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "characteristics": {
      "items": {
        "$ref": "#/$defs/ChoiceResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "letters": {
      "description": "The datum letters on the drawing, by id.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "needs_datum": {
      "type": "boolean"
    },
    "next_letter": {
      "description": "The letter a new datum feature gets.",
      "type": [
        "string",
        "null"
      ]
    },
    "options": {
      "description": "diameter, maximum/least material, projected and datums, each with why it is closed.",
      "items": {
        "$ref": "#/$defs/ChoiceResult"
      },
      "type": "array"
    },
    "standard": {
      "type": "string"
    }
  },
  "required": [
    "standard",
    "characteristics",
    "options",
    "needs_datum",
    "letters"
  ],
  "title": "ChoicesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
pick: surface (an edge or a face) | diameter (a cylinder's or a circular edge's diameter dimension, which also takes runout, of the surface it measures) | size (any other size dimension); characteristic → the drawing's standard, each characteristic with why_not when the pick or standard refuses it, the options (diameter, material, projected, datums) with why_not, needs_datum, the datum letters on the drawing and the next free one. Read-only.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.gdt.choices",
  "label": "GD&T Choices",
  "panel": "",
  "params": "pick: surface (an edge or a face) | diameter (a cylinder's or a circular edge's diameter dimension, which also takes runout, of the surface it measures) | size (any other size dimension); characteristic → the drawing's standard, each characteristic with why_not when the pick or standard refuses it, the options (diameter, material, projected, datums) with why_not, needs_datum, the datum letters on the drawing and the next free one. Read-only.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
