{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.set_color",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.set_color.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.set_color.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.set_color.json)

## Input JSON Schema

Give a component a colour of its own, or put it back to the automatic one (\`component.set\_color\`). The colour is shared by every instance of the component and is separate from its appearances. Unlike \`component.cycle\_color\` this leaves the Component Colors switch as the user set it: the Browser marks a component that has a colour of its own whether or not the 3D view tints its bodies (#16677).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component, by id or name. |  |
| ` color ` | [` Color `](#input-json-schema-type-color) \| ` null ` | No | The colour of its own, \`"#rrggbb"\` or \`\[r, g, b\]\` (0–255). \`null\`, or left out, puts the component back to the automatic colour of its place in the palette. |  |


### Structure: ` color `

- ` anyOf 1 ` — [` Color `](#input-json-schema-type-color)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Color

` string ` \| ` array ` of (` number `)

A colour: "#rrggbb" or \[r, g, b\] with values 0–255.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}\|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 255 `

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Color": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ],
      "description": "A colour: \"#rrggbb\" or [r, g, b] with values 0–255."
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
  "description": "Give a component a colour of its own, or put it back to the automatic one\n(`component.set_color`). The colour is shared by every instance of the component and is\nseparate from its appearances. Unlike `component.cycle_color` this leaves the Component Colors\nswitch as the user set it: the Browser marks a component that has a colour of its own whether\nor not the 3D view tints its bodies (#16677).",
  "properties": {
    "color": {
      "anyOf": [
        {
          "$ref": "#/$defs/Color"
        },
        {
          "type": "null"
        }
      ],
      "description": "The colour of its own, `\"#rrggbb\"` or `[r, g, b]` (0–255). `null`, or left out, puts the\ncomponent back to the automatic colour of its place in the palette."
    },
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "SetColorParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.set\_color\` returns: the component it changed, the identification colour it shows now, and whether that colour is its own.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` array ` of (` integer `) | Yes | Its identification colour now, as red, green and blue. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` own ` | ` boolean ` | Yes | Whether the colour is the component's own. False: the automatic colour of its place in the palette. |  |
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
  "description": "What `component.set_color` returns: the component it changed, the identification colour it\nshows now, and whether that colour is its own.",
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
    "own": {
      "description": "Whether the colour is the component's own. False: the automatic colour of its place in\nthe palette.",
      "type": "boolean"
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
    "color",
    "own"
  ],
  "title": "SetColorResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name; color: "#rrggbb" or [r, g, b] for a colour of its own, left out for the automatic one; marks the component in the Browser and leaves the Component Colors switch alone
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "colored_components",
  "id": "component.set_color",
  "label": "Component Color",
  "panel": "",
  "params": "component: id or name; color: \"#rrggbb\" or [r, g, b] for a colour of its own, left out for the automatic one; marks the component in the Browser and leaves the Component Colors switch alone",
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
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
