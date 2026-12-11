{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.create",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.create.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.create.json)

## Input JSON Schema

Make a new component, in the active component unless \`parent\` says another, and make it the active one unless \`activate\` is false. The design's first part is grounded; the others are not. Bodies are not moved here (\`component.move\_bodies\`, \`component.from\_bodies\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` activate ` | ` boolean \| null ` | No | Make it the active component. Default: \`true\`. | default: ` null ` |
| ` bom_quantity ` | ` string \| null ` | No | What one placement means in a bill of materials, as an expression (\`component.metadata.set\`'s \`bom\_quantity\`). Default: one. | default: ` null ` |
| ` grounded ` | ` boolean ` | No | Ground its placement. Default: \`true\` for the design's first part, \`false\` otherwise. |  |
| ` name ` | ` string \| null ` | No | The new component's name. Default: a name made from the design's naming. | default: ` null ` |
| ` parent ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component to put it in, by id or name. Default: the active one. |  |
| ` parent_path ` | [` ParentPath `](#input-json-schema-type-parentpath) | No | The exact placement of the parent to place it by, as occurrence ids from the top of the design (up to 63; none is the design itself). It must belong to the parent. Default: the active placement when the parent is the active component, else the parent's first. |  |
| ` virtual ` | ` boolean \| null ` | No | A component with no geometry (grease, paint, a label): listed in bills of materials with its quantity, never active, and nothing can be put in it. Only \`true\`. Default: not virtual. | default: ` null ` |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type ParentPath

` array ` of (` integer `)

An exact placement path: up to 63 occurrence ids from the root down; empty for the design itself. maxItems: ` 63 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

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
    },
    "ParentPath": {
      "description": "An exact placement path: up to 63 occurrence ids from the root down; empty for the design itself.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 63,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a new component, in the active component unless `parent` says another, and make it the\nactive one unless `activate` is false. The design's first part is grounded; the others are\nnot. Bodies are not moved here (`component.move_bodies`, `component.from_bodies`).",
  "properties": {
    "activate": {
      "default": null,
      "description": "Make it the active component. Default: `true`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "bom_quantity": {
      "default": null,
      "description": "What one placement means in a bill of materials, as an expression (`component.metadata.set`'s\n`bom_quantity`). Default: one.",
      "type": [
        "string",
        "null"
      ]
    },
    "grounded": {
      "description": "Ground its placement. Default: `true` for the design's first part, `false` otherwise.",
      "type": "boolean"
    },
    "name": {
      "default": null,
      "description": "The new component's name. Default: a name made from the design's naming.",
      "type": [
        "string",
        "null"
      ]
    },
    "parent": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component to put it in, by id or name. Default: the active one."
    },
    "parent_path": {
      "$ref": "#/$defs/ParentPath",
      "description": "The exact placement of the parent to place it by, as occurrence ids from the top of the\ndesign (up to 63; none is the design itself). It must belong to the parent. Default: the\nactive placement when the parent is the active component, else the parent's first."
    },
    "virtual": {
      "default": null,
      "description": "A component with no geometry (grease, paint, a label): listed in bills of materials with\nits quantity, never active, and nothing can be put in it. Only `true`. Default: not virtual.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "CreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.create\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The new component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` grounded ` | ` boolean ` | Yes | Whether its placement is grounded. |  |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` occurrence ` | ` integer \| null ` | Yes | Its placement, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` parent ` | ` integer ` | Yes | The component it is in, by id (0 is the design). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.create` returns.",
  "properties": {
    "component": {
      "description": "The new component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "grounded": {
      "description": "Whether its placement is grounded.",
      "type": "boolean"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "occurrence": {
      "description": "Its placement, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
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
    "parent": {
      "description": "The component it is in, by id (0 is the design).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "component",
    "name",
    "parent",
    "occurrence",
    "grounded"
  ],
  "title": "CreateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?, parent?: component id or name (default: the active one); parent_path?: exact parent placement; activate?: bool (default true); grounded?: bool (default: true for the design's first part, false otherwise); bom_quantity?: what one placement means in a bill of materials (component.metadata.set's); virtual?: true, a component with no geometry (grease, paint, a label): listed in bills of materials with its quantity, never active (default activate false; true is refused), and nothing can be put in it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "component",
  "id": "component.create",
  "label": "New Component",
  "panel": "ASSEMBLE",
  "params": "name?, parent?: component id or name (default: the active one); parent_path?: exact parent placement; activate?: bool (default true); grounded?: bool (default: true for the design's first part, false otherwise); bom_quantity?: what one placement means in a bill of materials (component.metadata.set's); virtual?: true, a component with no geometry (grease, paint, a label): listed in bills of materials with its quantity, never active (default activate false; true is refused), and nothing can be put in it",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/component.create.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.create.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.create.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.create.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.create.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.create.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.create.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.create.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.create.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/component.create.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.create.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
