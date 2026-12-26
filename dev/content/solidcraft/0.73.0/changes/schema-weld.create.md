{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.create.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.create.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/SymbolFont ` | See value pair 1 | See value pair 1 |
| ` /$defs/SymbolLookSchema ` | See value pair 2 | See value pair 2 |
| ` /$defs/WeldCornerAtParams ` | See value pair 3 | See value pair 3 |
| ` /$defs/WeldOtherSideParams ` | See value pair 4 | See value pair 4 |
| ` /$defs/WeldPathParams ` | See value pair 5 | See value pair 5 |
| ` /$defs/WeldSectionParams ` | See value pair 6 | See value pair 6 |
| ` /properties/angle ` | See value pair 7 | See value pair 7 |
| ` /properties/bead_colour ` | See value pair 8 | See value pair 8 |
| ` /properties/corners ` | **Not present** | ` {"default": null, "description": "How the bead turns its path's corners, for edge welds and fillets alike: mitred, rounded\nor wrapped. Omitted: the type's own (an edge weld's wrap_corners).", "type": ["string", "null"]} ` |
| ` /properties/corners_at ` | **Not present** | `` {"description": "Corners turned on their own, each by its point. Omitted: every corner as `corners`.", "items": {"$ref": "#/$defs/WeldCornerAtParams"}, "type": ["array", "null"]} `` |
| ` /properties/different_halves/description ` | ` "different halves. Default: false." ` | ` "Each half of a fillet's face set on its own (face2, size h2). Default: false." ` |
| ` /properties/ends/description ` | ` "End treatment: square (default), tapered or rounded." ` | ` "End treatment: square (default), tapered or rounded; the start's, and the last end's too\nunless last_end is given." ` |
| ` /properties/extent ` | See value pair 13 | See value pair 13 |
| ` /properties/face/description ` | ` "Face: flat, convex or concave. Default: flat for butt/plug, convex otherwise." ` | ` "Face: standard (no surface finish given), flat, convex or concave. Default: flat for\nbutt/plug, convex otherwise." ` |
| ` /properties/face2 ` | **Not present** | ` {"default": null, "description": "A fillet's second half's face, with different_halves: flat, convex or concave. Default: face.", "type": ["string", "null"]} ` |
| ` /properties/flip_up ` | **Not present** | ` {"default": null, "description": "With path: the second leg, or the groove, below the sketch's plane. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/groove/description ` | ` "Butt groove: square, v (default), bevel, u, j, y, hy, x or k." ` | ` "Butt groove: square, v (default), bevel, u, j, y, hy, x, k, uu (double-U), jj (double-J),\nflare_bevel or flare_v." ` |
| ` /properties/last_end ` | **Not present** | ` {"default": null, "description": "The last end's treatment where it differs from the start's: square, tapered or rounded.", "type": ["string", "null"]} ` |
| ` /properties/other_side ` | See value pair 19 | See value pair 19 |
| ` /properties/pass_height ` | See value pair 20 | See value pair 20 |
| ` /properties/passes ` | **Not present** | ` {"default": null, "description": "Passes per layer, root first, shown with passes_shown. Default: one pass.", "items": {"format": "uint32", "minimum": 0, "type": "integer"}, "type": ["array", "null"]} ` |
| ` /properties/passes_vertical ` | **Not present** | ` {"default": null, "description": "The layers stand side by side (a weld built up sideways) instead of stacked. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/path ` | See value pair 23 | See value pair 23 |
| ` /properties/plain_texture ` | **Not present** | ` {"default": null, "description": "The beads without their process's texture. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/replace ` | **Not present** | ` {"description": "The weld this one replaces (Edit Weld), keeping its identity and number.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /properties/root_face ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "With path: a groove's root face c, and the radius R at a U's or J's root (mm). Omitted: ISO\n9692-1's."} ` |
| ` /properties/root_radius ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}]} ` |
| ` /properties/sections ` | See value pair 28 | See value pair 28 |
| ` /properties/size/description ` | See value pair 29 | See value pair 29 |
| ` /properties/spots_grouped ` | **Not present** | ` {"default": null, "description": "Spots evenly spaced in a row drawn as one symbol, d ○ n (e) (ISO 2553:2019 5.8). Default:\nfalse, one symbol per spot.", "type": ["boolean", "null"]} ` |
| ` /properties/symbol_look ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SymbolLookSchema"}, {"type": "null"}], "default": null, "description": "How its symbol looks in the 3D view; a part left out takes the design's default."} ` |

#### Value pair 1: ` /$defs/SymbolFont `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "oneOf": [
    {
      "enum": [
        "proportional",
        "monospace"
      ],
      "type": "string"
    },
    {
      "additionalProperties": false,
      "description": "An installed font by its family name; a computer without it draws the proportional one.",
      "properties": {
        "named": {
          "type": "string"
        }
      },
      "required": [
        "named"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 2: ` /$defs/SymbolLookSchema `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then\nthe view's own.",
  "properties": {
    "colour": {
      "description": "sRGB, each 0 to 255.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "font": {
      "anyOf": [
        {
          "$ref": "#/$defs/SymbolFont"
        },
        {
          "type": "null"
        }
      ]
    },
    "font_size": {
      "description": "The lettering's height, screen points, 4 to 72; the whole symbol scales with it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "line_width": {
      "description": "Every line's width, screen points, 0.1 to 10.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 3: ` /$defs/WeldCornerAtParams `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "One corner of the weld's path turned on its own, against `corners` (clicked in the Weld\npanel's preview).",
  "properties": {
    "at": {
      "description": "The corner's point in mm, as the weld's build reads it.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "corners": {
      "description": "mitred, rounded or wrapped.",
      "type": "string"
    }
  },
  "required": [
    "at",
    "corners"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/WeldOtherSideParams `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "The other side's own weld, on a weld on both sides (ISO 2553:2019 5.4.2: each side dimensioned\non its own). The picks and everything else are the arrow side's.",
  "properties": {
    "face": {
      "default": null,
      "description": "Face, as face. Default: convex.",
      "type": [
        "string",
        "null"
      ]
    },
    "groove": {
      "default": null,
      "description": "Butt groove, as groove. Default: v.",
      "type": [
        "string",
        "null"
      ]
    },
    "penetration": {
      "default": null,
      "description": "Butt penetration, as penetration. Default: full.",
      "type": [
        "string",
        "null"
      ]
    },
    "size": {
      "additionalProperties": {
        "$ref": "#/$defs/LengthExpr"
      },
      "description": "Sizes, as size. Omitted: the type's basic sizes.",
      "type": [
        "object",
        "null"
      ]
    },
    "size_by_leg": {
      "default": null,
      "description": "size by leg. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "weld_type": {
      "description": "Type id, as weld_type.",
      "type": "string"
    }
  },
  "required": [
    "weld_type"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/WeldPathParams `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "A floating weld's path: the sketch (its feature id) and its curves' ids, chained end to end\nfrom the first curve's start, or closed contours of it, welded round (a surfacing weld fills\nthem, holes left out); the second leg stands on the sketch's normal side.",
  "properties": {
    "contours": {
      "default": null,
      "description": "Contours, each by the ids of the curves round it.",
      "items": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "curves": {
      "default": [],
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "profiles": {
      "default": null,
      "description": "Contours by their index in the sketch's closed profiles.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/WeldSectionParams `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "One length of an intermittent row set on its own; start and length accept length expressions\nin mm, the start from the path's start.",
  "properties": {
    "ends": {
      "default": null,
      "description": "This length's start end: square, tapered or rounded. Omitted: the weld's. Its last end is\n`last_end`'s alone (FO32: give both to shape both ends).",
      "type": [
        "string",
        "null"
      ]
    },
    "last_end": {
      "default": null,
      "description": "This length's last end: square, tapered or rounded. Omitted: the weld's last end.",
      "type": [
        "string",
        "null"
      ]
    },
    "length": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ]
    },
    "number": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "other_side": {
      "default": null,
      "description": "A length of the other side's row (a fillet on both sides). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "skip": {
      "default": null,
      "description": "Left out. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "start": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "required": [
    "number"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /properties/angle `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "With path: a fillet's angle between its legs, or a groove's opening α (V, Y) or bevel β\n(bevel, half-Y, U, J), in degrees over 0 and under 180. Omitted: 90 for a fillet, ISO\n9692-1 Table 1's for a groove.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 8: ` /properties/bead_colour `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "The colour of its beads, sRGB, each 0 to 255. Omitted: weld blue with the process's tints.",
  "items": {
    "format": "uint8",
    "maximum": 255,
    "minimum": 0,
    "type": "integer"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 13: ` /properties/extent `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "From/To: [start, length] (mm), the start from the path's start. Fillet, butt, edge and seam\nwelds along one run. Omitted: the whole path.",
  "items": {
    "$ref": "#/$defs/LengthExpr"
  },
  "maxItems": 2,
  "minItems": 2,
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 19: ` /properties/other_side `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/WeldOtherSideParams"
    },
    {
      "type": "null"
    }
  ],
  "description": "With both_sides: the other side's own weld where it differs from the arrow side's (its\ntype, groove, penetration, face and sizes). Omitted: the same weld on both sides."
}
```

#### Value pair 20: ` /properties/pass_height `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "The height of each layer of passes (length expression), which sets how many layers the\nweld is laid in. Omitted: from the standard where the weld is taller than one pass lays."
}
```

#### Value pair 23: ` /properties/path `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/WeldPathParams"
    },
    {
      "type": "null"
    }
  ],
  "description": "A floating weld (fillet, butt, edge, tack or surfacing; spot, seam, plug and stud welds\nneed their parts): sketch curves it runs along, in place of picks. A floating groove takes\nits plates' thickness as size t (s with partial penetration; a flare groove's rounds'\ndiameter), an edge weld its width w, a surfacing weld a closed profile. Omitted: the weld\nis placed by its picks."
}
```

#### Value pair 28: ` /properties/sections `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Lengths of the intermittent row (spans) set on their own or left out, each by its number\nin the row (1 the first from the weld's start). Omitted: the row as laid.",
  "items": {
    "$ref": "#/$defs/WeldSectionParams"
  },
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 29: ` /properties/size/description `

**0.61.0**

```json
"Type-specific positive sizes: a,z,z1,z2,h,s,d,w,t,l,e (length expressions), n (unitless positive integer)."
```

**0.73.0**

```json
"Type-specific positive sizes: a,z,z1,z2,h,h2,s,d,w,t,l,e,o (length expressions), n (unitless positive integer).\nA spot weld with the inset `o`, an edge of its top sheet in `line` and a click on the face\nbeside it in `point` lays a row of spots along the edge, `o` in from it: one every `e`, or\n`n` (at most 10000) spread evenly (#24180 W48); without `o` it lays its clicked spots.\nh2: a fillet's second half's face height, with different_halves. A butt weld's t only with\npath (a floating groove's plate thickness)."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/notes ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/notes `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "What the Weld panel tells of the weld built here, in its builder's words (a size made\nsmaller, a step filled, a stretch left out); none for a weld whose previewed bead was\nplaced (the panel told them already) or one still being worked out.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
