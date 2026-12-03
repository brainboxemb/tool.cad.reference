{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-file.insert_step.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/body_index ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/body_index `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "For a STEP file (`.step`, `.stp`) read by SolidCraft's own reader: import only the body\noccurrence with this zero-based index, in the reader's order. A body that cannot be read\nkeeps its index, and each placement of a repeated part has an index of its own. An index\npast the last, or a file or reader that cannot select, is refused. Default: every body.",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/SurfaceBody ` | See value pair 1 | See value pair 1 |
| ` /properties/surface_bodies ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/SurfaceBody `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A body of a STEP file that came in as open surfaces instead of a closed solid.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The body's name, as the import names it (one of `bodies`, before the design numbers repeats).",
      "type": "string"
    },
    "reason": {
      "description": "Why no solid could be made of it, as the import's warning says.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /properties/surface_bodies `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The bodies that came in as open surfaces of their faces because no closed solid could be made\nof them (they have no volume, so clearance and interference checks cannot see them), each with\nwhy. Only when there are some.",
  "items": {
    "$ref": "#/$defs/SurfaceBody"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
