{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.split_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.split_body.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.split_body.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureRefList ` | See value pair 1 | See value pair 1 |
| ` /$defs/ToolFace/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/ToolSheet/oneOf ` | See value pair 3 | See value pair 3 |
| ` /$defs/TrimPieceParams ` | See value pair 4 | See value pair 4 |
| ` /$defs/TrimPlaneParam ` | See value pair 5 | See value pair 5 |
| ` /properties/keep_name_at ` | See value pair 6 | See value pair 6 |
| ` /properties/tool/description ` | See value pair 7 | See value pair 7 |
| ` /properties/tool_bodies/description ` | `` "With `tool_sheet` `body`: more surface bodies, by name, that cut with the tool's body,\neach whole and exactly as it is. Each cuts the pieces it crosses through and must cut one." `` | `` "With `tool_sheet` `body`: more bodies, by name, that cut with the tool's body,\neach whole and exactly as it is. Each cuts the pieces it crosses through and must cut one." `` |
| ` /properties/tool_body_features ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/FeatureRefList"}, {"type": "null"}], "description": "With `tool_sheet` `body`: upstream features (by id or name) whose live bodies cut\nalongside `tool` / `tool_bodies`, each whole and exactly as it is."} `` |
| ` /properties/tool_sheet/description ` | See value pair 10 | See value pair 10 |
| ` /properties/trim_piece ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/TrimPieceParams"}, {"type": "null"}], "description": "The piece to keep. Omit it to split into all pieces for a preview."} ` |
| ` /properties/trim_planes ` | **Not present** | `` {"description": "Ordered cutting planes for a plane trim. This is separate from the single\n`plane` input and the face and sketch tools.", "items": {"$ref": "#/$defs/TrimPlaneParam"}, "type": ["array", "null"]} `` |

#### Value pair 1: ` /$defs/FeatureRefList `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    {
      "items": {
        "description": "A feature by id (a whole number) or by name.",
        "minimum": 0,
        "type": [
          "integer",
          "string"
        ]
      },
      "maxItems": 10000,
      "minItems": 0,
      "type": "array"
    }
  ],
  "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
}
```

#### Value pair 2: ` /$defs/ToolFace/description `

**0.61.0**

```json
"A face of a body, its surface extended: the body's name and a point in mm on the face."
```

**0.73.0**

```json
"A face of a body, its surface extended (a plane, a cylinder or a cone runs on by itself; a bounded surface, such as a spline's, is continued straight past the edges where its cut would end inside what it cuts): the body's name and a point in mm on the face."
```

#### Value pair 3: ` /$defs/ToolSheet/oneOf `

**0.61.0**

```json
[
  {
    "const": "extended",
    "description": "The tool face's surface, extended.",
    "type": "string"
  },
  {
    "const": "faces",
    "description": "The picked faces, exactly as they are.",
    "type": "string"
  },
  {
    "const": "body",
    "description": "Every face of the tool's surface body, exactly as it is.",
    "type": "string"
  }
]
```

**0.73.0**

```json
[
  {
    "const": "extended",
    "description": "The tool face's surface, extended.",
    "type": "string"
  },
  {
    "const": "faces",
    "description": "The picked faces, exactly as they are.",
    "type": "string"
  },
  {
    "const": "body",
    "description": "The whole tool body, a surface body or a solid, exactly as it is.",
    "type": "string"
  }
]
```

#### Value pair 4: ` /$defs/TrimPieceParams `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "One result of splitting a solid by the trim planes.",
  "properties": {
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point in the body's frame to distinguish disconnected pieces on the same sides."
    },
    "sides": {
      "description": "One side per plane in selection order, true for the positive side.",
      "items": {
        "type": "boolean"
      },
      "type": "array"
    }
  },
  "required": [
    "sides"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/TrimPlaneParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "additionalProperties": false,
      "description": "Only in `timeline.redefine`: zero-based index in the original ordered list.",
      "properties": {
        "saved_plane": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "saved_plane"
      ],
      "type": "object"
    },
    {
      "$ref": "#/$defs/Plane"
    }
  ],
  "description": "A new plane or the exact definition of a plane from the split being edited."
}
```

#### Value pair 6: ` /properties/keep_name_at `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point3"
    },
    {
      "type": "null"
    }
  ],
  "description": "The world point on or inside exactly one piece. That piece keeps the original body's name.\nOmit this point to use the usual piece order. Use it when keeping all pieces."
}
```

#### Value pair 7: ` /properties/tool/description `

**0.61.0**

```json
"A face of a body to split along, its surface extended. Read when none of `sketch`, `line`\nand `curves` is given."
```

**0.73.0**

```json
"A face of a body to split along, its surface extended (a plane, a cylinder or a cone runs\non by itself; a bounded surface, such as a spline's, is continued straight past the edges\nwhere its cut would end inside the body). Read when none of `sketch`, `line` and `curves`\nis given."
```

#### Value pair 10: ` /properties/tool_sheet/description `

**0.61.0**

```json
"With `tool`: what of the tool body cuts. `extended` (the default): the face's surface\nextended. `faces`: the `tool` face and the faces at `tool_faces`, exactly as they are, not\nextended. `body`: every face of the tool's surface body, exactly as it is; it also splits\na surface body, into the regions the tool bodies cut it into."
```

**0.73.0**

```json
"With `tool`: what of the tool body cuts. `extended` (the default): the face's surface\nextended. `faces`: the `tool` face and the faces at `tool_faces`, exactly as they are, not\nextended. `body`: the whole tool body, exactly as it is: every face of a surface body, or a\nsolid's boundary, which leaves the part inside the solid and the rest; it also splits\na surface body, into the regions the tool bodies cut it into."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/PickedEdge ` | See value pair 2 | See value pair 2 |
| ` /properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /properties/ms/description ` | ` "How long the feature took to evaluate, in milliseconds." ` | `` "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since)." `` |
| ` /properties/picks ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /$defs/PickedEdge `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Where one edge pick of a fillet or chamfer landed.",
  "properties": {
    "body": {
      "description": "The body the edge is on.",
      "type": "string"
    },
    "distance": {
      "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "edge": {
      "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pick": {
      "description": "The point picked.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "pick",
    "body",
    "edge",
    "index",
    "distance"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/picks `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
  "items": {
    "$ref": "#/$defs/PickedEdge"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
