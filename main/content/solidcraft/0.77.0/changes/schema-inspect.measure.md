{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.measure.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /properties/summary ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/summary `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "default": null,
  "description": "Keep only the stage-check fields per body (`name`, `volume_mm3`, `bbox`, `faces`, `closed`,\nor `name` and `error`) and `total` (`volume_mm3`, `bbox`). Default: false. Ignored with\n`items`, `count_only` or `names_only`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/MeasureTotal/properties/bbox ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/BoundingBox"}, {"type": "null"}], "description": "Union of the measured bodies' bounding boxes in the returned page (mm). Omitted when no\nmeasured body has finite bounds."} ` |
| ` /$defs/MeasuredSummary ` | See value pair 2 | See value pair 2 |
| ` /$defs/SummaryBody ` | See value pair 3 | See value pair 3 |
| ` /$defs/SummaryBodyFailure ` | See value pair 4 | See value pair 4 |
| ` /$defs/SummaryBodyFigures ` | See value pair 5 | See value pair 5 |
| ` /$defs/SummaryTotal ` | See value pair 6 | See value pair 6 |
| ` /anyOf ` | See value pair 7 | See value pair 7 |

#### Value pair 2: ` /$defs/MeasuredSummary `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "description": "Summary of measured bodies (`summary: true`). Omits `unmeasured_bodies`; failed bodies carry\n`{name, error}` in `bodies`.",
  "properties": {
    "bodies": {
      "items": {
        "$ref": "#/$defs/SummaryBody"
      },
      "type": "array"
    },
    "body_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "offset": {
      "description": "Starting index applied to `bodies`; present only when `limit` or `offset` is given.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "total": {
      "$ref": "#/$defs/SummaryTotal"
    },
    "truncated": {
      "description": "Whether more bodies follow this page; present only when `limit` or `offset` is given.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "warnings": {
      "description": "What the reply says of itself, such as bodies left out of the totals. Omitted when empty.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "body_count",
    "bodies",
    "total"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/SummaryBody `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/SummaryBodyFigures"
    },
    {
      "$ref": "#/$defs/SummaryBodyFailure"
    }
  ],
  "description": "One body in a `summary: true` reply.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/SummaryBodyFailure `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "description": "Why a body could not be measured in a summary reply.",
  "properties": {
    "error": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "error"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/SummaryBodyFigures `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "description": "The stage-check figures of one measured body.",
  "properties": {
    "bbox": {
      "$ref": "#/$defs/BoundingBox"
    },
    "closed": {
      "type": "boolean"
    },
    "faces": {
      "format": "int64",
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "volume_mm3": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "closed",
    "volume_mm3",
    "bbox",
    "faces"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/SummaryTotal `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "description": "The summary totals over the returned page.",
  "properties": {
    "bbox": {
      "anyOf": [
        {
          "$ref": "#/$defs/BoundingBox"
        },
        {
          "type": "null"
        }
      ],
      "description": "Union of the measured bodies' bounding boxes in the returned page (mm). Omitted when no\nmeasured body has finite bounds."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "volume_mm3": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "volume_mm3"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /anyOf `

**0.76.0**

```json
[
  {
    "$ref": "#/$defs/MeasuredItems",
    "description": "With `items`."
  },
  {
    "$ref": "#/$defs/BodyCount",
    "description": "With `count_only`."
  },
  {
    "$ref": "#/$defs/BodyNames",
    "description": "With `names_only`."
  },
  {
    "$ref": "#/$defs/MeasuredBodies",
    "description": "Bodies."
  }
]
```

**0.77.0**

```json
[
  {
    "$ref": "#/$defs/MeasuredItems",
    "description": "With `items`."
  },
  {
    "$ref": "#/$defs/BodyCount",
    "description": "With `count_only`."
  },
  {
    "$ref": "#/$defs/BodyNames",
    "description": "With `names_only`."
  },
  {
    "$ref": "#/$defs/MeasuredSummary",
    "description": "With `summary`."
  },
  {
    "$ref": "#/$defs/MeasuredBodies",
    "description": "Bodies."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
