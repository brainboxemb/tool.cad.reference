{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "component.cycle_color",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/component.cycle_color.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/component.cycle_color.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/component.cycle_color.json)

## Input JSON Schema

Give a component the next colour of the Component Colors palette (\`component.cycle\_color\`). The colour is shared by every instance of the component and is separate from its appearances.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component, by id or name. |  |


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
  "description": "Give a component the next colour of the Component Colors palette (`component.cycle_color`). The\ncolour is shared by every instance of the component and is separate from its appearances.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "CycleColorParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.cycle\_color\` returns: the component it changed and the colour it has now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` array ` of (` integer `) | Yes | Its identification colour now, as red, green and blue. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` color `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.cycle_color` returns: the component it changed and the colour it has now.",
  "properties": {
    "color": {
      "description": "Its identification colour now, as red, green and blue.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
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
    }
  },
  "required": [
    "component",
    "color"
  ],
  "title": "CycleColorResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name; saves the next identification colour and turns Component Colors on; shared by every instance, separate from appearances
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "colored_components",
  "id": "component.cycle_color",
  "label": "Cycle Component Color",
  "panel": "",
  "params": "component: id or name; saves the next identification colour and turns Component Colors on; shared by every instance, separate from appearances",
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
| [0.57.0](../../0.57.0/commands/component.cycle_color.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.cycle_color.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.cycle_color.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.cycle_color.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.cycle_color.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.cycle_color.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.cycle_color.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.cycle_color.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.cycle_color.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.cycle_color.md) | unchanged | input: introduced, output: introduced |
| [0.42.0](../../0.42.0/commands/component.cycle_color.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
