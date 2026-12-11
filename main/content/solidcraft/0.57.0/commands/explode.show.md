{
  "referenceBackend": "solidcraft",
  "referenceCategory": "explode",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "explode.show",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/explode.show.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/explode.show.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/explode.show.json)

## Input JSON Schema

Show an exploded view in the model: the occurrences are drawn moved apart, and the design keeps its placements. Without a view (or \`none\`), show the assembled placement again.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | [` ViewRef `](#input-json-schema-type-viewref) \| ` null ` | No | The view to show, by id (a number) or name. Default: none, which shows the assembled placement; \`null\` and the text \`none\` (in any case) mean the same. |  |


### Structure: ` view `

- ` anyOf 1 ` — [` ViewRef `](#input-json-schema-type-viewref)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ViewRef

` number \| string `

An exploded view's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ViewRef": {
      "description": "An exploded view's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show an exploded view in the model: the occurrences are drawn moved apart, and the design\nkeeps its placements. Without a view (or `none`), show the assembled placement again.",
  "properties": {
    "view": {
      "anyOf": [
        {
          "$ref": "#/$defs/ViewRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "The view to show, by id (a number) or name. Default: none, which shows the assembled\nplacement; `null` and the text `none` (in any case) mean the same."
    }
  },
  "title": "ExplodeShowParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`explode.show\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | ` integer \| null ` | Yes | The view shown, by id; \`null\` when the assembled placement is shown. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name ` | ` string \| null ` | No | The view's name; not there when the assembled placement is shown. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `explode.show` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The view's name; not there when the assembled placement is shown.",
      "type": [
        "string",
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
    "view": {
      "description": "The view shown, by id; `null` when the assembled placement is shown.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "view"
  ],
  "title": "ExplodeShown",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: id|name (or none: back to the assembled placement) — shown only; the design keeps its placements
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "explode",
  "id": "explode.show",
  "label": "Show Exploded View",
  "panel": "",
  "params": "view: id|name (or none: back to the assembled placement) — shown only; the design keeps its placements",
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
| [0.61.0](../../0.61.0/commands/explode.show.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/explode.show.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/explode.show.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/explode.show.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/explode.show.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/explode.show.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/explode.show.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/explode.show.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/explode.show.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/explode.show.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/explode.show.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
