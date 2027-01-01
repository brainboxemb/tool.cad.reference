{
  "referenceBackend": "solidcraft",
  "referenceCategory": "markup",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "markup.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/markup.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/markup.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/markup.edit.json)

## Input JSON Schema

Change a markup's note (its maker only), pin it again, or change its view. The thread, pictures and status stay as they are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` markup ` | [` MarkupRef `](#input-json-schema-type-markupref) | Yes | The markup. |  |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) | No | Pin it again at this point, as in \`markup.add\`. |  |
| ` body ` | ` string \| null ` | No | Pin it again on this body, as in \`markup.add\`. | default: ` null ` |
| ` by ` | ` string \| null ` | No | Who changes it. Default: \`agent\`. | default: ` null ` |
| ` edge ` | ` string \| null ` | No | Pin it again on this edge, as in \`markup.add\`. | default: ` null ` |
| ` face ` | ` string \| null ` | No | Pin it again on this face, as in \`markup.add\`. | default: ` null ` |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) \| ` null ` | No | Pin it again on this feature. |  |
| ` occurrence ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | Pin it again on this placed component. |  |
| ` set ` | ` string \| null ` | No | The set's file. Default: the one beside the design's file. | default: ` null ` |
| ` text ` | ` string \| null ` | No | The note's new text (1 to 4,000 characters). Only the markup's maker (\`by\`) changes it. | default: ` null ` |
| ` view ` | [` MarkupView `](#input-json-schema-type-markupview) \| ` null ` | No | The new camera. | default: ` null ` |


### Structure: ` feature `

- ` anyOf 1 ` — [` FeatureRef `](#input-json-schema-type-featureref)
- ` anyOf 2 ` — ` null `

### Structure: ` occurrence `

- ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
- ` anyOf 2 ` — ` null `

### Structure: ` view `

- ` anyOf 1 ` — [` MarkupView `](#input-json-schema-type-markupview)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureRef

` integer ` \| ` string `

A feature of the timeline: its id, or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type MarkupRef

` integer ` \| ` string `

A markup: its number in the set, or its guid (32 hexadecimal digits).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type MarkupView

` object `

The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees), distance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` pitch ` | ` number ` | Yes |  | format: ` "double" ` |
| ` target ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes |  | format: ` "double" ` |
| ` fov ` | ` number ` | No | Default: 0 (orthographic). | default: ` 0.0 `; format: ` "double" ` |


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

A component path: occurrence ids from the top of the assembly down, 1 to 64 of them.

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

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
    "FeatureRef": {
      "anyOf": [
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A feature of the timeline: its id, or its name."
    },
    "MarkupRef": {
      "anyOf": [
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A markup: its number in the set, or its guid (32 hexadecimal digits)."
    },
    "MarkupView": {
      "additionalProperties": false,
      "description": "The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees),\ndistance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).",
      "properties": {
        "distance": {
          "format": "double",
          "type": "number"
        },
        "fov": {
          "default": 0.0,
          "description": "Default: 0 (orthographic).",
          "format": "double",
          "type": "number"
        },
        "pitch": {
          "format": "double",
          "type": "number"
        },
        "target": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "yaw": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance"
      ],
      "type": "object"
    },
    "OccurrencePath": {
      "description": "A component path: occurrence ids from the top of the assembly down, 1 to 64 of them.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "Point3": {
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
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a markup's note (its maker only), pin it again, or change its view. The thread,\npictures and status stay as they are.",
  "properties": {
    "at": {
      "$ref": "#/$defs/Point3",
      "description": "Pin it again at this point, as in `markup.add`."
    },
    "body": {
      "default": null,
      "description": "Pin it again on this body, as in `markup.add`.",
      "type": [
        "string",
        "null"
      ]
    },
    "by": {
      "default": null,
      "description": "Who changes it. Default: `agent`.",
      "type": [
        "string",
        "null"
      ]
    },
    "edge": {
      "default": null,
      "description": "Pin it again on this edge, as in `markup.add`.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "default": null,
      "description": "Pin it again on this face, as in `markup.add`.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Pin it again on this feature."
    },
    "markup": {
      "$ref": "#/$defs/MarkupRef",
      "description": "The markup."
    },
    "occurrence": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePath"
        },
        {
          "type": "null"
        }
      ],
      "description": "Pin it again on this placed component."
    },
    "set": {
      "default": null,
      "description": "The set's file. Default: the one beside the design's file.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "default": null,
      "description": "The note's new text (1 to 4,000 characters). Only the markup's maker (`by`) changes it.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "anyOf": [
        {
          "$ref": "#/$defs/MarkupView"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The new camera."
    }
  },
  "required": [
    "markup"
  ],
  "title": "MarkupEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of a change to a markup.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` markup ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` status ` | ` string ` | Yes | Its status after the change. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` image ` | ` string \| null ` | No | \`markup.image\`: the picture attached. |  |
| ` removed ` | ` string \| null ` | No | \`markup.image\`: the picture taken off. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of a change to a markup.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "image": {
      "description": "`markup.image`: the picture attached.",
      "type": [
        "string",
        "null"
      ]
    },
    "markup": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "removed": {
      "description": "`markup.image`: the picture taken off.",
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "description": "Its status after the change.",
      "type": "string"
    }
  },
  "required": [
    "markup",
    "status"
  ],
  "title": "MarkupChanged",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
markup: id or guid; text? (the note, its maker only); face?/edge?/body?/at?/feature?/occurrence? (pin it again); view?; by?; set? → markup, status
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "markup.edit",
  "label": "Edit Markup",
  "panel": "",
  "params": "markup: id or guid; text? (the note, its maker only); face?/edge?/body?/at?/feature?/occurrence? (pin it again); view?; by?; set? → markup, status",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
