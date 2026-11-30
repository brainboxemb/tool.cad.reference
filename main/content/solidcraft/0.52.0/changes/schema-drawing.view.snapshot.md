{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "drawing.view.snapshot — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-drawing.view.snapshot.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/drawing.view.snapshot.md)

[Current command](../commands/drawing.view.snapshot.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/HiddenBodyParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/Shows ` | See value pair 2 | See value pair 2 |
| ` /properties/hide_bodies ` | **Not present** | ` {"default": [], "description": "Bodies of its parts left out of this view, each on its own (none when not given).", "items": {"$ref": "#/$defs/HiddenBodyParam"}, "type": "array"} ` |
| ` /properties/shows ` | **Not present** | `` {"$ref": "#/$defs/Shows", "description": "Which bodies it draws: `all` (the default), or `design`, only those the design shows."} `` |

#### Value pair 1: ` /$defs/HiddenBodyParam `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "additionalProperties": false,
  "description": "One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root\n(`[]`, the default, for the design's own bodies), and its definition's body name, as\n`drawing.view.inspect` lists the bodies a view draws.",
  "properties": {
    "body": {
      "type": "string"
    },
    "path": {
      "default": [],
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "body"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/Shows `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "Which bodies the view draws: all (the default, whatever the browser shows) or design (only those the design shows: the browser's eyes on bodies, placements, folders and groups).",
  "enum": [
    "all",
    "design"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
