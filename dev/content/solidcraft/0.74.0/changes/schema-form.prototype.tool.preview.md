{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "form.prototype.tool.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-form.prototype.tool.preview.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.tool.preview.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/Interpolate ` | See value pair 1 | See value pair 1 |
| ` /$defs/Pipe/properties/end ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PipeEnd"}, {"type": "null"}], "description": "How the free ends where a path segment ends are finished (soft)."} ` |
| ` /$defs/Pipe/properties/start ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PipeEnd"}, {"type": "null"}], "description": "How the free ends where a path segment starts are finished (soft). Closed loops have no\nends, and an end at a junction joins the other segments."} ` |
| ` /$defs/PipeEnd ` | See value pair 4 | See value pair 4 |
| ` /properties/interpolate ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Interpolate"}, {"type": "null"}]} ` |

#### Value pair 1: ` /$defs/Interpolate `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "vertices": {
      "default": [],
      "description": "The points the surface is to pass through, where they are now; every point when empty.",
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
```

#### Value pair 4: ` /$defs/PipeEnd `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "How a free end of a Form Pipe is finished: `soft`, a flat grid whose rim the surface rounds\noff; `flat`, flat behind a sharp rim; `round`, a half sphere; `point`, a cone one radius long\nto a creased tip; `open`, no cap, so the Form finishes to a surface.",
  "enum": [
    "soft",
    "flat",
    "round",
    "point",
    "open"
  ],
  "type": "string"
}
```

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/InterpolateReply ` | See value pair 1 | See value pair 1 |
| ` /properties/interpolate ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/InterpolateReply"}, {"type": "null"}], "description": "What Interpolate did, in its own reply and in its preview's: how many points the surface\nnow passes through, how far they moved and what is left."} ` |
| ` /properties/symmetry_off ` | **Not present** | ` {"description": "true when this Weld or Unweld, or its preview, turned symmetry off because the result can't\nkeep it; absent otherwise.", "type": ["boolean", "null"]} ` |

#### Value pair 1: ` /$defs/InterpolateReply `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "What an Interpolate did: `interpolate` in the reply of `form.prototype.interpolate` and of its\npreview.",
  "properties": {
    "before": {
      "description": "How far the surface was from the worst of the points before (mm).",
      "format": "double",
      "type": "number"
    },
    "deviation": {
      "description": "The largest distance left between the surface and one of the points (mm), at most 1e-6.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "held": {
      "description": "How many of the given points and their partners are frozen: they stay where they were, and\nthe surface is not solved for them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "largest_move": {
      "description": "The farthest a control point went (mm).",
      "format": "double",
      "type": "number"
    },
    "moved": {
      "description": "How many control points moved.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "points": {
      "description": "How many points the surface now passes through: the given ones and their symmetry\npartners, without the frozen ones.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "points",
    "held",
    "moved",
    "largest_move",
    "before",
    "deviation"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
