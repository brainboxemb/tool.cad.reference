{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.tolerance_stack — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.tolerance_stack.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.tolerance_stack.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingDimensionId ` | **Not present** | ` {"description": "A dimension's id: 13 characters of lowercase Crockford base32.", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingDimensionReference ` | See value pair 2 | See value pair 2 |
| ` /$defs/StackContributorInput/properties/drawing_dimension ` | See value pair 3 | See value pair 3 |
| ` /$defs/StackContributorInput/properties/nominal/description ` | `` "Nominal dimension in mm. Provide either `nominal` or `parameter`, not both." `` | `` "Fixed nominal dimension in mm. Give exactly one of `nominal`, `parameter` or `drawing_dimension`." `` |
| ` /$defs/StackContributorInput/properties/parameter/description ` | ` "Name of a numeric design parameter (evaluated in mm) to use as the nominal value." ` | ` "Name of a design length parameter, evaluated at full precision in mm. Unitless values retain their mm interpretation." ` |
| ` /$defs/StackContributorInput/properties/sigma_level/exclusiveMinimum ` | **Not present** | ` 0 ` |
| ` /$defs/StackContributorInput/properties/sigma_level/format ` | ` "double" ` | **Not present** |
| ` /$defs/StackContributorInput/properties/sigma_level/maximum ` | ` 12.0 ` | ` 12 ` |
| ` /$defs/StackContributorInput/properties/sigma_level/minimum ` | ` 0.0 ` | **Not present** |
| ` /properties/rss_sigma/exclusiveMinimum ` | **Not present** | ` 0 ` |
| ` /properties/rss_sigma/format ` | ` "double" ` | **Not present** |
| ` /properties/rss_sigma/maximum ` | ` 12.0 ` | ` 12 ` |
| ` /properties/rss_sigma/minimum ` | ` 0.0 ` | **Not present** |

#### Value pair 2: ` /$defs/DrawingDimensionReference `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "A live measurement in one saved drawing. IDs keep the source independent of the open view.",
  "properties": {
    "dimension": {
      "$ref": "#/$defs/DrawingDimensionId",
      "description": "The dimension's stable ID, as `drawing.dimension.add` reports it."
    },
    "drawing": {
      "$ref": "#/$defs/DrawingDimensionId",
      "description": "The drawing's stable ID, as `drawing.create` or `drawing.inspect` reports it."
    },
    "member": {
      "description": "Zero-based member of a chain, baseline or ordinate dimension; required for those kinds.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "drawing",
    "dimension"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/StackContributorInput/properties/drawing_dimension `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/DrawingDimensionReference"
    },
    {
      "type": "null"
    }
  ],
  "default": null,
  "description": "A drawing dimension resolved from its named geometry each time the stack is inspected.\nReads the current measurement in model mm, never overridden text or a historical value."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingDimensionId ` | **Not present** | ` {"description": "A dimension's id: 13 characters of lowercase Crockford base32.", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingDimensionReference ` | See value pair 2 | See value pair 2 |
| ` /$defs/StackContributorReport/properties/drawing_dimension ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/DrawingDimensionReference"}, {"type": "null"}], "description": "The drawing measurement that supplies this contributor's current nominal."} ` |

#### Value pair 2: ` /$defs/DrawingDimensionReference `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "A live measurement in one saved drawing. IDs keep the source independent of the open view.",
  "properties": {
    "dimension": {
      "$ref": "#/$defs/DrawingDimensionId",
      "description": "The dimension's stable ID, as `drawing.dimension.add` reports it."
    },
    "drawing": {
      "$ref": "#/$defs/DrawingDimensionId",
      "description": "The drawing's stable ID, as `drawing.create` or `drawing.inspect` reports it."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "member": {
      "description": "Zero-based member of a chain, baseline or ordinate dimension; required for those kinds.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "drawing",
    "dimension"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
