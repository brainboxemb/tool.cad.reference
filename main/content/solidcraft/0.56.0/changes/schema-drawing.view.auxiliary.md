{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.view.auxiliary — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.view.auxiliary.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.view.auxiliary.md)

[Current command](../commands/drawing.view.auxiliary.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/AuxiliaryMode ` | See value pair 1 | See value pair 1 |
| ` /properties/mode ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/AuxiliaryMode `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "How an auxiliary view looks at the edge or face it is given.",
  "oneOf": [
    {
      "const": "folded",
      "description": "Folded from its parent, square to the edge or along an edge-on face's normal.",
      "type": "string"
    },
    {
      "const": "along_reference",
      "description": "Looking along the edge or the face's normal.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /properties/mode `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "$ref": "#/$defs/AuxiliaryMode",
  "description": "`folded` (when not given): the view looks square to the edge or along the normal of an\nedge-on face, as its parent folds. `along_reference`: the view looks along the edge (seen\nend-on) or square onto the face (at its true shape), whichever way the parent sees it."
}
```

Native metadata comparison only; runtime compatibility is not verified.
