{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.insert_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.insert_dxf.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.insert_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/at_z ` | See value pair 1 | See value pair 1 |
| ` /properties/by_layer ` | See value pair 2 | See value pair 2 |
| ` /properties/flatten ` | See value pair 3 | See value pair 3 |
| ` /properties/group/description ` | See value pair 4 | See value pair 4 |
| ` /properties/layers ` | See value pair 5 | See value pair 5 |
| ` /properties/three_d ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /properties/at_z `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "DXF 3D import only (`three_d`), mm. Moves the placed drawing up or down, as `at` moves it\nacross. It shifts the file's own heights (after `scale`) for both `align` choices, which\nleave the heights as they are. A value that is not finite is read as 0. Default: 0.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/by_layer `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "DXF 3D import only. `true` puts each layer in a 3D sketch of its own, named after the layer,\nwhen no sketch is being edited; `false` puts everything in one sketch. An edited sketch\nalways takes everything. Default: true.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/flatten `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "DXF 3D import only. A closed polyline whose corners lie within this many mm of one plane,\nmeasured after the drawing is placed, is snapped onto that plane (loops that share corners are flattened together and stay joined),\nso it is found as a planar 3D loop; one further off is left as measured. Default: none (0):\nnothing is moved.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 4: ` /properties/group/description `

**0.61.0**

```json
"`true` makes the curves the drawing adds one group, as `sketch.group.make` makes one, with Fixed\nscale: they keep their shape and move and turn as one. The group's origin goes where `at`\nputs the file's origin (with `align` \"center\", the drawing's middle; with `size_from`\n\"viewbox\" as well, the sheet's middle) and its axis runs along `angle`, about as long as\nthe drawing is large. Text stays outside the group (groups of text are not supported yet).\nThe reply's `group` gives the group. Default: false."
```

**0.73.0**

```json
"`true` makes the curves the drawing adds one group, as `sketch.group.make` makes one, with Fixed\nscale: they keep their shape and move and turn as one. The group's origin goes where `at`\nputs the file's origin (with `align` \"center\", the drawing's middle; with `size_from`\n\"viewbox\" as well, the sheet's middle) and its axis runs along `angle`, about as long as\nthe drawing is large. Text in the drawing joins the group too.\nThe reply's `group` gives the group. Default: false."
```

#### Value pair 5: ` /properties/layers `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "DXF with `three_d` only. The layers to read, by name (any case): only the entities on them\ncome in. A name the file has no layer for is refused, and the message lists the layers it\ndoes have. Default: every layer.",
  "items": {
    "type": "string"
  },
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 6: ` /properties/three_d `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "DXF only. `true` reads the drawing in 3D: LINE, POINT, POLYLINE (3D vertices) and LWPOLYLINE\nkeep their Z and come in as 3D lines and points in a 3D sketch (turned on for the sketch).\nArcs, circles, splines, text and blocks are left out. The file's `$INSUNITS` apply, and\n`scale`, `width`, `height`, `angle` (about Z), `align` and `at` ([x, y]) place the drawing\nas they do in 2D. `group` and `simplify` are refused with it. Default: false, which\nflattens onto the sketch plane as before.",
  "type": [
    "boolean",
    "null"
  ]
}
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
