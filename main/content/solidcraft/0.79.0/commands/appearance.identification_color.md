{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.identification_color",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.identification_color.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.identification_color.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.identification_color.json)

## Input JSON Schema

Assign an identification colour to exactly one target in the modelling view.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | No | Body name. Placements share the definition's colour. |  |
| ` color ` | [` Color `](#input-json-schema-type-color) \| ` null ` | No | Omit or pass null to clear this assignment. |  |
| ` component ` | ` integer ` | No | Component id, or 0 for the design root. | minimum: ` 0 `; format: ` "uint64" ` |
| ` feature ` | ` integer ` | No | Feature whose surviving faces to mark, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` uniform ` | ` boolean ` | No | Cover local colours without removing them. Only for a body or component with a colour. | default: ` false ` |


### Structure: ` color `

- ` anyOf 1 ` — [` Color `](#input-json-schema-type-color)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Color

` string ` \| ` array ` of (` number `)

A colour: "#rrggbb" or \[r, g, b\] with values 0–255.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}\|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 255 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Color": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ],
      "description": "A colour: \"#rrggbb\" or [r, g, b] with values 0–255."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Assign an identification colour to exactly one target in the modelling view.",
  "oneOf": [
    {
      "required": [
        "body"
      ]
    },
    {
      "required": [
        "feature"
      ]
    },
    {
      "required": [
        "component"
      ]
    }
  ],
  "properties": {
    "body": {
      "description": "Body name. Placements share the definition's colour.",
      "type": "string"
    },
    "color": {
      "anyOf": [
        {
          "$ref": "#/$defs/Color"
        },
        {
          "type": "null"
        }
      ],
      "description": "Omit or pass null to clear this assignment."
    },
    "component": {
      "description": "Component id, or 0 for the design root.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "feature": {
      "description": "Feature whose surviving faces to mark, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "uniform": {
      "default": false,
      "description": "Cover local colours without removing them. Only for a body or component with a colour.",
      "type": "boolean"
    }
  },
  "title": "IdentificationColorParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` array \| null ` | Yes | The saved colour, or null when cleared. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` enabled ` | ` boolean ` | Yes | Whether Component Colors is now on. |  |
| ` uniform ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` color `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "color": {
      "description": "The saved colour, or null when cleared.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "enabled": {
      "description": "Whether Component Colors is now on.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "uniform": {
      "type": "boolean"
    }
  },
  "required": [
    "color",
    "uniform",
    "enabled"
  ],
  "title": "IdentificationColorResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
One of body: name, feature: id or component: id (0 for the design). color?: #rrggbb or [r,g,b], omitted to clear. Setting a colour turns Component Colors on. uniform?: true covers local colours on a body or component without removing them.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "colored_components",
  "id": "appearance.identification_color",
  "label": "Identification Color",
  "panel": "",
  "params": "One of body: name, feature: id or component: id (0 for the design). color?: #rrggbb or [r,g,b], omitted to clear. Setting a colour turns Component Colors on. uniform?: true covers local colours on a body or component without removing them.",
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
| 0.74.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
