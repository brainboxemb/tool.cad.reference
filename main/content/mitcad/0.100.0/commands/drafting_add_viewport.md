{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_add_viewport",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_add_viewport.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_add_viewport.json)

2D drafting: the model space on a sheet \> \`drafting\_add\_viewport\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_add_viewport.json)

## Native command JSON Schema

Puts a window of a drawing's 2D model space on a sheet as a model space viewport (mitcad#5584), one undo step (Add Model Space View): the window at a scale (sheet millimeters per model millimeter, 0.1 is 1:10) with its frame's middle at place (the sheet's middle when left out), or fitted into a frame on the sheet (fit: the largest scale at which it fits, in the frame's middle); give scale or fit. Its frame is a paper space VIEWPORT on layer (the current layer when left out), written to DXF and DWG as a file's own viewport. Result: drawing, sheet, view, handle (the frame's VIEWPORT), window, scale, place, frame (two corners, sheet millimeters), locked, sheet\_scale (whether it follows the sheet's scale). Its reference: model\_reference \{"command": "drafting\_add\_viewport"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_add_viewport" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` sheet ` | ` integer ` | Yes | The sheet (from 0) the view goes on | minimum: ` 0 ` |
| ` window ` | ` array ` of (` array ` of (` number `)) | Yes | Two opposite corners of the window of the model space it shows, in the drawing's unit | minItems: ` 2 `; maxItems: ` 2 ` |
| ` anchor ` | ` object ` | No | Instead of place (mitcad#5816): the view placed so that a point of the model space lies on a sheet point, at the scale given or fitted |  |
| ` fit ` | ` array ` of (` array ` of (` number `)) | No | Instead of scale: two opposite corners of a frame on the sheet, millimeters, into which the window is fitted | minItems: ` 2 `; maxItems: ` 2 ` |
| ` layer ` | ` string ` | No | The paper space layer of its frame, by name (any case) or handle |  |
| ` place ` | ` array ` of (` number `) | No | The frame's middle on the sheet, millimeters, with scale; the sheet's middle when left out | minItems: ` 2 `; maxItems: ` 2 ` |
| ` scale ` | ` number \| string ` | No | Sheet millimeters per model millimeter: 0.1 is 1:10, 2 is 2:1; or "sheet": the sheet's scale, its first base view's, which the view then follows (mitcad#6965) | exclusiveMinimum: ` 0 ` |


### Structure: ` anchor `

- ` at ` — ` array ` of (` number `) (required in this object): Where it goes on the sheet, millimeters; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` model ` — ` array ` of (` number `) (required in this object): The point of the model space, in the drawing's unit; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` fit `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` place `

- ` Array item ` — ` number `

### Structure: ` window `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_add_viewport",
    "drawing": "D1",
    "place": [
      210,
      148.5
    ],
    "scale": 0.1,
    "sheet": 0,
    "window": [
      [
        0,
        0
      ],
      [
        200,
        100
      ]
    ]
  },
  {
    "cmd": "drafting_add_viewport",
    "drawing": "D1",
    "fit": [
      [
        20,
        20
      ],
      [
        400,
        277
      ]
    ],
    "sheet": 0,
    "window": [
      [
        0,
        0
      ],
      [
        200,
        100
      ]
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a window of a drawing's 2D model space on a sheet as a model space viewport (mitcad#5584), one undo step (Add Model Space View): the window at a scale (sheet millimeters per model millimeter, 0.1 is 1:10) with its frame's middle at place (the sheet's middle when left out), or fitted into a frame on the sheet (fit: the largest scale at which it fits, in the frame's middle); give scale or fit. Its frame is a paper space VIEWPORT on layer (the current layer when left out), written to DXF and DWG as a file's own viewport. Result: drawing, sheet, view, handle (the frame's VIEWPORT), window, scale, place, frame (two corners, sheet millimeters), locked, sheet_scale (whether it follows the sheet's scale). Its reference: model_reference {\"command\": \"drafting_add_viewport\"}.",
  "examples": [
    {
      "cmd": "drafting_add_viewport",
      "drawing": "D1",
      "place": [
        210,
        148.5
      ],
      "scale": 0.1,
      "sheet": 0,
      "window": [
        [
          0,
          0
        ],
        [
          200,
          100
        ]
      ]
    },
    {
      "cmd": "drafting_add_viewport",
      "drawing": "D1",
      "fit": [
        [
          20,
          20
        ],
        [
          400,
          277
        ]
      ],
      "sheet": 0,
      "window": [
        [
          0,
          0
        ],
        [
          200,
          100
        ]
      ]
    }
  ],
  "properties": {
    "anchor": {
      "additionalProperties": false,
      "description": "Instead of place (mitcad#5816): the view placed so that a point of the model space lies on a sheet point, at the scale given or fitted",
      "properties": {
        "at": {
          "description": "Where it goes on the sheet, millimeters",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "model": {
          "description": "The point of the model space, in the drawing's unit",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "model",
        "at"
      ],
      "type": "object"
    },
    "cmd": {
      "const": "drafting_add_viewport"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "fit": {
      "description": "Instead of scale: two opposite corners of a frame on the sheet, millimeters, into which the window is fitted",
      "items": {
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
    "layer": {
      "description": "The paper space layer of its frame, by name (any case) or handle",
      "type": "string"
    },
    "place": {
      "description": "The frame's middle on the sheet, millimeters, with scale; the sheet's middle when left out",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "scale": {
      "description": "Sheet millimeters per model millimeter: 0.1 is 1:10, 2 is 2:1; or \"sheet\": the sheet's scale, its first base view's, which the view then follows (mitcad#6965)",
      "exclusiveMinimum": 0,
      "type": [
        "number",
        "string"
      ]
    },
    "sheet": {
      "description": "The sheet (from 0) the view goes on",
      "minimum": 0,
      "type": "integer"
    },
    "window": {
      "description": "Two opposite corners of the window of the model space it shows, in the drawing's unit",
      "items": {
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
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet",
    "window"
  ],
  "title": "drafting_add_viewport",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

### `drafting_add_viewport`

```json
{"cmd": "drafting_add_viewport", "drawing": "D1", "sheet": 0,
 "window": [[0, 0], [200, 100]], "place": [210, 148.5], "scale": 0.1}
{"cmd": "drafting_add_viewport", "drawing": "D1", "sheet": 0,
 "window": [[0, 0], [200, 100]], "fit": [[20, 20], [400, 277]]}
```

- `sheet` (from 0), `window`: two opposite corners of the model space
  (the drawing's unit), in any order.
- `scale` (a positive number) with `place` (the sheet's middle when left
  out), or `fit`: two opposite corners of a frame on the sheet; the
  window takes the largest scale at which it fits the frame, its place
  the frame's middle (the frame made is the window's shape, inside the
  one given). One of `scale` and `fit`; `place` only with `scale`.
  `"scale": "sheet"` is the sheet's scale, which the view then follows
  ([Views at the sheet's scale](drawing-views.md#views-at-the-sheets-scale));
  refused on a sheet without a base view.
- `layer`: the frame's `VIEWPORT`'s layer, by name or handle; the current
  layer (`CLAYER`) when left out. It takes the other properties new
  entities take.
- `anchor` (instead of `place`): `{"model": [x, y], "at": [x, y]}`, a
  point of the model space (a symbol's connection point) and the sheet
  point it goes on (a centerline's point): the view is placed by that
  point, at the scale given or fitted, rather than by its middle. It
  places once; the view moves freely afterwards.
- One undo step, `Add Model Space View`. Answer: `drawing`, `sheet`,
  `view` (the view's id), `handle` (its `VIEWPORT`'s), `window` (two
  corners, the least first), `scale`, `place`, `frame` (two corners, sheet
  millimetres), `locked` (Display Locked), `show_frame` (Show Frame,
  below) and `sheet_scale` (whether it follows the sheet's scale).
- Refused in words: a window or frame of no width or height, a number
  that is not finite, a scale or a fit that is not positive, both or
  neither of `scale` and `fit`, `place` with `fit`, a sheet the drawing
  lacks, a layer it lacks, a drawing without 2D drafting (nothing drawn
  in it yet) or whose 2D drafting is not read (its files missing).


## Views at the sheet's scale

The sheet's scale is its first base view's (on a sheet without one, its
first view's that is not a linked drawing's): what the title block's
`{scale}` gives (`DrawingSheet::title_scale_view`). A view can follow it:

- **Which views.** Base views (a Flat Pattern's too), projected, section,
  auxiliary and detail views, and model space views
  (`drafting_add_viewport` and `drafting_edit_viewport` take
  `"scale": "sheet"`: [2D drafting](drafting.md#drafting_add_viewport)).
  Refused in words for the view whose scale is the sheet's, for a revolved
  cross-section (at its parent's) and for a linked drawing's view.

### Leaders and offsets between a sheet's views > `drafting_viewport_snap` query

A model space view is placed by one of its points too: `anchor`
(`{"model": [x, y], "at": [x, y]}`) of `drafting_add_viewport` and
`drafting_edit_viewport` puts that point of the model space on that
sheet point, instead of the view's middle on `place` ([the model space
on a sheet](drafting.md#2d-drafting-the-model-space-on-a-sheet)). It
places once: the view can be moved freely afterwards, unless an offset
holds it.

#### 2D drafting > The drafting view > `drafting_view`

- Answer: `drawing`, `units` (the drawing's `DrawingUnits`), `style` (a
  key of the header and tables the tiles were drawn with: when it
  changes, every tile is to be asked for again), `chunks` (the tokens of
  the chunks the window meets, in draw order), `tiles` (those not in
  `known`: `token`, `position`, `entities` drawn, `groups` by pen:
  `color` `#rrggbb` or none for the view's ink, `weight` in millimeters
  with `$LWDISPLAY`, `alpha`, `lines` as flat `[x0, y0, x1, y1, …]`
  polylines, `fills` as lists of rings (even-odd), `bands`, the areas
  polylines' widths cover, as lists of overlapping rings (filled by the
  nonzero rule), `dots`, `texts` with `at`,
  `height`, `rotation`, `width`, `text`, and `wipeouts`), `shown`,
  `culled`, `extents` of the whole space; for a viewport `viewport`:
  `window`, `middle`, `place` on the sheet, `scale` (sheet
  millimeters per unit) and `rotation` (the view's turn, degrees
  counter-clockwise): a model point p lies on the sheet at
  `place + (p - middle) * scale`, turned by `rotation` about `place`;
  the tiles are the model space's, not turned; `locked`: whether the
  view's frame `VIEWPORT` has Display Locked, as `drafting_add_viewport`
  and `drafting_edit_viewport` answer it.

### 2D drafting: the model space on a sheet > `drafting_edit_viewport`

- The view's `VIEWPORT` follows (its middle, width, height, view middle
  and view height; a file's own view target stays, the `view_center`
  measured from it); a view without one (a sheet whose `VIEWPORT`s were
  erased) gets one, as `drafting_add_viewport` makes it.

- One undo step, `Edit Model Space View`. Answer as
  `drafting_add_viewport`'s. Refused in words as it is, and for a view
  that is not a model space viewport, nothing to change, a hidden view.

### 2D drafting: the model space on a sheet > `drafting_viewport_fit` query

The scale and place a window takes fitted into the frame, as
`drafting_add_viewport`'s `fit` makes it, for a preview of Fit: `scale`,
`place` and `frame` (the frame made, two corners). Refused as the command
is for a window or frame of no size.

## 2D drafting: Dimension on the Model tab

The constraint it adds is a dimensional constraint as Dimensional
Constraint's (`dimensional_constraint`, `DCON`), named `d1`, `ang1`,
`rad1`, `dia1` as those are, but always **annotational** (`"form":
"annotational"` in `drafting_constraints`), the one exception to the
dynamic form `DCON` and `drafting_add_constraint` give by default: it is
drawn as a dimension of the current dimension style, its label
*name=value* (an expression as typed, `d1=2*6`), in the annotational
constraints' tile (`constraints-<n>`) that the Model tab, the sheets'
model space views (`drafting_add_viewport`, a `model_space` view of
`add_drawing_view`), Print and the exported PDF draw, once per view and
at the view's scale, with the true value measured in the model space. A
model space view never draws the constraints' marks (geometric symbols,
dynamic constraints). `drafting_edit_constraint` changes its value, expression, name, form,
style or label place; undo, redo, save and
open keep it as any constraint.
