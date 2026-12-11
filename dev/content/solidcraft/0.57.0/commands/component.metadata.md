{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.metadata",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.metadata.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.metadata.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.metadata.json)

## Input JSON Schema

Read the part properties of a component, or of the design itself (\`0\` or \`root\`): part number, description, revision, bill of materials type, the \`metadata\` object as saved and the free properties.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` number \| string ` | Yes | The component, by id or name (0 or "root": the design itself). |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read the part properties of a component, or of the design itself (`0` or `root`): part\nnumber, description, revision, bill of materials type, the `metadata` object as saved and the\nfree properties.",
  "properties": {
    "component": {
      "description": "The component, by id or name (0 or \"root\": the design itself).",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "component"
  ],
  "title": "ComponentMetadataParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.metadata\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id (0: the design). | minimum: ` 0 `; format: ` "uint64" ` |
| ` description ` | ` string \| null ` | Yes | The description, or null when it has none. |  |
| ` metadata ` | ` object ` | Yes | The metadata object as saved, other tools' keys included. |  |
| ` name ` | ` string ` | Yes | Its name (the design's name for 0). |  |
| ` part_number ` | ` string \| null ` | Yes | The part number, or null when it has none. |  |
| ` properties ` | ` object ` | Yes | The authored free properties, \`\{name: text\}\`. Empty for the design. |  |
| ` revision ` | ` string \| null ` | Yes | The revision, or null when it has none. |  |
| ` bom_quantity ` | ` string \| null ` | No | What one placement means in a bill of materials, as an expression, or null when it has none (one piece). Not given for the design. |  |
| ` bom_type ` | ` string \| null ` | No | \`normal\`, \`phantom\`, \`reference\`, \`purchased\` or \`inseparable\`. Not given for the design. |  |
| ` finish ` | ` string \| null ` | No | Its finish, free text ("powder coat, RAL 9005, matt"), or null when it has none. The design's own too. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` material ` | ` string \| null ` | No | Its static material (what its bill of materials rows say it is made of), or null when it has none. The design's own too: a single part holds its material itself. |  |
| ` name_split ` | ` object \| null ` | No | The optional component name split used by drawing fields. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` virtual ` | ` boolean \| null ` | No | Whether it is virtual: no geometry, listed in bills of materials. Not given for the design. |  |


### Structure: ` name_split `

- ` left_property ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
- ` right_property ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
- ` separator ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.metadata` returns.",
  "properties": {
    "bom_quantity": {
      "description": "What one placement means in a bill of materials, as an expression, or null when it has\nnone (one piece). Not given for the design.",
      "type": [
        "string",
        "null"
      ]
    },
    "bom_type": {
      "description": "`normal`, `phantom`, `reference`, `purchased` or `inseparable`. Not given for the design.",
      "type": [
        "string",
        "null"
      ]
    },
    "component": {
      "description": "The component, by id (0: the design).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "description": {
      "description": "The description, or null when it has none.",
      "type": [
        "string",
        "null"
      ]
    },
    "finish": {
      "description": "Its finish, free text (\"powder coat, RAL 9005, matt\"), or null when it has none. The\ndesign's own too.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "material": {
      "description": "Its static material (what its bill of materials rows say it is made of), or null when it\nhas none. The design's own too: a single part holds its material itself.",
      "type": [
        "string",
        "null"
      ]
    },
    "metadata": {
      "additionalProperties": true,
      "description": "The metadata object as saved, other tools' keys included.",
      "type": "object"
    },
    "name": {
      "description": "Its name (the design's name for 0).",
      "type": "string"
    },
    "name_split": {
      "additionalProperties": false,
      "description": "The optional component name split used by drawing fields.",
      "properties": {
        "left_property": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "right_property": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "separator": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "separator",
        "left_property",
        "right_property"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "part_number": {
      "description": "The part number, or null when it has none.",
      "type": [
        "string",
        "null"
      ]
    },
    "properties": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "The authored free properties, `{name: text}`. Empty for the design.",
      "type": "object"
    },
    "revision": {
      "description": "The revision, or null when it has none.",
      "type": [
        "string",
        "null"
      ]
    },
    "virtual": {
      "description": "Whether it is virtual: no geometry, listed in bills of materials. Not given for the design.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "component",
    "name",
    "part_number",
    "description",
    "revision",
    "metadata",
    "properties"
  ],
  "title": "ComponentMetadataResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name (0 or "root": the design's own properties) → component, name, part_number, description, revision, material (its static material or null), finish (or null), bom_type, bom_quantity (or null) and virtual (components only), metadata (as saved, other tools' keys too), properties: {name: text} (authored values), name_split?: the component's rule for drawing properties
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "component.metadata",
  "label": "Part Properties",
  "panel": "",
  "params": "component: id or name (0 or \"root\": the design's own properties) → component, name, part_number, description, revision, material (its static material or null), finish (or null), bom_type, bom_quantity (or null) and virtual (components only), metadata (as saved, other tools' keys too), properties: {name: text} (authored values), name_split?: the component's rule for drawing properties",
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
| [0.61.0](../../0.61.0/commands/component.metadata.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.metadata.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.metadata.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.metadata.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.metadata.md) | metadata changed | output: modified |
| [0.50.0](../../0.50.0/commands/component.metadata.md) | metadata changed | output: modified |
| [0.49.0](../../0.49.0/commands/component.metadata.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.metadata.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.metadata.md) | metadata changed | output: modified |
| [0.43.0](../../0.43.0/commands/component.metadata.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.metadata.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
