{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.paste",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.paste.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.paste.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.paste.json)

## Input JSON Schema

Paste the copied features as independent copies at the timeline marker: sketches get their own dimension parameters, features their own names, and references inside the copied set point at the copies. Body transfers are left out. One undo step. With \`from\_design\`, only sketch features are pasted, from the snapshot another design's copy left. Every key reads the same either way.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component the copies go into, by id or name. Default: the active one. |  |
| ` component_path ` | [` PastePath `](#input-json-schema-type-pastepath) | No | The placement of that component the copies are authored in, as occurrence ids. Default: the active placement for the active component, else the component's only placement. |  |
| ` from_design ` | ` boolean ` | No | True pastes the sketch features of the clipboard snapshot of another design, with their parameters. Default: false, the features copied in this design. |  |
| ` translate ` | [` PasteTranslation `](#input-json-schema-type-pastetranslation) | No | Move the copies' geometry by this much, in mm. Default: not moved. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type PastePath

` array ` of (` integer `)

The occurrence ids from the top of the design down to a placement. maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type PasteTranslation

` array ` of (` number `) \| ` object `

A distance in mm, as \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "PastePath": {
      "description": "The occurrence ids from the top of the design down to a placement.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "type": "array"
    },
    "PasteTranslation": {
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
      "description": "A distance in mm, as [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Paste the copied features as independent copies at the timeline marker: sketches get their own\ndimension parameters, features their own names, and references inside the copied set point at\nthe copies. Body transfers are left out. One undo step. With `from_design`, only sketch\nfeatures are pasted, from the snapshot another design's copy left. Every key reads the same\neither way.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component the copies go into, by id or name. Default: the active one."
    },
    "component_path": {
      "$ref": "#/$defs/PastePath",
      "description": "The placement of that component the copies are authored in, as occurrence ids. Default: the\nactive placement for the active component, else the component's only placement."
    },
    "from_design": {
      "description": "True pastes the sketch features of the clipboard snapshot of another design, with their\nparameters. Default: false, the features copied in this design.",
      "type": "boolean"
    },
    "translate": {
      "$ref": "#/$defs/PasteTranslation",
      "description": "Move the copies' geometry by this much, in mm. Default: not moved."
    }
  },
  "title": "PasteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.paste\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` array ` of ([` PasteError `](#output-json-schema-type-pasteerror)) | Yes | The pasted features that did not rebuild. |  |
| ` notices ` | ` array ` of (` string `) | Yes | What the paste left out or kept (body transfers, external face attachments, the bodies a moved copy is held to). |  |
| ` pasted ` | ` array ` of ([` Pasted `](#output-json-schema-type-pasted)) | Yes | The features made, in timeline order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` errors `

- ` Array item ` — [` PasteError `](#output-json-schema-type-pasteerror)

### Structure: ` notices `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` pasted `

- ` Array item ` — [` Pasted `](#output-json-schema-type-pasted)

### Referenced types

#### Output JSON Schema type PasteError

` object `

A pasted feature that did not rebuild.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it did not rebuild. |  |
| ` feature ` | ` integer ` | Yes | The pasted feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Pasted

` object `

A feature a paste made.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` string ` | Yes | The name of the feature it is a copy of. |  |
| ` id ` | ` integer ` | Yes | The new feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PasteError": {
      "description": "A pasted feature that did not rebuild.",
      "properties": {
        "error": {
          "description": "Why it did not rebuild.",
          "type": "string"
        },
        "feature": {
          "description": "The pasted feature, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "Pasted": {
      "description": "A feature a paste made.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "The name of the feature it is a copy of.",
          "type": "string"
        },
        "id": {
          "description": "The new feature, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "from"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.paste` returns.",
  "properties": {
    "errors": {
      "description": "The pasted features that did not rebuild.",
      "items": {
        "$ref": "#/$defs/PasteError"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "notices": {
      "description": "What the paste left out or kept (body transfers, external face attachments, the bodies a\nmoved copy is held to).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pasted": {
      "description": "The features made, in timeline order.",
      "items": {
        "$ref": "#/$defs/Pasted"
      },
      "type": "array"
    }
  },
  "required": [
    "pasted",
    "errors",
    "notices"
  ],
  "title": "PasteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
translate?: [x,y,z] (moves the copies' geometry); component?: where the copies go (default: the active one), component_path?: its placement (default: the active one, else its only one); the copies go at the marker, each where its original is in the world (copies into their own component keep its coordinates), and in its original's component each changes the bodies its original does (a body copied with it: the copy); body transfers are left out; from_design?: true to paste sketch features from the host's cross-design clipboard snapshot
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "paste",
  "id": "timeline.paste",
  "label": "Paste Features",
  "panel": "",
  "params": "translate?: [x,y,z] (moves the copies' geometry); component?: where the copies go (default: the active one), component_path?: its placement (default: the active one, else its only one); the copies go at the marker, each where its original is in the world (copies into their own component keep its coordinates), and in its original's component each changes the bodies its original does (a body copied with it: the copy); body transfers are left out; from_design?: true to paste sketch features from the host's cross-design clipboard snapshot",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
