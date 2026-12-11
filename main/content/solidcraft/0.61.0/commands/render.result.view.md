{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.result.view",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.result.view.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.result.view.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.result.view.json)

## Input JSON Schema

\`render.result.view\`: which view of the render result to show. The name is read as text and looked up by \[\`ResultViewName::parse\`\] in the handler, so a name that is not one of the five is refused the same way with the parameter check off and in strict. A value that is not text is serde's to refuse: the handler gives its message, the check its own (\`view\` must be text).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | [` ResultViewName `](#input-json-schema-type-resultviewname) | Yes | One of \`model\`, \`image\`, \`fit\`, \`actual\`, \`denoise\_mask\`. \`denoise\_mask\` needs a selected completed result that was captured with denoising diagnostics. |  |


### Referenced types

#### Input JSON Schema type ResultViewName

` "model" ` \| ` "image" ` \| ` "fit" ` \| ` "actual" ` \| ` "denoise_mask" `

Which view of a retained render result the Render workspace shows. \`render.result.view\` names one; \`render.result.close\` is the Escape key's way back to \[\`ResultViewName::Model\`\].

- ` oneOf 1 ` — ` "model" `: The model preview: no render result is shown, and any comparison is left.
- ` oneOf 2 ` — ` "image" `: The selected result's image, as the canvas already shows it.
- ` oneOf 3 ` — ` "fit" `: The selected result's image, scaled to fit the canvas.
- ` oneOf 4 ` — ` "actual" `: The selected result's image, one image pixel to one screen pixel.
- ` oneOf 5 ` — ` "denoise_mask" `: The denoising guide mask of the selected result, which only a result captured with denoising diagnostics has.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ResultViewName": {
      "description": "Which view of a retained render result the Render workspace shows. `render.result.view` names\none; `render.result.close` is the Escape key's way back to [`ResultViewName::Model`].",
      "oneOf": [
        {
          "const": "model",
          "description": "The model preview: no render result is shown, and any comparison is left.",
          "type": "string"
        },
        {
          "const": "image",
          "description": "The selected result's image, as the canvas already shows it.",
          "type": "string"
        },
        {
          "const": "fit",
          "description": "The selected result's image, scaled to fit the canvas.",
          "type": "string"
        },
        {
          "const": "actual",
          "description": "The selected result's image, one image pixel to one screen pixel.",
          "type": "string"
        },
        {
          "const": "denoise_mask",
          "description": "The denoising guide mask of the selected result, which only a result captured with\ndenoising diagnostics has.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`render.result.view`: which view of the render result to show. The name is read as text and\nlooked up by [`ResultViewName::parse`] in the handler, so a name that is not one of the five is\nrefused the same way with the parameter check off and in strict. A value that is not text is\nserde's to refuse: the handler gives its message, the check its own (`view` must be text).",
  "properties": {
    "view": {
      "$ref": "#/$defs/ResultViewName",
      "description": "One of `model`, `image`, `fit`, `actual`, `denoise_mask`. `denoise_mask` needs a selected\ncompleted result that was captured with denoising diagnostics."
    }
  },
  "required": [
    "view"
  ],
  "title": "ResultViewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.result.view\` and \`render.result.close\` answer with: the view the workspace shows now. The same JSON the handlers built by hand before they built their reply from this type.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | [` ResultViewName `](#output-json-schema-type-resultviewname) | Yes | The view the workspace shows now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) | No | The retained result whose guide mask is shown. Only with \`view: denoise\_mask\`, which is refused when the selected result has no guide mask. The key is absent, never null, without it. |  |


### Referenced types

#### Output JSON Schema type RenderJob

` object `

A render job, exactly as \`render.start\` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generation ` | ` integer ` | Yes | The job's render generation. | minimum: ` 0 ` |
| ` serial ` | ` integer ` | Yes | The job's number among that design's jobs. | minimum: ` 0 ` |
| ` session ` | ` integer ` | Yes | The open design's render identity. | minimum: ` 0 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ResultViewName

` "model" ` \| ` "image" ` \| ` "fit" ` \| ` "actual" ` \| ` "denoise_mask" `

Which view of a retained render result the Render workspace shows. \`render.result.view\` names one; \`render.result.close\` is the Escape key's way back to \[\`ResultViewName::Model\`\].

- ` oneOf 1 ` — ` "model" `: The model preview: no render result is shown, and any comparison is left.
- ` oneOf 2 ` — ` "image" `: The selected result's image, as the canvas already shows it.
- ` oneOf 3 ` — ` "fit" `: The selected result's image, scaled to fit the canvas.
- ` oneOf 4 ` — ` "actual" `: The selected result's image, one image pixel to one screen pixel.
- ` oneOf 5 ` — ` "denoise_mask" `: The denoising guide mask of the selected result, which only a result captured with denoising diagnostics has.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "RenderJob": {
      "additionalProperties": false,
      "description": "A render job, exactly as `render.start` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "generation": {
          "description": "The job's render generation.",
          "minimum": 0,
          "type": "integer"
        },
        "serial": {
          "description": "The job's number among that design's jobs.",
          "minimum": 0,
          "type": "integer"
        },
        "session": {
          "description": "The open design's render identity.",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "session",
        "serial",
        "generation"
      ],
      "type": "object"
    },
    "ResultViewName": {
      "description": "Which view of a retained render result the Render workspace shows. `render.result.view` names\none; `render.result.close` is the Escape key's way back to [`ResultViewName::Model`].",
      "oneOf": [
        {
          "const": "model",
          "description": "The model preview: no render result is shown, and any comparison is left.",
          "type": "string"
        },
        {
          "const": "image",
          "description": "The selected result's image, as the canvas already shows it.",
          "type": "string"
        },
        {
          "const": "fit",
          "description": "The selected result's image, scaled to fit the canvas.",
          "type": "string"
        },
        {
          "const": "actual",
          "description": "The selected result's image, one image pixel to one screen pixel.",
          "type": "string"
        },
        {
          "const": "denoise_mask",
          "description": "The denoising guide mask of the selected result, which only a result captured with\ndenoising diagnostics has.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.result.view` and `render.result.close` answer with: the view the workspace shows\nnow. The same JSON the handlers built by hand before they built their reply from this type.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "job": {
      "$ref": "#/$defs/RenderJob",
      "description": "The retained result whose guide mask is shown. Only with `view: denoise_mask`, which is\nrefused when the selected result has no guide mask. The key is absent, never null, without it."
    },
    "view": {
      "$ref": "#/$defs/ResultViewName",
      "description": "The view the workspace shows now."
    }
  },
  "required": [
    "view"
  ],
  "title": "ResultViewResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: model|image|fit|actual|denoise_mask. Guide-mask view requires a selected completed result captured with denoising diagnostics. Validated result canvas request; headless echo only, never starts a job.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_image",
  "id": "render.result.view",
  "label": "View Render Image",
  "panel": "",
  "params": "view: model|image|fit|actual|denoise_mask. Guide-mask view requires a selected completed result captured with denoising diagnostics. Validated result canvas request; headless echo only, never starts a job.",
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
| [0.57.0](../../0.57.0/commands/render.result.view.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.result.view.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.result.view.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.result.view.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.result.view.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.result.view.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.result.view.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.result.view.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.result.view.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.result.view.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.result.view.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
