{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.dimension.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.dimension.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.dimension.edit.json)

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
| ` alternate_unit ` | [` SecondUnitChoice `](#input-json-schema-type-secondunitchoice) \| ` null ` | No | Its second unit (#22084): \`drawing\` to show the drawing's again, \`none\`, or \`\{unit, decimals, place\}\`. |  |
| ` decimals ` | ` integer ` | No |  | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` diameter ` | ` boolean ` | No | A radial dimension's: its diameter, or its radius. |  |
| ` direction ` | ` not specified ` | No | A linear, length, chain or set dimension's. |  |
| ` first_end ` | [` EndStyle `](#input-json-schema-type-endstyle) \| ` null ` | No | How its dimension lines end at the first thing it measures from, or \`null\` to end them there as its sheet's do. |  |
| ` fraction_denominator ` | ` integer ` | No | For \`fractional\_inch\`: 2, 4, 8, 16, 32 or 64. Given alone, it changes the fraction of a dimension that is written as fractional inches. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` length_format ` | ` string \| null ` | No | How it writes its length, \`decimal\` or \`fractional\_inch\`, or \`null\` to write it as the drawing does again. |  |
| ` line_through_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A drag: a point the dimension line passes through, as \`text\_to\_mm\` (a baseline set's nearest line, or the end of an ordinate set's leaders). It sets \`offset\_mm\`, or a radial one's \`text\`, which turns with its leader. The same placement limits apply. |  |
| ` linear ` | ` not specified ` | No | A diameter's: shown as a linear dimension running this way (\`horizontal\`, \`vertical\` or \`\{"along": \[x, y\]\}\`), or \`null\` for a leader again. |  |
| ` offset_mm ` | ` number ` | No |  | format: ` "double" ` |
| ` other_side ` | ` boolean ` | No | An angle's: π minus the smaller angle. |  |
| ` override_text ` | ` string \| null ` | No | Text shown instead of the number, or \`null\` to show the number again. |  |
| ` reading ` | ` string ` | No |  |  |
| ` role ` | [` RoleParam `](#input-json-schema-type-roleparam) | No | \`normal\`, \`auxiliary\` (a reference dimension, in parentheses) or \`exact\` (a basic dimension, boxed); an auxiliary or exact one takes no tolerance. Refused as \`tolerance\` is. |  |
| ` second_end ` | [` EndStyle `](#input-json-schema-type-endstyle) \| ` null ` | No | How its dimension lines end at the other end, or \`null\` to end them there as its sheet's do. |  |
| ` targets ` | [` TargetsSet `](#input-json-schema-type-targetsset) \| ` null ` | No | A set's targets: some taken out by number, then some added after the rest. It stays the one dimension. |  |
| ` text ` | ` any ` | No |  |  |
| ` text_direction ` | ` string ` | No | How its text sits: \`aligned\` with and above its line, or \`unidirectional\` (horizontal), or \`null\` to sit as the drawing's standard sets it again. |  |
| ` text_height ` | ` number ` | No | The height its text is set at, in millimetres, 1 to 50, or \`null\` to set it at the drawing's text height again. | format: ` "double" ` |
| ` text_to_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets \`offset\_mm\` and \`text\`. For \`cylinder\`, \`faces\` and \`silhouettes\` dimensions, a drag can refuse a line between the measured ends. |  |
| ` tolerance ` | [` ToleranceParam `](#input-json-schema-type-toleranceparam) \| ` null ` | No | Tolerance or ISO 286 fit code (\`\{plus, minus\}\`, \`\{upper, lower\}\`, or \`\{fit: "H7"\}\`), or \`null\` to remove it. Refused while it shows that of the sketch dimension it was brought in from: \`sketch.dimension\_tolerance\` changes it there. |  |


#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingDimensionSetPoint

` array ` of (` number `) \| ` object `

A chain's point or a set's origin or target: a corner as a linear dimension takes one, or a centre annotation of the view by its id: \{mark\} for a centre mark's centre, \{line\_end: \{line, end: \`a\` or \`b\`\}\} for a centre line's own end, or \{circle\} for a pitch circle's centre.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type EndStyle

` string `

How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none. enum: ` ["filled_arrow", "closed_arrow", "open_arrow", "oblique", "dot", "open_circle", "none"] `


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

#### Input JSON Schema type RoleParam

` string `

A dimension's role. enum: ` ["normal", "auxiliary", "exact"] `


#### Input JSON Schema type SecondUnitChoice

` string ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["drawing", "none"] `
- ` oneOf 2 ` — ` object `
    - ` decimals ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 8 `
    - ` place ` — ` string ` (required in this object): after the first value, in brackets, or on a line under it; enum: ` ["brackets", "below"] `
    - ` unit ` — ` string ` (required in this object): a length unit, such as in or mm

#### Input JSON Schema type TargetsSet

` object `

The targets a set's edit takes out and adds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` array ` of ([` DrawingDimensionSetPoint `](#input-json-schema-type-drawingdimensionsetpoint)) | No | Corners or centre annotations added after the targets that stay. |  |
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
        "alternate_unit": {
          "anyOf": [
            {
              "$ref": "#/$defs/SecondUnitChoice"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its second unit (#22084): `drawing` to show the drawing's again, `none`, or\n`{unit, decimals, place}`."
        },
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
        "first_end": {
          "anyOf": [
            {
              "$ref": "#/$defs/EndStyle"
            },
            {
              "type": "null"
            }
          ],
          "description": "How its dimension lines end at the first thing it measures from, or `null` to end them there\nas its sheet's do."
        },
        "fraction_denominator": {
          "description": "For `fractional_inch`: 2, 4, 8, 16, 32 or 64. Given alone, it changes the fraction of a\ndimension that is written as fractional inches.",
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "length_format": {
          "description": "How it writes its length, `decimal` or `fractional_inch`, or `null` to write it as the\ndrawing does again.",
          "type": [
            "string",
            "null"
          ]
        },
        "line_through_mm": {
          "$ref": "#/$defs/Point2",
          "description": "A drag: a point the dimension line passes through, as `text_to_mm` (a baseline set's nearest\nline, or the end of an ordinate set's leaders). It sets `offset_mm`, or a radial one's `text`,\nwhich turns with its leader. The same placement limits apply."
        },
        "linear": {
          "description": "A diameter's: shown as a linear dimension running this way (`horizontal`, `vertical` or\n`{\"along\": [x, y]}`), or `null` for a leader again."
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
        "role": {
          "$ref": "#/$defs/RoleParam",
          "description": "`normal`, `auxiliary` (a reference dimension, in parentheses) or `exact` (a basic dimension,\nboxed); an auxiliary or exact one takes no tolerance. Refused as `tolerance` is."
        },
        "second_end": {
          "anyOf": [
            {
              "$ref": "#/$defs/EndStyle"
            },
            {
              "type": "null"
            }
          ],
          "description": "How its dimension lines end at the other end, or `null` to end them there as its sheet's do."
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
        "text_direction": {
          "description": "How its text sits: `aligned` with and above its line, or `unidirectional` (horizontal), or\n`null` to sit as the drawing's standard sets it again.",
          "type": "string"
        },
        "text_height": {
          "description": "The height its text is set at, in millimetres, 1 to 50, or `null` to set it at the drawing's\ntext height again.",
          "format": "double",
          "type": "number"
        },
        "text_to_mm": {
          "$ref": "#/$defs/Point2",
          "description": "A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets\n`offset_mm` and `text`. For `cylinder`, `faces` and `silhouettes` dimensions, a drag can\nrefuse a line between the measured ends."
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
          "description": "Tolerance or ISO 286 fit code (`{plus, minus}`, `{upper, lower}`, or `{fit: \"H7\"}`), or\n`null` to remove it. Refused while it shows that of the sketch dimension it was brought in\nfrom: `sketch.dimension_tolerance` changes it there."
        }
      },
      "type": "object"
    },
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingDimensionSetPoint": {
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
      "description": "A chain's point or a set's origin or target: a corner as a linear dimension takes one, or a centre annotation of the view by its id: {mark} for a centre mark's centre, {line_end: {line, end: `a` or `b`}} for a centre line's own end, or {circle} for a pitch circle's centre."
    },
    "EndStyle": {
      "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
      "enum": [
        "filled_arrow",
        "closed_arrow",
        "open_arrow",
        "oblique",
        "dot",
        "open_circle",
        "none"
      ],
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
    "RoleParam": {
      "description": "A dimension's role.",
      "enum": [
        "normal",
        "auxiliary",
        "exact"
      ],
      "type": "string"
    },
    "SecondUnitChoice": {
      "oneOf": [
        {
          "enum": [
            "drawing",
            "none"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "decimals": {
              "maximum": 8,
              "minimum": 0,
              "type": "integer"
            },
            "place": {
              "description": "after the first value, in brackets, or on a line under it",
              "enum": [
                "brackets",
                "below"
              ],
              "type": "string"
            },
            "unit": {
              "description": "a length unit, such as in or mm",
              "type": "string"
            }
          },
          "required": [
            "unit",
            "decimals",
            "place"
          ],
          "type": "object"
        }
      ]
    },
    "TargetsSet": {
      "additionalProperties": false,
      "description": "The targets a set's edit takes out and adds.",
      "properties": {
        "add": {
          "description": "Corners or centre annotations added after the targets that stay.",
          "items": {
            "$ref": "#/$defs/DrawingDimensionSetPoint"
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
| ` warnings ` | ` array ` of (` string `) | No | What to know about it: a sketch dimension's tolerance it no longer shows, as it measures another way. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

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
    },
    "warnings": {
      "description": "What to know about it: a sketch dimension's tolerance it no longer shows, as it measures\nanother way.",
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
dimension: its id; set: {offset_mm?: signed, as add's, on the view's own axes (positive above or left, and a turned view turns those sides with it; an ordinate set uses the other side, or moves closer, where its own would lie over another view or off the paper), text?: centred or {at: [x, y]}, decimals?: 0..6, text_height?: the height its text is set at, in millimetres, 1 to 50, or null to set it at the drawing's again, text_direction?: aligned (with and above its line) or unidirectional (horizontal), or null to sit as the drawing's standard sets it again, length_format?: decimal or fractional_inch, or null to write its length as the drawing does again, fraction_denominator?: 2, 4, 8, 16, 32 or 64 (alone, the fraction of a fractional one), alternate_unit?: drawing (the drawing's again), none, or {unit, decimals, place}, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} a brace each; without {value} it is shown instead of the number), or null to show the number again; first_end?, second_end?: as add's, each filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for its sheet's; tolerance?: {plus, minus}, {upper, lower}, {fit: "H7"}, or null to remove it; role?: normal, auxiliary (in parentheses) or exact (boxed), an auxiliary or exact one without a tolerance (both refused while it shows those of the sketch dimension it was brought in from: sketch.dimension_tolerance changes them there); direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a radial dimension's, linear?: a diameter's way as a linear dimension, or null for a leader again, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, each once], add?: [corners or centre annotations, as add's]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader (a baseline set's nearest line, the end of an ordinate set's leaders) passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → {dimension, changed: [fields], warnings?: a sketch dimension's tolerance it no longer shows, as another direction or other_side measures another size}. For cylinder, faces and silhouettes dimensions, a drag can refuse a line between the measured ends. If so, place it past an end. What it measures stays, a set's targets aside: to measure something else, add a new one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo step, none when nothing changes; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.edit",
  "label": "Edit Drawing Dimension",
  "panel": "",
  "params": "dimension: its id; set: {offset_mm?: signed, as add's, on the view's own axes (positive above or left, and a turned view turns those sides with it; an ordinate set uses the other side, or moves closer, where its own would lie over another view or off the paper), text?: centred or {at: [x, y]}, decimals?: 0..6, text_height?: the height its text is set at, in millimetres, 1 to 50, or null to set it at the drawing's again, text_direction?: aligned (with and above its line) or unidirectional (horizontal), or null to sit as the drawing's standard sets it again, length_format?: decimal or fractional_inch, or null to write its length as the drawing does again, fraction_denominator?: 2, 4, 8, 16, 32 or 64 (alone, the fraction of a fractional one), alternate_unit?: drawing (the drawing's again), none, or {unit, decimals, place}, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} a brace each; without {value} it is shown instead of the number), or null to show the number again; first_end?, second_end?: as add's, each filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for its sheet's; tolerance?: {plus, minus}, {upper, lower}, {fit: \"H7\"}, or null to remove it; role?: normal, auxiliary (in parentheses) or exact (boxed), an auxiliary or exact one without a tolerance (both refused while it shows those of the sketch dimension it was brought in from: sketch.dimension_tolerance changes them there); direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a radial dimension's, linear?: a diameter's way as a linear dimension, or null for a leader again, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, each once], add?: [corners or centre annotations, as add's]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader (a baseline set's nearest line, the end of an ordinate set's leaders) passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → {dimension, changed: [fields], warnings?: a sketch dimension's tolerance it no longer shows, as another direction or other_side measures another size}. For cylinder, faces and silhouettes dimensions, a drag can refuse a line between the measured ends. If so, place it past an end. What it measures stays, a set's targets aside: to measure something else, add a new one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo step, none when nothing changes; no model is evaluated.",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
