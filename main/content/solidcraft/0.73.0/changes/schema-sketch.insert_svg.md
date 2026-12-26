{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.insert_svg — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.insert_svg.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.insert_svg.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/group/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/group/description `

**0.61.0**

```json
"`true` makes the curves the drawing adds one group, as `sketch.group.make` makes one, with Fixed\nscale: they keep their shape and move and turn as one. The group's origin goes where `at`\nputs the file's origin (with `align` \"center\", the drawing's middle; with `size_from`\n\"viewbox\" as well, the sheet's middle) and its axis runs along `angle`, about as long as\nthe drawing is large. Text stays outside the group (groups of text are not supported yet).\nThe reply's `group` gives the group. Default: false."
```

**0.73.0**

```json
"`true` makes the curves the drawing adds one group, as `sketch.group.make` makes one, with Fixed\nscale: they keep their shape and move and turn as one. The group's origin goes where `at`\nputs the file's origin (with `align` \"center\", the drawing's middle; with `size_from`\n\"viewbox\" as well, the sheet's middle) and its axis runs along `angle`, about as long as\nthe drawing is large. Text in the drawing joins the group too.\nThe reply's `group` gives the group. Default: false."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/InsertedLayer ` | See value pair 1 | See value pair 1 |
| ` /properties/layers ` | **Not present** | ` {"description": "With a 3D DXF import into one sketch per layer: each layer, its sketch and how many curves\nand points it holds. Left out otherwise.", "items": {"$ref": "#/$defs/InsertedLayer"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/InsertedLayer `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One DXF layer of a per-layer 3D import.",
  "properties": {
    "curves": {
      "description": "How many curves and points it holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "layer": {
      "description": "The layer's name in the file.",
      "type": "string"
    },
    "sketch": {
      "description": "The 3D sketch it went into, by feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "layer",
    "sketch",
    "curves"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
