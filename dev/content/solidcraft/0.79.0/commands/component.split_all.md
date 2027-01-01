{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.split_all",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.split_all.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.split_all.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.split_all.json)

## Input JSON Schema

Every component at the top of the design that isn't linked yet to a part file of its own.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | ` string \| null ` | No | Where the part files go (default: the design's folder). | default: ` null ` |
| ` overwrite ` | ` boolean \| null ` | No | Replace part files that are already there (default false: refused, nothing written). | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Every component at the top of the design that isn't linked yet to a part file of its own.",
  "properties": {
    "folder": {
      "default": null,
      "description": "Where the part files go (default: the design's folder).",
      "type": [
        "string",
        "null"
      ]
    },
    "overwrite": {
      "default": null,
      "description": "Replace part files that are already there (default false: refused, nothing written).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "SplitAllParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.split\_all\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assembly ` | ` string ` | Yes | The \`.scasm\` file to save this design as (\`file.save\_as\`). |  |
| ` kept ` | ` array ` of ([` KeptComponent `](#output-json-schema-type-keptcomponent)) | Yes |  |  |
| ` parts ` | ` array ` of ([` SplitPart `](#output-json-schema-type-splitpart)) | Yes |  |  |
| ` warnings ` | ` array ` of (` string `) | Yes | Joints to check, each after its component's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` kept `

- ` Array item ` — [` KeptComponent `](#output-json-schema-type-keptcomponent)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` parts `

- ` Array item ` — [` SplitPart `](#output-json-schema-type-splitpart)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type KeptComponent

` object `

A component that stays in the design, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` why ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SplitPart

` object `

A component saved as a part file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id: linked to its part file now. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes | The part file written. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "KeptComponent": {
      "description": "A component that stays in the design, and why.",
      "properties": {
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "name",
        "why"
      ],
      "type": "object"
    },
    "SplitPart": {
      "description": "A component saved as a part file.",
      "properties": {
        "component": {
          "description": "The component, by id: linked to its part file now.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "path": {
          "description": "The part file written.",
          "type": "string"
        }
      },
      "required": [
        "component",
        "name",
        "path"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.split_all` returns.",
  "properties": {
    "assembly": {
      "description": "The `.scasm` file to save this design as (`file.save_as`).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kept": {
      "items": {
        "$ref": "#/$defs/KeptComponent"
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
    "parts": {
      "items": {
        "$ref": "#/$defs/SplitPart"
      },
      "type": "array"
    },
    "warnings": {
      "description": "Joints to check, each after its component's name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "parts",
    "kept",
    "assembly",
    "warnings"
  ],
  "title": "SplitAllResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
folder?: where the part files go (default: the design's folder); overwrite?: bool (default false: refused, with nothing written, when a part file is already there; the design's own file and a file it links are never written over, that part gets a ` (2)` name) → every component at the top of the design that is not linked becomes a part file named after it (.scprt) and a link to it, as component.save_part makes each, as one undo step; parts: [{component, name, path}], kept: [{component, name, why}] (the components that can't go, with the reason), assembly: the .scasm file to save this design as with file.save_as, so the split design is a Linked design, warnings
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "component.split_all",
  "label": "Split into Part Files",
  "panel": "",
  "params": "folder?: where the part files go (default: the design's folder); overwrite?: bool (default false: refused, with nothing written, when a part file is already there; the design's own file and a file it links are never written over, that part gets a ` (2)` name) → every component at the top of the design that is not linked becomes a part file named after it (.scprt) and a link to it, as component.save_part makes each, as one undo step; parts: [{component, name, path}], kept: [{component, name, why}] (the components that can't go, with the reason), assembly: the .scasm file to save this design as with file.save_as, so the split design is a Linked design, warnings",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
