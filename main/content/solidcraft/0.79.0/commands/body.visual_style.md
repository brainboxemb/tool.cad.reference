{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "body.visual_style",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/body.visual_style.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/body.visual_style.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/body.visual_style.json)

## Input JSON Schema

Save a visual style for one or more bodies, or clear their saved style.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` style ` | ` string ` | Yes | The style to save, or \`inherit\` to follow the view. | enum: ` ["inherit", "shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges"] ` |
| ` bodies ` | ` array ` of (` string `) | No | Several bodies, by name. Give this or \`body\`. | minItems: ` 1 ` |
| ` body ` | ` string ` | No | One body, by name. Give this or \`bodies\`. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save a visual style for one or more bodies, or clear their saved style.",
  "oneOf": [
    {
      "required": [
        "body"
      ]
    },
    {
      "required": [
        "bodies"
      ]
    }
  ],
  "properties": {
    "bodies": {
      "description": "Several bodies, by name. Give this or `body`.",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "body": {
      "description": "One body, by name. Give this or `bodies`.",
      "type": "string"
    },
    "style": {
      "description": "The style to save, or `inherit` to follow the view.",
      "enum": [
        "inherit",
        "shaded_with_edges",
        "shaded",
        "wireframe",
        "shaded_with_hidden_edges"
      ],
      "type": "string"
    }
  },
  "required": [
    "style"
  ],
  "title": "BodyVisualStyleParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.visual\_style\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes |  |  |
| ` style ` | ` string ` | Yes |  | enum: ` ["inherit", "shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.visual_style` returns.",
  "properties": {
    "bodies": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "style": {
      "enum": [
        "inherit",
        "shaded_with_edges",
        "shaded",
        "wireframe",
        "shaded_with_hidden_edges"
      ],
      "type": "string"
    }
  },
  "required": [
    "bodies",
    "style"
  ],
  "title": "BodyVisualStyleResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name, or bodies: [names], style: inherit|shaded_with_edges|shaded|wireframe|shaded_with_hidden_edges → bodies, style. Saves the style on each body. Use inherit to follow the view again
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style",
  "id": "body.visual_style",
  "label": "Body Visual Style",
  "panel": "",
  "params": "body: name, or bodies: [names], style: inherit|shaded_with_edges|shaded|wireframe|shaded_with_hidden_edges → bodies, style. Saves the style on each body. Use inherit to follow the view again",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
