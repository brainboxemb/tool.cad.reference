{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.redefine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.redefine.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.redefine.md)

[Current command](../commands/sketch.redefine.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/FlipAxis ` | **Not present** | ` {"description": "The in-plane axis a half turn is about.", "enum": ["x", "y"], "type": "string"} ` |
| ` /$defs/SketchFlip ` | **Not present** | `` {"anyOf": [{"type": "boolean"}, {"$ref": "#/$defs/FlipAxis"}], "description": "A sketch plane's half turn: `true` or either in-plane axis."} `` |
| ` /properties/flip ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/flip `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/SketchFlip"
    },
    {
      "type": "null"
    }
  ],
  "default": null,
  "description": "Not on a face: `true`, `\"x\"` or `\"y\"` turns the new plane half way about that in-plane axis\n(as `sketch.create`'s `flip`), `false` keeps the new plane's own side. Default: when the new\nplane faces the other way, it is turned so the sketch keeps facing the way it did and stays\nupright (the reply's `flip` says about which axis)."
}
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/FlipAxis ` | **Not present** | ` {"description": "The in-plane axis a half turn is about.", "enum": ["x", "y"], "type": "string"} ` |
| ` /properties/flip ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlipAxis"}, {"type": "null"}], "description": "When the new plane was turned half way: the in-plane axis it was turned about."} ` |

Native metadata comparison only; runtime compatibility is not verified.
