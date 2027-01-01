{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.sequence",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.sequence.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.sequence.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.sequence.json)

## Input JSON Schema

Set, clear or read the design's weld sequence (#24180 W55).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean \| null ` | No | True: remove the sequence. Without order or clear it is only read. | default: ` null ` |
| ` order ` | ` array \| null ` | No | Weld identities (from weld.create), each once, first made first. Welds left out have no place in the sequence; an empty list removes it. | default: ` null `; maxItems: ` 1000 ` |


### Structure: ` order `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set, clear or read the design's weld sequence (#24180 W55).",
  "properties": {
    "clear": {
      "default": null,
      "description": "True: remove the sequence. Without order or clear it is only read.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "order": {
      "default": null,
      "description": "Weld identities (from weld.create), each once, first made first. Welds left out have no\nplace in the sequence; an empty list removes it.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 1000,
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "WeldSequenceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The design's weld sequence after the command, in order.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sequence ` | ` array ` of ([` WeldSequenceStep `](#output-json-schema-type-weldsequencestep)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sequence `

- ` Array item ` — [` WeldSequenceStep `](#output-json-schema-type-weldsequencestep)

### Referenced types

#### Output JSON Schema type WeldSequenceStep

` object `

One weld's place in the sequence.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Weld identity. | minimum: ` 0 `; format: ` "uint64" ` |
| ` step ` | ` integer ` | Yes | 1 for the weld made first. | minimum: ` 0 `; format: ` "uint32" ` |
| ` weld ` | ` string ` | Yes | What the weld is shown as: its label, else W\<number\>. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "WeldSequenceStep": {
      "description": "One weld's place in the sequence.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Weld identity.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "step": {
          "description": "1 for the weld made first.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "weld": {
          "description": "What the weld is shown as: its label, else W<number>.",
          "type": "string"
        }
      },
      "required": [
        "step",
        "id",
        "weld"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The design's weld sequence after the command, in order.",
  "properties": {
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
    "sequence": {
      "items": {
        "$ref": "#/$defs/WeldSequenceStep"
      },
      "type": "array"
    }
  },
  "required": [
    "sequence"
  ],
  "title": "WeldSequence",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
order?: weld identities, each once, first made first: the design's weld sequence (welds left out have no place in it; [] or clear: true removes it); neither: reads it → sequence: [{step, id, weld}] in order
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.sequence",
  "label": "Weld Sequence",
  "panel": "",
  "params": "order?: weld identities, each once, first made first: the design's weld sequence (welds left out have no place in it; [] or clear: true removes it); neither: reads it → sequence: [{step, id, weld}] in order",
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
