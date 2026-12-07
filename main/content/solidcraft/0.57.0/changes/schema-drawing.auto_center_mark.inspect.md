{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.auto_center_mark.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.auto_center_mark.inspect.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.auto_center_mark.inspect.md)

[Current command](../commands/drawing.auto_center_mark.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/BoltCircleResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/NoBoltCircleResult ` | See value pair 2 | See value pair 2 |
| ` /properties/bolt_circles ` | **Not present** | ` {"description": "The bolt circles the view's holes make, read before exclusions: each is drawn while any of\nits holes keeps its mark.", "items": {"$ref": "#/$defs/BoltCircleResult"}, "type": "array"} ` |
| ` /properties/no_bolt_circle ` | **Not present** | ` {"description": "Each placed body whose holes make no bolt circle, and why.", "items": {"$ref": "#/$defs/NoBoltCircleResult"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/BoltCircleResult `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "A bolt circle: a circle through the centres of holes laid evenly round it.",
  "properties": {
    "centre": {
      "description": "Its centre, in model millimetres.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "diameter": {
      "description": "Its diameter, in model millimetres.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "marks": {
      "description": "How many automatic marks it passes through.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "centre",
    "diameter",
    "marks"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/NoBoltCircleResult `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "A placed body's holes that make no bolt circle.",
  "properties": {
    "body": {
      "description": "The body's name; absent for marks that name no body.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "holes": {
      "description": "How many hole centres it has in the view, holes on one centre counted once.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "path": {
      "description": "The occurrences the body is placed through, from the top; empty for the design's own body.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "type": "string"
    }
  },
  "required": [
    "holes",
    "why"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
