{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.render_stage",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.render_stage.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.render_stage.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.render_stage.json)

## Input JSON Schema

\`view.render\_stage\`: show one of the four Render stages. Per-document UI state: the design is not changed or evaluated, nothing is added to undo, and no dialog opens.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` stage ` | [` RenderStage `](#input-json-schema-type-renderstage) | Yes | \`look\`, \`light\`, \`frame\` or \`output\`. |  |


### Referenced types

#### Input JSON Schema type RenderStage

` string `

Which stage of the Render workspace's stage list the window shows. The names are the keys the window's own stages are kept under. enum: ` ["look", "light", "frame", "output"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RenderStage": {
      "description": "Which stage of the Render workspace's stage list the window shows. The names are the keys the\nwindow's own stages are kept under.",
      "enum": [
        "look",
        "light",
        "frame",
        "output"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.render_stage`: show one of the four Render stages. Per-document UI state: the design is\nnot changed or evaluated, nothing is added to undo, and no dialog opens.",
  "properties": {
    "stage": {
      "$ref": "#/$defs/RenderStage",
      "description": "`look`, `light`, `frame` or `output`."
    }
  },
  "required": [
    "stage"
  ],
  "title": "RenderStageParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.render\_stage\` returns: the stage the window shows. The command reads its one key itself and refuses anything else, so no reply carries \`param\_warnings\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` stage ` | [` RenderStage `](#output-json-schema-type-renderstage) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type RenderStage

` string `

Which stage of the Render workspace's stage list the window shows. The names are the keys the window's own stages are kept under. enum: ` ["look", "light", "frame", "output"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RenderStage": {
      "description": "Which stage of the Render workspace's stage list the window shows. The names are the keys the\nwindow's own stages are kept under.",
      "enum": [
        "look",
        "light",
        "frame",
        "output"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.render_stage` returns: the stage the window shows. The command reads its one key\nitself and refuses anything else, so no reply carries `param_warnings`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "stage": {
      "$ref": "#/$defs/RenderStage"
    }
  },
  "required": [
    "stage"
  ],
  "title": "RenderStageResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
stage: look|light|frame|output → {stage}; per-document UI state, never edits or evaluates the design; headless validation only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "view.render_stage",
  "label": "Render Stage",
  "panel": "",
  "params": "stage: look|light|frame|output → {stage}; per-document UI state, never edits or evaluates the design; headless validation only",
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
| [0.57.0](../../0.57.0/commands/view.render_stage.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.render_stage.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.render_stage.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.render_stage.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
