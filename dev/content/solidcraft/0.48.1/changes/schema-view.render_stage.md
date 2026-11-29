{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.render_stage — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.render_stage.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/view.render_stage.md)

[Current command](../commands/view.render_stage.md)

## Input: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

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

## Output: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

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

Native metadata comparison only; runtime compatibility is not verified.
