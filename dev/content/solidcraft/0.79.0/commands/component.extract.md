{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.extract",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.extract.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.extract.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.extract.json)

## Input JSON Schema

Move a component's history, subcomponents and their joints into a design file of its own and link the component to that file, as \`component.insert\_design\` would have made it. The component must not be linked already. Anything that crosses the component's boundary is refused. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component to extract, by id or name. |  |
| ` path ` | ` string ` | Yes | The design file to write, a \`.sc\`. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` structure ` | ` boolean \| null ` | No | Keep the component's own subcomponents as components inside it (a linked subassembly). Default: false: every body goes into the one linked component. With true the reply names no \`copies\`, which \`component.replace\_with\_link\` can't link to such a link. | default: ` null ` |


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
  "description": "Move a component's history, subcomponents and their joints into a design file of its own and\nlink the component to that file, as `component.insert_design` would have made it. The\ncomponent must not be linked already. Anything that crosses the component's boundary is\nrefused. One undo step.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component to extract, by id or name."
    },
    "path": {
      "description": "The design file to write, a `.sc`.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "structure": {
      "default": null,
      "description": "Keep the component's own subcomponents as components inside it (a linked subassembly).\nDefault: false: every body goes into the one linked component. With true the reply names\nno `copies`, which `component.replace_with_link` can't link to such a link.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "component",
    "path"
  ],
  "title": "ExtractParams",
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
component: id or name of a component that is not linked; path: the .sc design to write → its history, subcomponents and their joints move to that design, and the component becomes linked to it. A shared part linked to a file keeps its other placements here and links to the same file in the new design. It must contain only the link's imported solids, with no local modeling history, mesh bodies or subcomponents. Returns path, file, feature, bodies, notices, warnings and copies (see component.replace_with_link)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "component.extract",
  "label": "Extract to File",
  "panel": "",
  "params": "component: id or name of a component that is not linked; path: the .sc design to write → its history, subcomponents and their joints move to that design, and the component becomes linked to it. A shared part linked to a file keeps its other placements here and links to the same file in the new design. It must contain only the link's imported solids, with no local modeling history, mesh bodies or subcomponents. Returns path, file, feature, bodies, notices, warnings and copies (see component.replace_with_link)",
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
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
