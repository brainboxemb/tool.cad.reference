{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.replace_with_link",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.replace_with_link.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.replace_with_link.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.replace_with_link.json)

## Input JSON Schema

Make components that are not linked, and build the same bodies as a linked component, more placements of it: each one's history goes and its placements become placements of the linked component. One is refused when its bodies are not the same as the link's. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | One component to replace, by id or name. |  |
| ` components ` | [` ReplaceTargets `](#input-json-schema-type-replacetargets) | No | Components to replace, by id or name; used with \`component\`. |  |
| ` path ` | ` string ` | No | Without \`with\`: a design file (\`.sc\`). The component linked to it here, or else a new linked component. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` with ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The linked component to place instead, by id or name. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type ReplaceTargets

` array ` of ([` ComponentRef `](#input-json-schema-type-componentref))

Components, each by id or name; only the first 1000 are used.

- ` Array item ` — [` ComponentRef `](#input-json-schema-type-componentref)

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
    "ReplaceTargets": {
      "description": "Components, each by id or name; only the first 1000 are used.",
      "items": {
        "$ref": "#/$defs/ComponentRef"
      },
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "required": [
            "component"
          ]
        },
        {
          "required": [
            "components"
          ]
        }
      ]
    },
    {
      "anyOf": [
        {
          "required": [
            "with"
          ]
        },
        {
          "required": [
            "path"
          ]
        }
      ]
    }
  ],
  "description": "Make components that are not linked, and build the same bodies as a linked component, more\nplacements of it: each one's history goes and its placements become placements of the linked\ncomponent. One is refused when its bodies are not the same as the link's. One undo step.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "One component to replace, by id or name."
    },
    "components": {
      "$ref": "#/$defs/ReplaceTargets",
      "description": "Components to replace, by id or name; used with `component`."
    },
    "path": {
      "description": "Without `with`: a design file (`.sc`). The component linked to it here, or else a new\nlinked component.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "with": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The linked component to place instead, by id or name."
    }
  },
  "title": "ReplaceWithLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.replace\_with\_link\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The linked component that now has the placements, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` replaced ` | ` array ` of (` string `) | Yes | The components that went, by name. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | Joints to check. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` replaced `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.replace_with_link` returns.",
  "properties": {
    "component": {
      "description": "The linked component that now has the placements, by id.",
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "replaced": {
      "description": "The components that went, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "name",
    "replaced",
    "warnings"
  ],
  "title": "ReplaceWithLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component or components: [ids or names] of components that are not linked; with: a linked component, or path: a .sc design (its link here, one that holds the design in one component first, else a new linked component) → each component's history goes and its placements become placements of the linked component; refused when its bodies are not the same as the link's; returns component, name, replaced and warnings
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chain",
  "id": "component.replace_with_link",
  "label": "Replace with Link",
  "panel": "",
  "params": "component or components: [ids or names] of components that are not linked; with: a linked component, or path: a .sc design (its link here, one that holds the design in one component first, else a new linked component) → each component's history goes and its placements become placements of the linked component; refused when its bodies are not the same as the link's; returns component, name, replaced and warnings",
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
| [0.61.0](../../0.61.0/commands/component.replace_with_link.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.replace_with_link.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.replace_with_link.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.replace_with_link.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/component.replace_with_link.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.replace_with_link.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.replace_with_link.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.replace_with_link.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.replace_with_link.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.replace_with_link.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.replace_with_link.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
