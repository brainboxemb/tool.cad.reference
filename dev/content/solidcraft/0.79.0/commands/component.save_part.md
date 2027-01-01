{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.save_part",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.save_part.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.save_part.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.save_part.json)

## Input JSON Schema

Move a component's history to a part file (\`.scprt\`) and link the component to it, as \`component.extract\` does. One undo step; the file written stays.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component, by id or name. |  |
| ` path ` | ` string \| null ` | No | The part file to write (default: the component's name with \`.scprt\`, in the design's folder). | default: ` null ` |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a component's history to a part file (`.scprt`) and link the component to it, as\n`component.extract` does. One undo step; the file written stays.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    },
    "path": {
      "default": null,
      "description": "The part file to write (default: the component's name with `.scprt`, in the design's folder).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "component"
  ],
  "title": "SavePartParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.extract\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The component's bodies, by name. |  |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` copies ` | ` array ` of ([` CopyInfo `](#output-json-schema-type-copyinfo)) | Yes | Components that build the same bodies (see \`component.replace\_with\_link\`). |  |
| ` feature ` | ` integer ` | Yes | The Import feature that now holds its bodies, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` file ` | ` string ` | Yes | The file written. |  |
| ` notices ` | ` array ` of (` string `) | Yes | What stays behind in this design. |  |
| ` path ` | ` string ` | Yes | The file as the link stores it. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | Joints to check. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` copies `

- ` Array item ` — [` CopyInfo `](#output-json-schema-type-copyinfo)

### Structure: ` notices `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CopyInfo

` object `

A component, by id and name.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CopyInfo": {
      "description": "A component, by id and name.",
      "properties": {
        "component": {
          "description": "The component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "component",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.extract` returns.",
  "properties": {
    "bodies": {
      "description": "The component's bodies, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "copies": {
      "description": "Components that build the same bodies (see `component.replace_with_link`).",
      "items": {
        "$ref": "#/$defs/CopyInfo"
      },
      "type": "array"
    },
    "feature": {
      "description": "The Import feature that now holds its bodies, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "file": {
      "description": "The file written.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "notices": {
      "description": "What stays behind in this design.",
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
    "path": {
      "description": "The file as the link stores it.",
      "type": "string"
    },
    "warnings": {
      "description": "Joints to check.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "component",
    "feature",
    "path",
    "file",
    "bodies",
    "notices",
    "warnings",
    "copies"
  ],
  "title": "ExtractResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a component that is not linked; path?: the part file to write (default: the component's name with .scprt, in the design's folder, refused when that file is already there; any design file name, .scprt as a rule) → its history, sketches, the parameters it uses, its materials and looks, its subcomponents and their joints move to that file, and the component links it at the same placement, so joints and references to its faces and edges keep working (a Linked design). One undo step; the file written stays. Returns as component.extract
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "component.save_part",
  "label": "Save as Part File",
  "panel": "",
  "params": "component: id or name of a component that is not linked; path?: the part file to write (default: the component's name with .scprt, in the design's folder, refused when that file is already there; any design file name, .scprt as a rule) → its history, sketches, the parameters it uses, its materials and looks, its subcomponents and their joints move to that file, and the component links it at the same placement, so joints and references to its faces and edges keep working (a Linked design). One undo step; the file written stays. Returns as component.extract",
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
