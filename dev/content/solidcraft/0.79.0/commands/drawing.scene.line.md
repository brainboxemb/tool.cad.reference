{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.scene.line",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.scene.line.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.scene.line.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.scene.line.json)

## Input JSON Schema

The line under a point of one sheet of the open drawing. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` point_mm ` | [` Point2 `](#input-json-schema-type-point2) | Yes | The point, in paper millimetres from the sheet's lower-left corner. |  |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` band_mm ` | ` number ` | No | How far from a line the point may be and still name it, in paper millimetres: 0 or more (1 when not given). | default: ` 1.0 `; format: ` "double" ` |
| ` prefer_hidden ` | ` boolean ` | No | Prefer a hidden model edge in the band. The ordinary nearest line wins by default. | default: ` false ` |


### Referenced types

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The line under a point of one sheet of the open drawing. Read-only.",
  "properties": {
    "band_mm": {
      "default": 1.0,
      "description": "How far from a line the point may be and still name it, in paper millimetres: 0 or more (1\nwhen not given).",
      "format": "double",
      "type": "number"
    },
    "point_mm": {
      "$ref": "#/$defs/Point2",
      "description": "The point, in paper millimetres from the sheet's lower-left corner."
    },
    "prefer_hidden": {
      "default": false,
      "description": "Prefer a hidden model edge in the band. The ordinary nearest line wins by default.",
      "type": "boolean"
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    }
  },
  "required": [
    "sheet",
    "point_mm"
  ],
  "title": "SheetLineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.scene.line\` returns: the line, or null when the point names none.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` line ` | [` LineHitResult `](#output-json-schema-type-linehitresult) \| ` null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` flat ` | [` FlatHitResult `](#output-json-schema-type-flathitresult) \| ` null ` | No | On a flat pattern view, which draws no model lines: the place of its flat the point names. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` flat `

- ` anyOf 1 ` — [` FlatHitResult `](#output-json-schema-type-flathitresult)
- ` anyOf 2 ` — ` null `

### Structure: ` line `

- ` anyOf 1 ` — [` LineHitResult `](#output-json-schema-type-linehitresult)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FlatHitResult

` object `

A place of a flat pattern view's flat a point names (#19754): a straight edge, a bend line or a round cut-out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The sheet metal body whose flat the view draws. |  |
| ` distance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` place ` | ` not specified ` | Yes | \`\{edge: \[x, y\]\}\`, \`\{bend: \[x, y\]\}\` or \`\{hole: \[x, y\]\}\`: a point on it (a hole's centre) in the flat's own millimetres, as \`drawing.dimension.add\`'s flat kinds take a place. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LineHitResult

` object `

The line a point names: its view, what drew it in \`drawing.view.snapshot\`'s words, and how far the point is from it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | Its body's name in its definition. |  |
| ` distance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` occurrence ` | ` array ` of (` integer `) | Yes | The occurrences that place its body, from the design's root. |  |
| ` reference ` | ` boolean ` | Yes | Whether the body is a reference part. |  |
| ` source ` | [` LineSourceResult `](#output-json-schema-type-linesourceresult) | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LineSourceResult

` object ` \| ` object `

What drew a line: an edge of the body (as \`model.edges\` numbers them), or a silhouette across one of its faces.

- ` oneOf 1 ` — ` object `
    - ` edge ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "edge" ` (required in this object)
    - ` tangent ` — ` boolean ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` face ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "silhouette" ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "FlatHitResult": {
      "description": "A place of a flat pattern view's flat a point names (#19754): a straight edge, a bend line or a\nround cut-out.",
      "properties": {
        "body": {
          "description": "The sheet metal body whose flat the view draws.",
          "type": "string"
        },
        "distance_mm": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "place": {
          "description": "`{edge: [x, y]}`, `{bend: [x, y]}` or `{hole: [x, y]}`: a point on it (a hole's centre) in the\nflat's own millimetres, as `drawing.dimension.add`'s flat kinds take a place."
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "body",
        "place",
        "distance_mm"
      ],
      "type": "object"
    },
    "LineHitResult": {
      "description": "The line a point names: its view, what drew it in `drawing.view.snapshot`'s words, and how far\nthe point is from it.",
      "properties": {
        "body": {
          "description": "Its body's name in its definition.",
          "type": "string"
        },
        "distance_mm": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrences that place its body, from the design's root.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "reference": {
          "description": "Whether the body is a reference part.",
          "type": "boolean"
        },
        "source": {
          "$ref": "#/$defs/LineSourceResult"
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "occurrence",
        "body",
        "reference",
        "source",
        "distance_mm"
      ],
      "type": "object"
    },
    "LineSourceResult": {
      "description": "What drew a line: an edge of the body (as `model.edges` numbers them), or a silhouette across\none of its faces.",
      "oneOf": [
        {
          "properties": {
            "edge": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "edge",
              "type": "string"
            },
            "tangent": {
              "type": "boolean"
            }
          },
          "required": [
            "kind",
            "edge",
            "tangent"
          ],
          "type": "object"
        },
        {
          "properties": {
            "face": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "silhouette",
              "type": "string"
            }
          },
          "required": [
            "kind",
            "face"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.scene.line` returns: the line, or null when the point names none.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flat": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlatHitResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "On a flat pattern view, which draws no model lines: the place of its flat the point names."
    },
    "line": {
      "anyOf": [
        {
          "$ref": "#/$defs/LineHitResult"
        },
        {
          "type": "null"
        }
      ]
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "line"
  ],
  "title": "SheetLineResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name; point_mm: [x, y] on paper; band_mm?: how far from a line the point may be (default 1); prefer_hidden?: on non-section views, prefer a hidden line in the band, including an exact edge covered by another body on an unbroken, non-detail view (default false) → {line: {view, occurrence, body, reference, source: {kind: edge, edge, tangent} or {kind: silhouette, face}, distance_mm} or null}: in the view drawing.scene.hit finds there (over the views alone), the nearest line within the band, of two as near the one drawn on top, named as drawing.view.snapshot names its lines; flat?: on a flat pattern view, which draws no model lines, {view, body, place: {edge: [x, y]}, {bend: [x, y]} or {hole: [x, y]} in the flat's own mm, as drawing.dimension.add's flat kinds take it, distance_mm}: its nearest straight edge, bend line or round cut-out within the band. The sheet's views out of date are drawn first, as the page draws them; a view that can't be drawn has no lines. Read-only; a view of another configuration evaluates a copy of the design; the design is unchanged.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.scene.line",
  "label": "Line Under a Point",
  "panel": "",
  "params": "sheet: id or name; point_mm: [x, y] on paper; band_mm?: how far from a line the point may be (default 1); prefer_hidden?: on non-section views, prefer a hidden line in the band, including an exact edge covered by another body on an unbroken, non-detail view (default false) → {line: {view, occurrence, body, reference, source: {kind: edge, edge, tangent} or {kind: silhouette, face}, distance_mm} or null}: in the view drawing.scene.hit finds there (over the views alone), the nearest line within the band, of two as near the one drawn on top, named as drawing.view.snapshot names its lines; flat?: on a flat pattern view, which draws no model lines, {view, body, place: {edge: [x, y]}, {bend: [x, y]} or {hole: [x, y]} in the flat's own mm, as drawing.dimension.add's flat kinds take it, distance_mm}: its nearest straight edge, bend line or round cut-out within the band. The sheet's views out of date are drawn first, as the page draws them; a view that can't be drawn has no lines. Read-only; a view of another configuration evaluates a copy of the design; the design is unchanged.",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
