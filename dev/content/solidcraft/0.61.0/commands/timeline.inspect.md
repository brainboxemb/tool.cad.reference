{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "timeline.inspect",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/timeline.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/timeline.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/timeline.inspect.json)

## Input JSON Schema

Describe a timeline folder (\`group\`), or a feature (\`feature\`): its definition, the fields \`timeline.edit\` changes with their values, and its named inputs. Nothing is changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | A feature, by id or name. Without \`group\`, needed; \`null\` is refused. |  |
| ` group ` | [` FolderId `](#input-json-schema-type-folderid) | No | A timeline folder, by id. When the key is given (\`null\` too, which is refused), \`feature\` is ignored. |  |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type FolderId

` integer `

A timeline folder, by id. minimum: ` 0 `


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
    },
    "FolderId": {
      "description": "A timeline folder, by id.",
      "minimum": 0,
      "type": "integer"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "group"
      ]
    },
    {
      "required": [
        "feature"
      ]
    }
  ],
  "description": "Describe a timeline folder (`group`), or a feature (`feature`): its definition, the fields\n`timeline.edit` changes with their values, and its named inputs. Nothing is changed.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "A feature, by id or name. Without `group`, needed; `null` is refused."
    },
    "group": {
      "$ref": "#/$defs/FolderId",
      "description": "A timeline folder, by id. When the key is given (`null` too, which is refused),\n`feature` is ignored."
    }
  },
  "title": "TimelineInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.inspect\` returns: a folder, or a feature.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ErrorCodeReply

` object `

A failed kernel call's stable code: equal for two failures of one kind at one place in the kernel, whatever the design, its numbers or its names, so failures are grouped by it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` call ` | ` string ` | Yes | The kernel call that failed, such as \`blend\`. |  |
| ` class ` | ` string ` | Yes | The kernel's class of the error: \`refusal\` (a fact of the geometry: change the input), \`defect\` (the kernel's fault), \`port\_failure\` (a part of the kernel not ported, or a preparation it needs), or \`unclassed\` (none of them, and every failure of kind 0). |  |
| ` kind ` | ` integer ` | Yes | The kernel's number for the kind of failure, never reused; 0 for one the kernel's operations library decided itself. | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |
| ` operation ` | ` string ` | Yes | The kernel routine that failed (a module path), or for kind 0 the library's name of the error. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureInfo

` object `

A feature as \`timeline.inspect\` describes it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` definition ` | ` object ` | Yes | The fields \`timeline.edit\`'s \`set\` changes, with their values now. |  |
| ` error ` | ` string \| null ` | Yes | Why the feature fails to build; null when it doesn't. |  |
| ` id ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` inputs ` | ` array ` of ([` FeatureInput `](#output-json-schema-type-featureinput)) | Yes | The named inputs \`parameters.change\` can also set. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` omitted ` | ` array ` of ([` OmittedField `](#output-json-schema-type-omittedfield)) | Yes | Fields left out of \`definition\` for their size, with what each holds. |  |
| ` rolled_back ` | ` boolean ` | Yes | Whether the feature is after the history marker, so it is not built. |  |
| ` suppressed ` | ` boolean ` | Yes |  |  |
| ` type ` | ` string ` | Yes | The feature's type key (as the command that made it names it). |  |
| ` type_name ` | ` string ` | Yes | The type, in words. |  |
| ` warning ` | ` string \| null ` | Yes | A warning the feature built with; null when there is none. |  |
| ` error_code ` | [` ErrorCodeReply `](#output-json-schema-type-errorcodereply) \| ` null ` | No | The stable code of the kernel call it fails with; present only when it fails with one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message when a hole's start moved to the first face. |  |


#### Output JSON Schema type FeatureInput

` object `

One input of a feature.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expression ` | ` string ` | Yes | Its expression. |  |
| ` label ` | ` string ` | Yes | What the input is, in words. |  |
| ` param ` | ` string \| null ` | Yes | The parameter it is bound to; null when none. |  |
| ` unit ` | ` string ` | Yes | The unit its number is read in. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OmittedField

` object `

A field \`timeline.inspect\` left out of a definition.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` field ` | ` string ` | Yes | The field's name. |  |
| ` what ` | ` string ` | Yes | What it holds. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ErrorCodeReply": {
      "description": "A failed kernel call's stable code: equal for two failures of one kind at one place in the\nkernel, whatever the design, its numbers or its names, so failures are grouped by it.",
      "properties": {
        "call": {
          "description": "The kernel call that failed, such as `blend`.",
          "type": "string"
        },
        "class": {
          "description": "The kernel's class of the error: `refusal` (a fact of the geometry: change the input),\n`defect` (the kernel's fault), `port_failure` (a part of the kernel not ported, or a\npreparation it needs), or `unclassed` (none of them, and every failure of kind 0).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "The kernel's number for the kind of failure, never reused; 0 for one the kernel's\noperations library decided itself.",
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": "integer"
        },
        "operation": {
          "description": "The kernel routine that failed (a module path), or for kind 0 the library's name of the\nerror.",
          "type": "string"
        }
      },
      "required": [
        "call",
        "kind",
        "operation",
        "class"
      ],
      "type": "object"
    },
    "FeatureInfo": {
      "description": "A feature as `timeline.inspect` describes it.",
      "properties": {
        "definition": {
          "description": "The fields `timeline.edit`'s `set` changes, with their values now.",
          "type": "object"
        },
        "error": {
          "description": "Why the feature fails to build; null when it doesn't.",
          "type": [
            "string",
            "null"
          ]
        },
        "error_code": {
          "anyOf": [
            {
              "$ref": "#/$defs/ErrorCodeReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "The stable code of the kernel call it fails with; present only when it fails with one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "inputs": {
          "description": "The named inputs `parameters.change` can also set.",
          "items": {
            "$ref": "#/$defs/FeatureInput"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "note": {
          "description": "An informational message when a hole's start moved to the first face.",
          "type": [
            "string",
            "null"
          ]
        },
        "omitted": {
          "description": "Fields left out of `definition` for their size, with what each holds.",
          "items": {
            "$ref": "#/$defs/OmittedField"
          },
          "type": "array"
        },
        "rolled_back": {
          "description": "Whether the feature is after the history marker, so it is not built.",
          "type": "boolean"
        },
        "suppressed": {
          "type": "boolean"
        },
        "type": {
          "description": "The feature's type key (as the command that made it names it).",
          "type": "string"
        },
        "type_name": {
          "description": "The type, in words.",
          "type": "string"
        },
        "warning": {
          "description": "A warning the feature built with; null when there is none.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "type",
        "type_name",
        "suppressed",
        "rolled_back",
        "definition",
        "omitted",
        "inputs",
        "error",
        "warning"
      ],
      "type": "object"
    },
    "FeatureInput": {
      "description": "One input of a feature.",
      "properties": {
        "expression": {
          "description": "Its expression.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "What the input is, in words.",
          "type": "string"
        },
        "param": {
          "description": "The parameter it is bound to; null when none.",
          "type": [
            "string",
            "null"
          ]
        },
        "unit": {
          "description": "The unit its number is read in.",
          "type": "string"
        }
      },
      "required": [
        "label",
        "param",
        "expression",
        "unit"
      ],
      "type": "object"
    },
    "OmittedField": {
      "description": "A field `timeline.inspect` left out of a definition.",
      "properties": {
        "field": {
          "description": "The field's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "what": {
          "description": "What it holds.",
          "type": "string"
        }
      },
      "required": [
        "field",
        "what"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "A timeline folder, for `group`.",
      "properties": {
        "features": {
          "description": "Its features, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "group": {
          "description": "The folder, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "Its joints, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        },
        "parent": {
          "description": "The folder that holds it; null at the timeline root.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "group",
        "name",
        "parent",
        "features",
        "joints"
      ],
      "type": "object"
    },
    {
      "$ref": "#/$defs/FeatureInfo",
      "description": "A feature, for `feature`."
    }
  ],
  "description": "What `timeline.inspect` returns: a folder, or a feature.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "TimelineInspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: folder id → group, name, parent, features, joints; or feature: id|name → type, definition (the fields timeline.edit's set changes, with their current values), inputs: [{label, param, expression, unit}] (named inputs parameters.change can also set), error, warning
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "timeline.inspect",
  "label": "Inspect Feature",
  "panel": "",
  "params": "group: folder id → group, name, parent, features, joints; or feature: id|name → type, definition (the fields timeline.edit's set changes, with their current values), inputs: [{label, param, expression, unit}] (named inputs parameters.change can also set), error, warning",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/timeline.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.inspect.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/timeline.inspect.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.inspect.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.inspect.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/timeline.inspect.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.inspect.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.inspect.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.inspect.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/timeline.inspect.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.inspect.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
