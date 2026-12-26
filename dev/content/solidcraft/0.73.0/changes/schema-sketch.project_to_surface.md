{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.project_to_surface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.project_to_surface.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.project_to_surface.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/past_edge ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/past_edge `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A curve that runs past the face's edge goes on along the face's surface continued (the\ncylinder, cone, sphere, plane or spline surface the face lies on) until the curve ends,\ninstead of stopping at the edge. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/SkippedCurve ` | See value pair 1 | See value pair 1 |
| ` /properties/cut_at_edge ` | See value pair 2 | See value pair 2 |
| ` /properties/links/description ` | ` "One link for each curve, in order." ` | ` "One link for each curve that lands on the face, in order." ` |
| ` /properties/skipped ` | **Not present** | ` {"description": "The curves that miss the face (beside it, seen along the direction), left out, each with\nthe reason.", "items": {"$ref": "#/$defs/SkippedCurve"}, "type": "array"} ` |
| ` /properties/warning ` | **Not present** | ` {"description": "When curves were left out: how many, and which, in words.", "type": ["string", "null"]} ` |

#### Value pair 1: ` /$defs/SkippedCurve `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A curve `sketch.project_to_surface` left out, as it misses the face.",
  "properties": {
    "curve": {
      "description": "The curve's id.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "description": "Why it was left out.",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch the curve is drawn in.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "curve",
    "reason"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /properties/cut_at_edge `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "With `past_edge`: the links whose curve still stops short of its end, where the face's\nsurface could not be continued further (past a cone's apex, round more of a turn, or a\nspline surface that cannot be continued exactly).",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
