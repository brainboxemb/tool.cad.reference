{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.compare",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.dimension.compare.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.dimension.compare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.dimension.compare.json)

## Input JSON Schema

One reviewed pair. A match is never inferred from a number, a label or proximity.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes |  |  |
| ` dimension ` | [` DrawingDimensionId `](#input-json-schema-type-drawingdimensionid) | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | Yes | Reviewed occurrence path from the root, explicitly \[\] for the root itself. |  |
| ` plane ` | ` integer ` | Yes | Annotation plane and the dimension constraint on it (annotation.list). | minimum: ` 0 `; format: ` "uint64" ` |
| ` sheet ` | ` string ` | Yes | Sheet and view ids from drawing.inspect in the open drawing. |  |
| ` view ` | ` string ` | Yes |  |  |


### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Referenced types

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "One reviewed pair. A match is never inferred from a number, a label or proximity.",
  "properties": {
    "constraint": {
      "type": "string"
    },
    "dimension": {
      "$ref": "#/$defs/DrawingDimensionId"
    },
    "path": {
      "description": "Reviewed occurrence path from the root, explicitly [] for the root itself.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "plane": {
      "description": "Annotation plane and the dimension constraint on it (annotation.list).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "sheet": {
      "description": "Sheet and view ids from drawing.inspect in the open drawing.",
      "type": "string"
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "plane",
    "constraint",
    "sheet",
    "view",
    "dimension",
    "path"
  ],
  "title": "CompareParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

One comparison, scoped to the explicit match. No differences are claimed without both readings.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes |  |  |
| ` differences ` | ` array ` of (` string `) | Yes |  |  |
| ` dimension ` | ` string ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes |  |  |
| ` model ` | [` DimensionReading `](#output-json-schema-type-dimensionreading) \| ` null ` | Yes |  |  |
| ` model_unit ` | ` string ` | Yes |  |  |
| ` on_sheet ` | [` DimensionReading `](#output-json-schema-type-dimensionreading) \| ` null ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | Yes |  |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` scale ` | ` number \| null ` | Yes | Effective paper to model ratio. Never applied to a measured model length. | format: ` "double" ` |
| ` sheet ` | ` string ` | Yes |  |  |
| ` sheet_unit ` | ` string ` | Yes |  |  |
| ` status ` | [` ComparisonStatus `](#output-json-schema-type-comparisonstatus) | Yes |  |  |
| ` unit ` | ` string \| null ` | Yes | Common unit of both readings. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` why ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` differences `

- ` Array item ` — ` string `

### Structure: ` model `

- ` anyOf 1 ` — [` DimensionReading `](#output-json-schema-type-dimensionreading)
- ` anyOf 2 ` — ` null `

### Structure: ` on_sheet `

- ` anyOf 1 ` — [` DimensionReading `](#output-json-schema-type-dimensionreading)
- ` anyOf 2 ` — ` null `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Referenced types

#### Output JSON Schema type ComparisonStatus

` string `

enum: ` ["equivalent", "changed", "ambiguous", "unresolved"] `


#### Output JSON Schema type DimensionReading

` object `

Unrounded values, in mm or degrees. Limits are absolute, even for signed deviations.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` nominal ` | ` number ` | Yes |  | format: ` "double" ` |
| ` upper ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ComparisonStatus": {
      "enum": [
        "equivalent",
        "changed",
        "ambiguous",
        "unresolved"
      ],
      "type": "string"
    },
    "DimensionReading": {
      "description": "Unrounded values, in mm or degrees. Limits are absolute, even for signed deviations.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lower": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "nominal": {
          "format": "double",
          "type": "number"
        },
        "upper": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "nominal",
        "lower",
        "upper"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "One comparison, scoped to the explicit match. No differences are claimed without both readings.",
  "properties": {
    "constraint": {
      "type": "string"
    },
    "differences": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimension": {
      "type": "string"
    },
    "drawing": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "model": {
      "anyOf": [
        {
          "$ref": "#/$defs/DimensionReading"
        },
        {
          "type": "null"
        }
      ]
    },
    "model_unit": {
      "type": "string"
    },
    "on_sheet": {
      "anyOf": [
        {
          "$ref": "#/$defs/DimensionReading"
        },
        {
          "type": "null"
        }
      ]
    },
    "path": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "plane": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "scale": {
      "description": "Effective paper to model ratio. Never applied to a measured model length.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "sheet": {
      "type": "string"
    },
    "sheet_unit": {
      "type": "string"
    },
    "status": {
      "$ref": "#/$defs/ComparisonStatus"
    },
    "unit": {
      "description": "Common unit of both readings.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "type": "string"
    },
    "why": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "drawing",
    "sheet",
    "view",
    "dimension",
    "plane",
    "constraint",
    "path",
    "status",
    "why",
    "scale",
    "model_unit",
    "sheet_unit",
    "unit",
    "model",
    "on_sheet",
    "differences"
  ],
  "title": "ComparisonResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
dimension, sheet, view: ids from drawing.inspect in the open drawing; path: reviewed occurrence ids from the root ([] for the root); plane, constraint: the annotation plane id and dimension id from annotation.list. Compare this pair only, without changing either. Returns equivalent, changed (differences in nominal, lower or upper), ambiguous or unresolved with why. Values are in mm or degrees before display rounding. Scale is paper length divided by model length. No text is interpreted and no match is chosen.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.dimension.compare",
  "label": "Compare Drawing Dimension with Model",
  "panel": "",
  "params": "dimension, sheet, view: ids from drawing.inspect in the open drawing; path: reviewed occurrence ids from the root ([] for the root); plane, constraint: the annotation plane id and dimension id from annotation.list. Compare this pair only, without changing either. Returns equivalent, changed (differences in nominal, lower or upper), ambiguous or unresolved with why. Values are in mm or degrees before display rounding. Scale is paper length divided by model length. No text is interpreted and no match is chosen.",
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
