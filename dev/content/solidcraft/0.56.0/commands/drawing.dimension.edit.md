{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.56.0",
  "title": "drawing.dimension.edit",
  "type": "reference",
  "url": "/solidcraft/0.56.0/commands/drawing.dimension.edit.html"
}

[Registry JSON](../../../../solidcraft/0.56.0/commands/drawing.dimension.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.56.0/describe/drawing.dimension.edit.json)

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
| ` line_through_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A drag: a point the dimension line passes through, as \`text\_to\_mm\`. It sets \`offset\_mm\`, or a radial one's \`text\`, which turns with its leader. |  |
| ` offset_mm ` | ` number ` | No |  | format: ` "double" ` |
| ` other_side ` | ` boolean ` | No | An angle's: π minus the smaller angle. |  |
| ` override_text ` | ` string \| null ` | No | Text shown instead of the number, or \`null\` to show the number again. |  |
| ` reading ` | ` string ` | No |  |  |
| ` targets ` | [` TargetsSet `](#input-json-schema-type-targetsset) \| ` null ` | No | A set's targets: some taken out by number, then some added after the rest. It stays the one dimension. |  |
| ` text ` | ` any ` | No |  |  |
| ` text_to_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets \`offset\_mm\` and \`text\`. |  |


#### Input JSON Schema type DrawingDimensionCorner

` array ` of (` number `) \| ` object `

A corner: a point \[x, y, z\] in the design's frame, or \{point\} or \{edges: \[2 to 16 edges that meet there\]\}, or \{centre: an edge that is a circle or an arc\} for its centre (a hole's), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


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
          "description": "A drag: a point the dimension line passes through, as `text_to_mm`. It sets `offset_mm`, or a\nradial one's `text`, which turns with its leader."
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
      "description": "A corner: a point [x, y, z] in the design's frame, or {point} or {edges: [2 to 16 edges that meet there]}, or {centre: an edge that is a circle or an arc} for its centre (a hole's), with path? as an edge's."
    },
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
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
             a brace each; without {value} it is shown instead of the number), or null to show the number again; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a 
             radial dimension's, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, 
             each once], add?: [corners]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a 
             set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], 
             a point its line, arc or leader passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → 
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
  "params": "dimension: its id; set: {offset_mm?, text?: centred or {at: [x, y]}, decimals?: 0..6, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} \n             a brace each; without {value} it is shown instead of the number), or null to show the number again; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a \n             radial dimension's, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, \n             each once], add?: [corners]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a \n             set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], \n             a point its line, arc or leader passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → \n             {dimension, changed: [fields]}. What it measures stays, a set's targets aside: to measure something else, add a new \n             one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo \n             step, none when nothing changes; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.dimension.edit.md) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/drawing.dimension.edit.md) | metadata changed | input: modified |
| 0.56.0 (current) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.dimension.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.dimension.edit.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/drawing.dimension.edit.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.dimension.edit.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
