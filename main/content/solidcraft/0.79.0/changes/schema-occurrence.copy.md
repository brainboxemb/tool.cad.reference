{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "occurrence.copy — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-occurrence.copy.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.copy.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/independent ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "IndependentPlacement": {
    "description": "A part placed again after a Combine used up one of its bodies, tools not kept. Placed again,\nthe part would lose that body at every placement, and the Combine refuses that. So the new\nplacements place a copy of the part of its own, made as Paste New makes it: the part as it is\nshown, without that body, unlinked from it. The Combine keeps the placement it used.",
    "properties": {
      "body": {
        "description": "The body it used up.",
        "type": "string"
      },
      "combine": {
        "description": "The Combine that used up a body of `part`.",
        "type": "string"
      },
      "component": {
        "description": "The copy, by component id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "copy": {
        "description": "The copy of its own that the new placements place, unlinked from `part`.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "part": {
        "description": "The part placed again.",
        "type": "string"
      }
    },
    "required": [
      "part",
      "copy",
      "component",
      "combine",
      "body"
    ],
    "type": "object"
  }
}
```

#### Value pair 2: ` /properties/independent `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "When a Combine had used up a body of the part, tools not kept: the new placement places a\ncopy of the part of its own instead (then `occurrence` and `component` are the copy's), and\nwhy. Left out otherwise.",
  "items": {
    "$ref": "#/$defs/IndependentPlacement"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
