{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.copy",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.copy.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.copy.json)

## Input JSON Schema

Copy a weld moved by an offset or mirrored about a plane, onto the same or other parts (#24180 W59): each of its picks found again where its point lands.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The weld to copy. | minimum: ` 0 `; format: ` "uint64" ` |
| ` mirror ` | [` WeldMirrorPlane `](#input-json-schema-type-weldmirrorplane) \| ` null ` | No | The copy mirrored about this plane. |  |
| ` offset ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | \[x, y, z\] mm: the copy moved by this. |  |
| ` parts ` | ` object ` | No | Part names to put in place of the weld's own, \`\{"Web": "Web 2"\}\`; a part not named stays. | default: ` {} ` |


### Structure: ` mirror `

- ` anyOf 1 ` — [` WeldMirrorPlane `](#input-json-schema-type-weldmirrorplane)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type WeldMirrorPlane

` object `

A plane to mirror a weld about: through \`point\`, square to \`normal\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` normal ` | [` Direction3 `](#input-json-schema-type-direction3) | Yes |  |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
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
    },
    "WeldMirrorPlane": {
      "additionalProperties": false,
      "description": "A plane to mirror a weld about: through `point`, square to `normal`.",
      "properties": {
        "normal": {
          "$ref": "#/$defs/Direction3"
        },
        "point": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "point",
        "normal"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy a weld moved by an offset or mirrored about a plane, onto the same or other parts\n(#24180 W59): each of its picks found again where its point lands.",
  "properties": {
    "id": {
      "description": "The weld to copy.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "mirror": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldMirrorPlane"
        },
        {
          "type": "null"
        }
      ],
      "description": "The copy mirrored about this plane."
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "[x, y, z] mm: the copy moved by this."
    },
    "parts": {
      "additionalProperties": {
        "type": "string"
      },
      "default": {},
      "description": "Part names to put in place of the weld's own, `{\"Web\": \"Web 2\"}`; a part not named stays.",
      "type": "object"
    }
  },
  "required": [
    "id"
  ],
  "title": "WeldCopyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The copy made.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` number ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` notes ` | ` array ` of (` string `) | No | What the builder tells of the copy's bead, as weld.create's \`notes\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` notes `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The copy made.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "notes": {
      "description": "What the builder tells of the copy's bead, as weld.create's `notes`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "number": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "number"
  ],
  "title": "WeldCopied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: the weld to copy; parts?: {old part name: new part name}, a part not named stays; offset?: [x,y,z] mm, the copy moved; mirror?: {point: [x,y,z], normal: [x,y,z]}, the copy mirrored about that plane (offset or mirror, or neither with parts: in place on other parts) → id, number. Each pick is found again where its point lands on its part; one undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.copy",
  "label": "Copy Weld",
  "panel": "",
  "params": "id: the weld to copy; parts?: {old part name: new part name}, a part not named stays; offset?: [x,y,z] mm, the copy moved; mirror?: {point: [x,y,z], normal: [x,y,z]}, the copy mirrored about that plane (offset or mirror, or neither with parts: in place on other parts) → id, number. Each pick is found again where its point lands on its part; one undo step",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
