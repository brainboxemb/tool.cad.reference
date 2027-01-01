{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.rename",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.rename.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.rename.json)

## Input JSON Schema

Rename a component, or the design itself (id 0). Placements still named after it follow.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component, by id or name (0 or \`"root"\` for the design). |  |
| ` name ` | [` ComponentName `](#input-json-schema-type-componentname) | Yes | The new name. |  |


### Referenced types

#### Input JSON Schema type ComponentName

` string `

Text with something in it; once surrounding blanks are cut, at most 128 characters. pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentName": {
      "description": "Text with something in it; once surrounding blanks are cut, at most 128 characters.",
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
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
  "description": "Rename a component, or the design itself (id 0). Placements still named after it follow.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name (0 or `\"root\"` for the design)."
    },
    "name": {
      "$ref": "#/$defs/ComponentName",
      "description": "The new name."
    }
  },
  "required": [
    "component",
    "name"
  ],
  "title": "RenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.rename\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name now, trimmed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.rename` returns.",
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
      "description": "Its name now, trimmed.",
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
  "required": [
    "component",
    "name"
  ],
  "title": "RenameResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name (0 or "root" for the design); name: 1 to 128 characters, trimmed. Placements still named after it follow. Refused for a component a linked design keeps → component, name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "component.rename",
  "label": "Rename Component",
  "panel": "",
  "params": "component: id or name (0 or \"root\" for the design); name: 1 to 128 characters, trimmed. Placements still named after it follow. Refused for a component a linked design keeps → component, name",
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
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
