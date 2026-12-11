{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.edit_in_place",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.edit_in_place.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.edit_in_place.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.edit_in_place.json)

## Input JSON Schema

Edit a linked component's design in place. In the app window: open the design it links in a tab of its own, with the rest of the assembly drawn faded around it as the placement \`path\` puts it; \`component.finish\_edit\` goes back. It fails when the component is not linked, the assembly has no file yet, something is open or running in it, or the linked file is missing, on a network location not allowed yet or open in another SolidCraft. Asked while the assembly's agent is in its turn, the part opens once the turn ends (\`queued\`). Outside the window it only checks the component and the placement.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The linked component, by id or name. |  |
| ` path ` | ` array \| null ` | No | The placement to edit it at, as occurrence ids from the top of the assembly down (\`component.list\`). Default: the component's first placement. | default: ` null ` |


### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit a linked component's design in place. In the app window: open the design it links in a\ntab of its own, with the rest of the assembly drawn faded around it as the placement `path`\nputs it; `component.finish_edit` goes back. It fails when the component is not linked, the\nassembly has no file yet, something is open or running in it, or the linked file is missing,\non a network location not allowed yet or open in another SolidCraft. Asked while the\nassembly's agent is in its turn, the part opens once the turn ends (`queued`). Outside the\nwindow it only checks the component and the placement.",
  "properties": {
    "component": {
      "$ref": "#/$defs/IdOrName",
      "description": "The linked component, by id or name."
    },
    "path": {
      "default": null,
      "description": "The placement to edit it at, as occurrence ids from the top of the assembly down\n(`component.list`). Default: the component's first placement.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "component"
  ],
  "title": "EditInPlaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.edit\_in\_place\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` array ` of (` integer `) | Yes | The placement it is edited at. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` queued ` | ` boolean ` | No | In the app window, asked while the design's agent is in its turn: the part opens once the turn ends (Stop cancels it). |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.edit_in_place` returns.",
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The placement it is edited at.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "queued": {
      "description": "In the app window, asked while the design's agent is in its turn: the part opens once the\nturn ends (Stop cancels it).",
      "type": "boolean"
    }
  },
  "required": [
    "component",
    "path"
  ],
  "title": "EditInPlaceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a linked component; path?: its placement (occurrence ids, default its first) → in the app window: open the design it links in a tab of its own with the assembly drawn around it (component.finish_edit goes back); fails when it is not linked, the assembly has no file yet, something is open or running in it, or the file is missing, on a network location not allowed yet or open in another SolidCraft; asked during the agent's turn it opens once the turn ends (queued: true); elsewhere it only checks
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "component.edit_in_place",
  "label": "Edit in Place",
  "panel": "",
  "params": "component: id or name of a linked component; path?: its placement (occurrence ids, default its first) → in the app window: open the design it links in a tab of its own with the assembly drawn around it (component.finish_edit goes back); fails when it is not linked, the assembly has no file yet, something is open or running in it, or the file is missing, on a network location not allowed yet or open in another SolidCraft; asked during the agent's turn it opens once the turn ends (queued: true); elsewhere it only checks",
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
| [0.61.0](../../0.61.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.edit_in_place.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.edit_in_place.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.edit_in_place.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
