{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.pattern.path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.pattern.path.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.pattern.path.md)

[Current command](../commands/solid.pattern.path.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/PathEdgePoints ` | **Not present** | ` {"description": "The points on the body's edges that are the path, one on each edge of the chain: 1 to 1000.", "items": {"$ref": "#/$defs/Point3"}, "maxItems": 1000, "minItems": 1, "type": "array"} ` |
| ` /$defs/Point3 ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/body_name_template ` | **Not present** | ` {"default": null, "description": "Copy name template, e.g. Block {i}; copies count from 1, original unchanged.", "type": ["string", "null"]} ` |
| ` /properties/path_body ` | **Not present** | ` {"description": "The name of the body whose edges are the path, instead of a sketch's curves.", "type": ["string", "null"]} ` |
| ` /properties/path_edges ` | **Not present** | ` {"$ref": "#/$defs/PathEdgePoints", "description": "The points on that body's edges that are the path, 1 to 1000."} ` |
| ` /properties/path_sketch/description ` | `` "The sketch holding the path, by id or name. Required, unless given as `sketch`." `` | `` "The sketch holding the path, by id or name, also given as `sketch`. Not needed when the\npath is a body's edges." `` |
| ` /required ` | ` ["path", "count"] ` | ` ["count"] ` |

#### Value pair 2: ` /$defs/Point3 `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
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
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

#### Value pair 3: ` /description `

**0.50.0**

```json
"Copy features, bodies or components along a chain of sketch curves. Give one of `features`,\n`bodies` or `components`, and `spacing` or `distance`. One undo step."
```

**0.52.0**

```json
"Copy features, bodies or components along a chain of sketch curves, or along a chain of a body's\nedges. Give one of `features`, `bodies` or `components`, the path (`path_sketch` and `path`, or\n`path_body` and `path_edges`), and `spacing` or `distance`. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
