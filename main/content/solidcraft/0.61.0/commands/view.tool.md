{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.tool",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.tool.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.tool.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.tool.json)

## Input JSON Schema

\`view.tool\`: latch one of the viewport's camera tools, or \`none\` to release the one that is latched. A display setting the window applies; the design and the camera are not changed, and it never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` tool ` | [` NavigationTool `](#input-json-schema-type-navigationtool) | Yes | \`orbit\`, \`pan\`, \`zoom\` or \`none\`. |  |


### Referenced types

#### Input JSON Schema type NavigationTool

` string ` \| ` "none" `

The camera tool the viewport latches: \`view.tool\`'s \`tool\`.

- ` oneOf 1 ` — ` string `: enum: ` ["orbit", "pan", "zoom"] `
- ` oneOf 2 ` — ` "none" `: No tool: releases the one that was latched.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "NavigationTool": {
      "description": "The camera tool the viewport latches: `view.tool`'s `tool`.",
      "oneOf": [
        {
          "enum": [
            "orbit",
            "pan",
            "zoom"
          ],
          "type": "string"
        },
        {
          "const": "none",
          "description": "No tool: releases the one that was latched.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.tool`: latch one of the viewport's camera tools, or `none` to release the one that is\nlatched. A display setting the window applies; the design and the camera are not changed, and\nit never opens a dialog.",
  "properties": {
    "tool": {
      "$ref": "#/$defs/NavigationTool",
      "description": "`orbit`, `pan`, `zoom` or `none`."
    }
  },
  "required": [
    "tool"
  ],
  "title": "ToolParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.tool\` returns: the tool the window latches.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` tool ` | [` NavigationTool `](#output-json-schema-type-navigationtool) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type NavigationTool

` string ` \| ` "none" `

The camera tool the viewport latches: \`view.tool\`'s \`tool\`.

- ` oneOf 1 ` — ` string `: enum: ` ["orbit", "pan", "zoom"] `
- ` oneOf 2 ` — ` "none" `: No tool: releases the one that was latched.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "NavigationTool": {
      "description": "The camera tool the viewport latches: `view.tool`'s `tool`.",
      "oneOf": [
        {
          "enum": [
            "orbit",
            "pan",
            "zoom"
          ],
          "type": "string"
        },
        {
          "const": "none",
          "description": "No tool: releases the one that was latched.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.tool` returns: the tool the window latches.",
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
    },
    "tool": {
      "$ref": "#/$defs/NavigationTool"
    }
  },
  "required": [
    "tool"
  ],
  "title": "ToolResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tool: orbit|pan|zoom|none → tool; latch a camera tool, none releases it (a drawing's sheet pans and zooms)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "orbit",
  "id": "view.tool",
  "label": "Navigation Tool",
  "panel": "",
  "params": "tool: orbit|pan|zoom|none → tool; latch a camera tool, none releases it (a drawing's sheet pans and zooms)",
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
| [0.57.0](../../0.57.0/commands/view.tool.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.tool.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.tool.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.tool.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.tool.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.tool.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.tool.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.tool.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.tool.md) | metadata changed | unchanged |
| [0.43.0](../../0.43.0/commands/view.tool.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.tool.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
