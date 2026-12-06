{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "trace_image_reference",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/trace_image_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/trace_image_reference.json)

Trace Image

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/trace_image_reference.json)

## Native command JSON Schema

Trace Image: an image reference that lies on the sketch's plane (or a plane parallel to it) traced into the sketch's own lines, arcs, circles and splines, one undo step; the image is not changed. mode whole: every outline of the image; region: only inside box, polygon or painted strokes (brush\_width); magnetic: the path along the strongest edges through points (each moved to the strongest edge near it), back to the first when closed; corridor: the one edge, or the middle of one thin stroke, that runs inside the corridor brushed along the polyline, brush\_width wide. detect (whole and region): outline (the ink's outlines, closed loops), centerline (the middle lines of thin strokes), edges (a photo's edges), auto (middle lines for a line drawing, else outlines). Every place is in the sketch's coordinates (mm). Refused in words when the image lies on another plane or nothing is found. Result: curves (c\<n\>), lines, arcs, circles, splines, loops (closed outlines: profiles), relations, deviation and tolerance (mm), detected, level, left\_out (smaller than least\_size), and the sketch edit's fields. The image\_reference\_trace query takes the same fields and changes nothing. Its reference: model\_reference \{"command": "trace\_image\_reference"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "trace_image_reference" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The image reference by its name (Image1) | minLength: ` 1 ` |
| ` sketch ` | ` string ` | Yes | The sketch the curves go into (F\<n\>) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` box ` | ` array ` of (` array ` of (` number `)) | No | region: two opposite corners of a box along the sketch's axes | minItems: ` 2 `; maxItems: ` 2 ` |
| ` brush_width ` | ` number ` | No | The brush's width, mm (painted strokes and the corridor) | exclusiveMinimum: ` 0 ` |
| ` closed ` | ` boolean ` | No | magnetic: back to the first point | default: ` false ` |
| ` constraints ` | ` boolean ` | No | Horizontal, vertical and tangent relations where they are evident | default: ` true ` |
| ` corner_angle ` | ` number ` | No | Sharper turns than this are kept as corners, degrees (default 30) | minimum: ` 1 `; maximum: ` 179 ` |
| ` corridor ` | ` array ` of (` array ` of (` number `)) | No | corridor: the brushed polyline | minItems: ` 2 ` |
| ` curves ` | ` string ` | No | lines\_arcs: lines, arcs and circles only (default); splines: freeform stretches as splines | enum: ` ["lines_arcs", "splines"] ` |
| ` detect ` | ` string ` | No | whole and region: what the image is traced into (default auto) | enum: ` ["auto", "outline", "centerline", "edges"] ` |
| ` least_size ` | ` number ` | No | Outlines and lines smaller than this are left out, mm (default ten pixels) | minimum: ` 0 ` |
| ` level ` | ` number ` | No | The ink's brightness level, 0 black to 1 white; automatic (Otsu) when left out | minimum: ` 0 `; maximum: ` 1 ` |
| ` mode ` | ` string ` | No | What is traced (default whole) | enum: ` ["whole", "region", "magnetic", "corridor"] ` |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | magnetic: the points the path runs through, in order | minItems: ` 2 ` |
| ` polygon ` | ` array ` of (` array ` of (` number `)) | No | region: a polygon's corners | minItems: ` 3 ` |
| ` sensitivity ` | ` number ` | No | Edge sensitivity: 0 only strong contrast is an edge, 1 faint contrast too (default 0.5) | minimum: ` 0 `; maximum: ` 1 ` |
| ` strokes ` | ` array ` of (` array ` of (` array ` of (` number `))) | No | region: painted strokes, brush\_width wide |  |
| ` tolerance ` | ` number ` | No | Straightness: the largest distance of the curves from the traced path, mm (at least half a pixel; default one and a half pixels) | exclusiveMinimum: ` 0 ` |


### Structure: ` box `

- ` Array item ` — ` array ` of (` number `): A corner, mm; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` corridor `

- ` Array item ` — ` array ` of (` number `): A point, mm; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): A point, mm; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` polygon `

- ` Array item ` — ` array ` of (` number `): A point, mm; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` strokes `

- ` Array item ` — ` array ` of (` array ` of (` number `)): A stroke; minItems: ` 1 `
    - ` Array item ` — ` array ` of (` number `): A point, mm; minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "trace_image_reference",
    "name": "Image1",
    "sketch": "F2"
  },
  {
    "closed": true,
    "cmd": "trace_image_reference",
    "mode": "magnetic",
    "name": "Image1",
    "points": [
      [
        0,
        0
      ],
      [
        40,
        0
      ],
      [
        40,
        25
      ]
    ],
    "sketch": "F2",
    "tolerance": 0.2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Trace Image: an image reference that lies on the sketch's plane (or a plane parallel to it) traced into the sketch's own lines, arcs, circles and splines, one undo step; the image is not changed. mode whole: every outline of the image; region: only inside box, polygon or painted strokes (brush_width); magnetic: the path along the strongest edges through points (each moved to the strongest edge near it), back to the first when closed; corridor: the one edge, or the middle of one thin stroke, that runs inside the corridor brushed along the polyline, brush_width wide. detect (whole and region): outline (the ink's outlines, closed loops), centerline (the middle lines of thin strokes), edges (a photo's edges), auto (middle lines for a line drawing, else outlines). Every place is in the sketch's coordinates (mm). Refused in words when the image lies on another plane or nothing is found. Result: curves (c<n>), lines, arcs, circles, splines, loops (closed outlines: profiles), relations, deviation and tolerance (mm), detected, level, left_out (smaller than least_size), and the sketch edit's fields. The image_reference_trace query takes the same fields and changes nothing. Its reference: model_reference {\"command\": \"trace_image_reference\"}.",
  "examples": [
    {
      "cmd": "trace_image_reference",
      "name": "Image1",
      "sketch": "F2"
    },
    {
      "closed": true,
      "cmd": "trace_image_reference",
      "mode": "magnetic",
      "name": "Image1",
      "points": [
        [
          0,
          0
        ],
        [
          40,
          0
        ],
        [
          40,
          25
        ]
      ],
      "sketch": "F2",
      "tolerance": 0.2
    }
  ],
  "properties": {
    "box": {
      "description": "region: two opposite corners of a box along the sketch's axes",
      "items": {
        "description": "A corner, mm",
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "brush_width": {
      "description": "The brush's width, mm (painted strokes and the corridor)",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "closed": {
      "default": false,
      "description": "magnetic: back to the first point",
      "type": "boolean"
    },
    "cmd": {
      "const": "trace_image_reference"
    },
    "constraints": {
      "default": true,
      "description": "Horizontal, vertical and tangent relations where they are evident",
      "type": "boolean"
    },
    "corner_angle": {
      "description": "Sharper turns than this are kept as corners, degrees (default 30)",
      "maximum": 179,
      "minimum": 1,
      "type": "number"
    },
    "corridor": {
      "description": "corridor: the brushed polyline",
      "items": {
        "description": "A point, mm",
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "minItems": 2,
      "type": "array"
    },
    "curves": {
      "description": "lines_arcs: lines, arcs and circles only (default); splines: freeform stretches as splines",
      "enum": [
        "lines_arcs",
        "splines"
      ],
      "type": "string"
    },
    "detect": {
      "description": "whole and region: what the image is traced into (default auto)",
      "enum": [
        "auto",
        "outline",
        "centerline",
        "edges"
      ],
      "type": "string"
    },
    "least_size": {
      "description": "Outlines and lines smaller than this are left out, mm (default ten pixels)",
      "minimum": 0,
      "type": "number"
    },
    "level": {
      "description": "The ink's brightness level, 0 black to 1 white; automatic (Otsu) when left out",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "mode": {
      "description": "What is traced (default whole)",
      "enum": [
        "whole",
        "region",
        "magnetic",
        "corridor"
      ],
      "type": "string"
    },
    "name": {
      "description": "The image reference by its name (Image1)",
      "minLength": 1,
      "type": "string"
    },
    "points": {
      "description": "magnetic: the points the path runs through, in order",
      "items": {
        "description": "A point, mm",
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "minItems": 2,
      "type": "array"
    },
    "polygon": {
      "description": "region: a polygon's corners",
      "items": {
        "description": "A point, mm",
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "minItems": 3,
      "type": "array"
    },
    "sensitivity": {
      "description": "Edge sensitivity: 0 only strong contrast is an edge, 1 faint contrast too (default 0.5)",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "sketch": {
      "description": "The sketch the curves go into (F<n>)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "strokes": {
      "description": "region: painted strokes, brush_width wide",
      "items": {
        "description": "A stroke",
        "items": {
          "description": "A point, mm",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "minItems": 1,
        "type": "array"
      },
      "type": "array"
    },
    "tolerance": {
      "description": "Straightness: the largest distance of the curves from the traced path, mm (at least half a pixel; default one and a half pixels)",
      "exclusiveMinimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "name",
    "sketch"
  ],
  "title": "trace_image_reference",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Trace Image

| Command / query | Fields | Result |
|---|---|---|
| `trace_image_reference` | `name` (the image reference), `sketch`; `mode` (`whole`, the default, `region`, `magnetic` or `corridor`) with its inputs; the settings below | the sketch edit's fields (`entities`, `constraints`, `status`, …), `curves` (the curves made, `c<n>`, path by path), `relations` (horizontal, vertical and tangent relations added), `lines`, `arcs`, `circles`, `splines`, `loops` (closed outlines), `deviation` (mm: the largest distance of a traced point from its curves), `tolerance`, `least_size`, `pixel_size` (mm, the image's pixel in the sketch), `detected` (what `auto` chose, or null), `level` (the ink's level used, 0 to 1), `left_out` (outlines and lines smaller than the least size), `warnings`, `notes` |

## Trace Image

```json
{"cmd": "trace_image_reference", "name": "Image1", "sketch": "F2"}
{"cmd": "trace_image_reference", "name": "Image1", "sketch": "F2", "mode": "region", "box": [[0, 0], [60, 40]], "tolerance": 0.2}
{"cmd": "trace_image_reference", "name": "Image1", "sketch": "F2", "mode": "magnetic", "points": [[0, 0], [40, 0], [40, 25]], "closed": true}
{"cmd": "trace_image_reference", "name": "Image1", "sketch": "F2", "mode": "corridor", "corridor": [[0, 5], [30, 6], [60, 5]], "brush_width": 4}
```

Classes: both are the model's own. Code: `core/image-trace` (decoding,
edges, outlines, middle lines, the live wire, corridors),
`core/sketch/src/trace_fit.rs` (the fit and its insertion),
`core/model/src/document/image_trace.rs` (the image's pixels in the
sketch, the request), `core/model-api/src/image_references.rs`. Tests:
`core.image-trace` (synthetic images: a square's and a circle's
outlines, a thin pen's frame, edges, regions, the live wire, corridors,
the decoders), the sketch crate's `trace_fit_2674_tests.rs` (a square, a
circle, an L with a fillet, a wavy outline with and without splines,
the corner angle, the insertion), `core/model-tests/analysis`
(`image_trace_tests.rs`: an image reference traced into a sketch through
the API, a closed profile).
