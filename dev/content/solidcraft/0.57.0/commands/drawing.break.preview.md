{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.break.preview",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.break.preview.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.break.preview.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.break.preview.json)

Preview View Breaks

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_rad ` | ` number ` | Yes | Angle of all break lines, anticlockwise in radians. | format: ` "double" ` |
| ` scale ` | ` string ` | Yes | Paper:model scale, such as 1:2. |  |
| ` breaks ` | ` array ` of ([` BreakBand `](#input-json-schema-type-breakband)) | No | At most 64 disjoint bands along the cut normal; gaps are paper mm along the shortening axis. | default: ` [] ` |
| ` lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | No | At most 2,000 original straight segments. Curves must not be silently approximated. | default: ` [] ` |
| ` paper_points ` | ` array ` of (` array ` of (` number `)) | No | At most 2,000 displayed points to map back for picking; gaps return null. | default: ` [] ` |
| ` shortening_axis ` | ` array ` of (` number `) | No | Alignment/shortening axis, normalized by the map. Defaults to horizontal. | default: ` [1.0, 0.0] `; minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` breaks `

- ` Array item ` — [` BreakBand `](#input-json-schema-type-breakband)

### Structure: ` lines `

- ` Array item ` — ` array ` of (` array ` of (` number `)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` paper_points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` shortening_axis `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type BreakBand

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` start ` | ` number ` | Yes |  | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BreakBand": {
      "additionalProperties": false,
      "properties": {
        "end": {
          "format": "double",
          "type": "number"
        },
        "gap_mm": {
          "format": "double",
          "type": "number"
        },
        "start": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "start",
        "end",
        "gap_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "angle_rad": {
      "description": "Angle of all break lines, anticlockwise in radians.",
      "format": "double",
      "type": "number"
    },
    "breaks": {
      "default": [],
      "description": "At most 64 disjoint bands along the cut normal; gaps are paper mm along the shortening axis.",
      "items": {
        "$ref": "#/$defs/BreakBand"
      },
      "type": "array"
    },
    "lines": {
      "default": [],
      "description": "At most 2,000 original straight segments. Curves must not be silently approximated.",
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "paper_points": {
      "default": [],
      "description": "At most 2,000 displayed points to map back for picking; gaps return null.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "scale": {
      "description": "Paper:model scale, such as 1:2.",
      "type": "string"
    },
    "shortening_axis": {
      "default": [
        1.0,
        0.0
      ],
      "description": "Alignment/shortening axis, normalized by the map. Defaults to horizontal.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "angle_rad",
    "scale"
  ],
  "title": "PreviewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` breaks ` | ` array ` of ([` BreakBand `](#output-json-schema-type-breakband)) | Yes |  |  |
| ` gaps ` | ` array ` of (` array ` of (` number `)) | Yes | Displayed intervals along \`normal\`, rather than distances along \`shortening\_axis\`. |  |
| ` lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes |  |  |
| ` model_points ` | ` array ` of (` array \| null `) | Yes |  |  |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` shortening_axis ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` shortening_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` breaks `

- ` Array item ` — [` BreakBand `](#output-json-schema-type-breakband)

### Structure: ` gaps `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` lines `

- ` Array item ` — ` array ` of (` array ` of (` number `)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` model_points `

- ` Array item ` — ` array \| null `: minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` normal `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` shortening_axis `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type BreakBand

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` start ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BreakBand": {
      "additionalProperties": false,
      "properties": {
        "end": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "format": "double",
          "type": "number"
        },
        "start": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "start",
        "end",
        "gap_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "breaks": {
      "items": {
        "$ref": "#/$defs/BreakBand"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gaps": {
      "description": "Displayed intervals along `normal`, rather than distances along `shortening_axis`.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "lines": {
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "model_points": {
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": [
          "array",
          "null"
        ]
      },
      "type": "array"
    },
    "normal": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "shortening_axis": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "shortening_mm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "normal",
    "shortening_axis",
    "shortening_mm",
    "breaks",
    "gaps",
    "lines",
    "model_points"
  ],
  "title": "PreviewResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
angle_rad: cut-line angle; shortening_axis?: [x,y] (default [1,0], normalized independently of the cut); scale: paper:model; breaks: [{start,end,gap_mm}] along the cut normal in original view-plane mm, gaps in paper mm along the shortening axis; lines?: [[[x,y],[x,y]]]; paper_points?: [[x,y]] → clipped straight lines, normal-coordinate paper gaps and inverse picks (null inside gaps); read-only preview, no drawing objects
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "drawing.break.preview",
  "label": "Preview View Breaks",
  "panel": "",
  "params": "angle_rad: cut-line angle; shortening_axis?: [x,y] (default [1,0], normalized independently of the cut); scale: paper:model; breaks: [{start,end,gap_mm}] along the cut normal in original view-plane mm, gaps in paper mm along the shortening axis; lines?: [[[x,y],[x,y]]]; paper_points?: [[x,y]] → clipped straight lines, normal-coordinate paper gaps and inverse picks (null inside gaps); read-only preview, no drawing objects",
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
| [0.61.0](../../0.61.0/commands/drawing.break.preview.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.break.preview.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.break.preview.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.break.preview.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.break.preview.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.break.preview.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.break.preview.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.break.preview.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.break.preview.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
