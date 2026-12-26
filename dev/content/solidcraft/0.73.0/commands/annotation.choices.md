{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.73.0",
  "title": "annotation.choices",
  "type": "reference",
  "url": "/solidcraft/0.73.0/commands/annotation.choices.html"
}

[Registry JSON](../../../../solidcraft/0.73.0/commands/annotation.choices.json) · [Exact engine.describe JSON](../../../../solidcraft/0.73.0/describe/annotation.choices.json)

## Input JSON Schema

What \`annotation.choices\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` characteristic ` | [` GdtCharacteristic `](#input-json-schema-type-gdtcharacteristic) | Yes |  |  |
| ` pick ` | [` ModelPickKind `](#input-json-schema-type-modelpickkind) | Yes |  |  |
| ` component ` | ` integer ` | No |  | default: ` 0 `; minimum: ` 0 `; format: ` "uint64" ` |


### Referenced types

#### Input JSON Schema type GdtCharacteristic

` string `

The geometric characteristic a frame controls; enum: ` ["straightness", "flatness", "roundness", "cylindricity", "line_profile", "surface_profile", "parallelism", "perpendicularity", "angularity", "position", "concentricity", "symmetry", "circular_runout", "total_runout"] `


#### Input JSON Schema type ModelPickKind

` string `

What a model frame is on: a surface (a face or an edge), or a size dimension on its plane. enum: ` ["surface", "size"] `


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
    "ModelPickKind": {
      "description": "What a model frame is on: a surface (a face or an edge), or a size dimension on its plane.",
      "enum": [
        "surface",
        "size"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.choices` takes.",
  "properties": {
    "characteristic": {
      "$ref": "#/$defs/GdtCharacteristic"
    },
    "component": {
      "default": 0,
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "pick": {
      "$ref": "#/$defs/ModelPickKind"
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

What \`annotation.choices\` returns: \`drawing.gdt.choices\`' reply for a component.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` characteristics ` | ` array ` of ([` ChoiceResult `](#output-json-schema-type-choiceresult)) | Yes |  |  |
| ` letters ` | ` array ` of (` string `) | Yes |  |  |
| ` needs_datum ` | ` boolean ` | Yes |  |  |
| ` options ` | ` array ` of ([` ChoiceResult `](#output-json-schema-type-choiceresult)) | Yes |  |  |
| ` standard ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` next_letter ` | ` string \| null ` | No |  |  |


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
  "description": "What `annotation.choices` returns: `drawing.gdt.choices`' reply for a component.",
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
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "needs_datum": {
      "type": "boolean"
    },
    "next_letter": {
      "type": [
        "string",
        "null"
      ]
    },
    "options": {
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
component?: id; pick: surface (a face or an edge) | size (a size dimension); characteristic → as drawing.gdt.choices: the component's standard, each characteristic with why_not, the options with why_not, needs_datum, the component's datum letters and the next free one. Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.choices",
  "label": "Annotation Choices",
  "panel": "",
  "params": "component?: id; pick: surface (a face or an edge) | size (a size dimension); characteristic → as drawing.gdt.choices: the component's standard, each characteristic with why_not, the options with why_not, needs_datum, the component's datum letters and the next free one. Read-only.",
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
| 0.73.0 (current) | metadata changed | input: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
