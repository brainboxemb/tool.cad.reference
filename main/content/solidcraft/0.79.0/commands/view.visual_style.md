{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.visual_style",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.visual_style.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.visual_style.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.visual_style.json)

## Input JSON Schema

\`view.visual\_style\`: how the model is drawn in the viewport. A display setting the window applies; the design and the camera are not changed, and it never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` style ` | [` VisualStyle `](#input-json-schema-type-visualstyle) | Yes | \`shaded\_with\_edges\`, \`shaded\`, \`wireframe\`, \`shaded\_with\_hidden\_edges\`, \`shaded\_with\_sharp\_edges\` or \`shaded\_with\_faint\_tangents\`. The last two styles hide or lighten tangent joins while keeping sharp edges and outlines. |  |


### Referenced types

#### Input JSON Schema type VisualStyle

` string `

How the model is drawn in the viewport: \`view.visual\_style\`'s \`style\`. The order of the variants is the index the window uses for the style. enum: ` ["shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges", "shaded_with_sharp_edges", "shaded_with_faint_tangents"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "VisualStyle": {
      "description": "How the model is drawn in the viewport: `view.visual_style`'s `style`. The order of the\nvariants is the index the window uses for the style.",
      "enum": [
        "shaded_with_edges",
        "shaded",
        "wireframe",
        "shaded_with_hidden_edges",
        "shaded_with_sharp_edges",
        "shaded_with_faint_tangents"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.visual_style`: how the model is drawn in the viewport. A display setting the window\napplies; the design and the camera are not changed, and it never opens a dialog.",
  "properties": {
    "style": {
      "$ref": "#/$defs/VisualStyle",
      "description": "`shaded_with_edges`, `shaded`, `wireframe`, `shaded_with_hidden_edges`, `shaded_with_sharp_edges` or\n`shaded_with_faint_tangents`. The last two styles hide or lighten tangent joins while keeping sharp edges and outlines."
    }
  },
  "required": [
    "style"
  ],
  "title": "VisualStyleParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.visual\_style\` returns: the style asked for and the index the window uses for it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes | 0 for \`shaded\_with\_edges\`, 1 for \`shaded\`, 2 for \`wireframe\`, 3 for \`shaded\_with\_hidden\_edges\`, 4 for \`shaded\_with\_sharp\_edges\`, 5 for \`shaded\_with\_faint\_tangents\`. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` style ` | [` VisualStyle `](#output-json-schema-type-visualstyle) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type VisualStyle

` string `

How the model is drawn in the viewport: \`view.visual\_style\`'s \`style\`. The order of the variants is the index the window uses for the style. enum: ` ["shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges", "shaded_with_sharp_edges", "shaded_with_faint_tangents"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "VisualStyle": {
      "description": "How the model is drawn in the viewport: `view.visual_style`'s `style`. The order of the\nvariants is the index the window uses for the style.",
      "enum": [
        "shaded_with_edges",
        "shaded",
        "wireframe",
        "shaded_with_hidden_edges",
        "shaded_with_sharp_edges",
        "shaded_with_faint_tangents"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.visual_style` returns: the style asked for and the index the window uses for it.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "0 for `shaded_with_edges`, 1 for `shaded`, 2 for `wireframe`, 3 for `shaded_with_hidden_edges`,\n4 for `shaded_with_sharp_edges`, 5 for `shaded_with_faint_tangents`.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "style": {
      "$ref": "#/$defs/VisualStyle"
    }
  },
  "required": [
    "style",
    "index"
  ],
  "title": "VisualStyleResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
style: shaded_with_edges|shaded|wireframe|shaded_with_hidden_edges|shaded_with_sharp_edges|shaded_with_faint_tangents → style, index (0..5 in that order)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style",
  "id": "view.visual_style",
  "label": "Visual Style",
  "panel": "",
  "params": "style: shaded_with_edges|shaded|wireframe|shaded_with_hidden_edges|shaded_with_sharp_edges|shaded_with_faint_tangents → style, index (0..5 in that order)",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": true,
      "label": "Visual Style",
      "tab": "View"
    }
  ],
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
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
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
