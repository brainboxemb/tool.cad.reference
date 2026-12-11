{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.dimension.edit",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.dimension.edit.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.dimension.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.dimension.edit.json)

## Input JSON Schema

What \`drawing.dimension.edit\` takes: the dimension, and what to change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | [` DrawingDimensionId `](#input-json-schema-type-drawingdimensionid) | Yes |  |  |
| ` set ` | [` DimensionSet `](#input-json-schema-type-dimensionset) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DimensionSet

` object `

What \`drawing.dimension.edit\` changes, each only when given. What a dimension measures isn't one of them, a set's targets aside: to measure something else, add a new one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` decimals ` | ` integer ` | No |  | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` diameter ` | ` boolean ` | No | A radial dimension's: its diameter, or its radius. |  |
| ` direction ` | ` not specified ` | No | A linear, length, chain or set dimension's. |  |
| ` line_through_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A drag: a point the dimension line passes through, as \`text\_to\_mm\` (a baseline set's nearest line, or the end of an ordinate set's leaders). It sets \`offset\_mm\`, or a radial one's \`text\`, which turns with its leader. |  |
| ` offset_mm ` | ` number ` | No |  | format: ` "double" ` |
| ` other_side ` | ` boolean ` | No | An angle's: π minus the smaller angle. |  |
| ` override_text ` | ` string \| null ` | No | Text shown instead of the number, or \`null\` to show the number again. |  |
| ` reading ` | ` string ` | No |  |  |
| ` targets ` | [` TargetsSet `](#input-json-schema-type-targetsset) \| ` null ` | No | A set's targets: some taken out by number, then some added after the rest. It stays the one dimension. |  |
| ` text ` | ` any ` | No |  |  |
| ` text_to_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets \`offset\_mm\` and \`text\`. |  |
| ` tolerance ` | [` ToleranceParam `](#input-json-schema-type-toleranceparam) \| ` null ` | No | Tolerance or ISO 286 fit code (\`\{plus, minus\}\`, \`\{upper, lower\}\`, or \`\{fit: "H7"\}\`), or \`null\` to remove it. |  |


#### Input JSON Schema type DrawingDimensionCorner

` array ` of (` number `) \| ` object `

A corner: a point \[x, y, z\] in the design's frame, or \{point\}, \{edges: \[2 to 16 edges that meet there\]\}, \{centre: an edge that is a circle or an arc\} for its centre (a hole's), or \{intersection: \{a, b\}\} for the virtual sharp where two lines meet (each line \{edge: an edge\} or \{axis: a cylinder or cone face\}, with its own path?), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type FitToleranceParam

` object `

An ISO 286 fit code, e.g. \`"H7"\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fit ` | ` string ` | Yes |  |  |


#### Input JSON Schema type LimitsToleranceParam

` object `

Absolute upper and lower limits, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` number ` | Yes |  | format: ` "double" ` |
| ` upper ` | ` number ` | Yes |  | format: ` "double" ` |


#### Input JSON Schema type PlusMinusToleranceParam

` object `

Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` minus ` | ` number ` | Yes | Lower deviation below nominal (\`-minus\`, e.g. \`0.1\` for \`±0.1\`). | format: ` "double" ` |
| ` plus ` | ` number ` | Yes | Upper deviation above nominal (\`+plus\`). | format: ` "double" ` |


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type TargetsSet

` object `

The targets a set's edit takes out and adds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` array ` of ([` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner)) | No | Corners added after the targets that stay. |  |
| ` remove ` | ` array ` of (` integer `) | No | Targets taken out, by their numbers from 0 in the set as it is; each once. | default: ` [] ` |


#### Input JSON Schema type ToleranceParam

[` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam) \| [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam) \| [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

Tolerance or fit code on a single drawing dimension: \`\{plus, minus\}\` deviations, \`\{upper, lower\}\` limits, or \`\{fit: "H7"\}\`.

- ` anyOf 1 ` — [` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam)
- ` anyOf 2 ` — [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam)
- ` anyOf 3 ` — [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DimensionSet": {
      "additionalProperties": false,
      "description": "What `drawing.dimension.edit` changes, each only when given. What a dimension measures isn't\none of them, a set's targets aside: to measure something else, add a new one.",
      "properties": {
        "decimals": {
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "diameter": {
          "description": "A radial dimension's: its diameter, or its radius.",
          "type": "boolean"
        },
        "direction": {
          "description": "A linear, length, chain or set dimension's."
        },
        "line_through_mm": {
          "$ref": "#/$defs/Point2",
          "description": "A drag: a point the dimension line passes through, as `text_to_mm` (a baseline set's nearest\nline, or the end of an ordinate set's leaders). It sets `offset_mm`, or a radial one's `text`,\nwhich turns with its leader."
        },
        "offset_mm": {
          "format": "double",
          "type": "number"
        },
        "other_side": {
          "description": "An angle's: π minus the smaller angle.",
          "type": "boolean"
        },
        "override_text": {
          "description": "Text shown instead of the number, or `null` to show the number again.",
          "type": [
            "string",
            "null"
          ]
        },
        "reading": {
          "type": "string"
        },
        "targets": {
          "anyOf": [
            {
              "$ref": "#/$defs/TargetsSet"
            },
            {
              "type": "null"
            }
          ],
          "description": "A set's targets: some taken out by number, then some added after the rest. It stays the\none dimension."
        },
        "text": true,
        "text_to_mm": {
          "$ref": "#/$defs/Point2",
          "description": "A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets\n`offset_mm` and `text`."
        },
        "tolerance": {
          "anyOf": [
            {
              "$ref": "#/$defs/ToleranceParam"
            },
            {
              "type": "null"
            }
          ],
          "description": "Tolerance or ISO 286 fit code (`{plus, minus}`, `{upper, lower}`, or `{fit: \"H7\"}`), or\n`null` to remove it."
        }
      },
      "type": "object"
    },
    "DrawingDimensionCorner": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A corner: a point [x, y, z] in the design's frame, or {point}, {edges: [2 to 16 edges that meet there]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
    },
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "FitToleranceParam": {
      "additionalProperties": false,
      "description": "An ISO 286 fit code, e.g. `\"H7\"`.",
      "properties": {
        "fit": {
          "type": "string"
        }
      },
      "required": [
        "fit"
      ],
      "type": "object"
    },
    "LimitsToleranceParam": {
      "additionalProperties": false,
      "description": "Absolute upper and lower limits, in the drawing's units (degrees for an angle).",
      "properties": {
        "lower": {
          "format": "double",
          "type": "number"
        },
        "upper": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "upper",
        "lower"
      ],
      "type": "object"
    },
    "PlusMinusToleranceParam": {
      "additionalProperties": false,
      "description": "Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).",
      "properties": {
        "minus": {
          "description": "Lower deviation below nominal (`-minus`, e.g. `0.1` for `±0.1`).",
          "format": "double",
          "type": "number"
        },
        "plus": {
          "description": "Upper deviation above nominal (`+plus`).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "plus",
        "minus"
      ],
      "type": "object"
    },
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
    },
    "TargetsSet": {
      "additionalProperties": false,
      "description": "The targets a set's edit takes out and adds.",
      "properties": {
        "add": {
          "description": "Corners added after the targets that stay.",
          "items": {
            "$ref": "#/$defs/DrawingDimensionCorner"
          },
          "type": "array"
        },
        "remove": {
          "default": [],
          "description": "Targets taken out, by their numbers from 0 in the set as it is; each once.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "type": "object"
    },
    "ToleranceParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlusMinusToleranceParam"
        },
        {
          "$ref": "#/$defs/LimitsToleranceParam"
        },
        {
          "$ref": "#/$defs/FitToleranceParam"
        }
      ],
      "description": "Tolerance or fit code on a single drawing dimension: `{plus, minus}` deviations,\n`{upper, lower}` limits, or `{fit: \"H7\"}`."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.dimension.edit` takes: the dimension, and what to change.",
  "properties": {
    "dimension": {
      "$ref": "#/$defs/DrawingDimensionId"
    },
    "set": {
      "$ref": "#/$defs/DimensionSet"
    }
  },
  "required": [
    "dimension",
    "set"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.dimension.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The fields the edit changed. |  |
| ` dimension ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.dimension.edit` returns.",
  "properties": {
    "changed": {
      "description": "The fields the edit changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimension": {
      "type": "string"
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
    }
  },
  "required": [
    "dimension",
    "changed"
  ],
  "title": "EditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
dimension: its id; set: {offset_mm?, text?: centred or {at: [x, y]}, decimals?: 0..6, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} 
             a brace each; without {value} it is shown instead of the number), or null to show the number again; tolerance?: {plus, minus}, {upper, lower}, {fit: "H7"}, or null to remove it; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a 
             radial dimension's, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, 
             each once], add?: [corners]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a 
             set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], 
             a point its line, arc or leader (a baseline set's nearest line, the end of an ordinate set's leaders) passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → 
             {dimension, changed: [fields]}. What it measures stays, a set's targets aside: to measure something else, add a new 
             one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo 
             step, none when nothing changes; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.edit",
  "label": "Edit Drawing Dimension",
  "panel": "",
  "params": "dimension: its id; set: {offset_mm?, text?: centred or {at: [x, y]}, decimals?: 0..6, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} \n             a brace each; without {value} it is shown instead of the number), or null to show the number again; tolerance?: {plus, minus}, {upper, lower}, {fit: \"H7\"}, or null to remove it; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a \n             radial dimension's, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, \n             each once], add?: [corners]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a \n             set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], \n             a point its line, arc or leader (a baseline set's nearest line, the end of an ordinate set's leaders) passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → \n             {dimension, changed: [fields]}. What it measures stays, a set's targets aside: to measure something else, add a new \n             one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo \n             step, none when nothing changes; no model is evaluated.",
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
| 0.61.0 (current) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/drawing.dimension.edit.md) | metadata changed | input: modified |
| [0.56.0](../../0.56.0/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.dimension.edit.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/drawing.dimension.edit.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.dimension.edit.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
