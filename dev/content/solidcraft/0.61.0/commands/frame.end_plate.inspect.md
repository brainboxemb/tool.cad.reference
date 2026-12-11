{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "frame.end_plate.inspect",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/frame.end_plate.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/frame.end_plate.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/frame.end_plate.inspect.json)

Inspect Endplate Connector

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes |  |  |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef"
    }
  },
  "required": [
    "feature"
  ],
  "title": "InspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.end\_plate.inspect\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checks ` | ` array ` of ([` InspectCheck `](#output-json-schema-type-inspectcheck)) | Yes |  |  |
| ` ends ` | ` array ` of ([` InspectEnd `](#output-json-schema-type-inspectend)) | Yes |  |  |
| ` fitting ` | ` array ` of ([` InspectFit `](#output-json-schema-type-inspectfit)) | Yes | The member ends that would fit and are free (at most 256): the editor lights them. |  |
| ` mark ` | ` string ` | Yes |  |  |
| ` section ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | The section on the end face in plate mm: the outline first, then its holes. |  |
| ` variant ` | ` string ` | Yes | The profile and the cut the type fits: \`Rect Tube 40x40x3, square cut\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` checks `

- ` Array item ` — [` InspectCheck `](#output-json-schema-type-inspectcheck)

### Structure: ` ends `

- ` Array item ` — [` InspectEnd `](#output-json-schema-type-inspectend)

### Structure: ` fitting `

- ` Array item ` — [` InspectFit `](#output-json-schema-type-inspectfit)

### Structure: ` section `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type InspectCheck

` object `

One line of the type's checks; \`level\`: ok, info, warn or err.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` level ` | ` string ` | Yes |  |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectEnd

` object `

One end of the type: its number, the end plate's body (none while the end is skipped) and the face plate's (none without one).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | Yes |  |  |
| ` face_body ` | ` string \| null ` | Yes |  |  |
| ` number ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectFit

` object `

A member end face that would fit the type and no Endplate Connector has yet: its body, face index and a point on it, as a pick in the view gives them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "InspectCheck": {
      "description": "One line of the type's checks; `level`: ok, info, warn or err.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "level": {
          "type": "string"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "level",
        "text"
      ],
      "type": "object"
    },
    "InspectEnd": {
      "description": "One end of the type: its number, the end plate's body (none while the end is skipped) and\nthe face plate's (none without one).",
      "properties": {
        "body": {
          "type": [
            "string",
            "null"
          ]
        },
        "face_body": {
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "number": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "number",
        "body",
        "face_body"
      ],
      "type": "object"
    },
    "InspectFit": {
      "description": "A member end face that would fit the type and no Endplate Connector has yet: its body, face\nindex and a point on it, as a pick in the view gives them.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "point": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "body",
        "index",
        "point"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.end_plate.inspect` returns.",
  "properties": {
    "checks": {
      "items": {
        "$ref": "#/$defs/InspectCheck"
      },
      "type": "array"
    },
    "ends": {
      "items": {
        "$ref": "#/$defs/InspectEnd"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fitting": {
      "description": "The member ends that would fit and are free (at most 256): the editor lights them.",
      "items": {
        "$ref": "#/$defs/InspectFit"
      },
      "type": "array"
    },
    "mark": {
      "type": "string"
    },
    "section": {
      "description": "The section on the end face in plate mm: the outline first, then its holes.",
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "type": "array"
    },
    "variant": {
      "description": "The profile and the cut the type fits: `Rect Tube 40x40x3, square cut`.",
      "type": "string"
    }
  },
  "required": [
    "mark",
    "variant",
    "section",
    "ends",
    "checks",
    "fitting"
  ],
  "title": "InspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name of an Endplate Connector → mark, variant (the profile and cut it fits), section: the profile's section on the end face in plate mm (outline first, then holes; from the first end that resolves), ends: [{number, body}] (body: the end plate's, null while the end is skipped), checks: [{level: ok|info|warn|err, text}], fitting: [{body, index, point}] (member end faces, as the design is now, that would fit and no Endplate Connector has yet; at most 256)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "frame.end_plate.inspect",
  "label": "Inspect Endplate Connector",
  "panel": "",
  "params": "feature: id|name of an Endplate Connector → mark, variant (the profile and cut it fits), section: the profile's section on the end face in plate mm (outline first, then holes; from the first end that resolves), ends: [{number, body}] (body: the end plate's, null while the end is skipped), checks: [{level: ok|info|warn|err, text}], fitting: [{body, index, point}] (member end faces, as the design is now, that would fit and no Endplate Connector has yet; at most 256)",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/frame.end_plate.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/frame.end_plate.inspect.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
