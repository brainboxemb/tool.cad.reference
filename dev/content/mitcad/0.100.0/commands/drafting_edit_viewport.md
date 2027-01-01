{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_viewport",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_viewport.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_viewport.json)

2D drafting: the model space on a sheet \> \`drafting\_edit\_viewport\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_viewport.json)

## Native command JSON Schema

Changes a model space viewport of a sheet (mitcad#5584), one undo step (Edit Model Space View): window (a new window, the scale kept: the frame follows about its place), scale (the window kept, the frame follows), zoom (a factor about the window's middle, the frame kept), pan (moves the window by model units), frame (a new frame on the sheet, the scale kept: the window follows, the model staying where it is on the sheet), place (moves the frame's middle), show\_frame (mitcad#5813: false hides the frame's outline on the sheet, in prints, PDF and SVG, a DXF or DWG file writing it on Defpoints; true shows it again; alone its undo step is Hide or Show Model Space View Frame). A viewport whose display is locked refuses window, scale, zoom, pan and frame; place and show\_frame change it. Its paper space VIEWPORT follows. Result as drafting\_add\_viewport's, with show\_frame. Its reference: model\_reference \{"command": "drafting\_edit\_viewport"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_viewport" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The model space viewport's view id | minimum: ` 1 ` |
| ` anchor ` | ` object ` | No | Instead of place or frame (mitcad#5816): the view moved, after the other changes, so that a point of the model space lies on a sheet point |  |
| ` frame ` | ` array ` of (` array ` of (` number `)) | No | A new frame on the sheet (two opposite corners, millimeters) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` pan ` | ` array ` of (` number `) | No | Moves the window by these model units | minItems: ` 2 `; maxItems: ` 2 ` |
| ` place ` | ` array ` of (` number `) | No | A new place of the frame's middle on the sheet, millimeters | minItems: ` 2 `; maxItems: ` 2 ` |
| ` scale ` | ` number \| string ` | No | A new scale, sheet millimeters per model millimeter (0.1 is 1:10); or "sheet": the sheet's scale, followed as it changes | exclusiveMinimum: ` 0 ` |
| ` sheet ` | ` integer ` | No | The sheet (from 0) the view is on; found by view when left out | minimum: ` 0 ` |
| ` show_frame ` | ` boolean ` | No | Show Frame: false hides the frame's outline on the sheet and in prints and files, true shows it again |  |
| ` window ` | ` array ` of (` array ` of (` number `)) | No | A new window of the model space (two opposite corners, the drawing's unit) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` zoom ` | ` number ` | No | Zooms about the window's middle by this factor: 2 shows half the window twice as large | exclusiveMinimum: ` 0 ` |


### Structure: ` anchor `

- ` at ` — ` array ` of (` number `) (required in this object): Where it goes on the sheet, millimeters; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` model ` — ` array ` of (` number `) (required in this object): The point of the model space, in the drawing's unit; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` frame `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` pan `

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
    "cmd": "drafting_edit_viewport",
    "drawing": "D1",
    "scale": 0.2,
    "view": 1
  },
  {
    "cmd": "drafting_edit_viewport",
    "drawing": "D1",
    "frame": [
      [
        100,
        100
      ],
      [
        160,
        140
      ]
    ],
    "view": 1
  },
  {
    "cmd": "drafting_edit_viewport",
    "drawing": "D1",
    "pan": [
      10,
      0
    ],
    "view": 1,
    "zoom": 2
  },
  {
    "cmd": "drafting_edit_viewport",
    "drawing": "D1",
    "show_frame": false,
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a model space viewport of a sheet (mitcad#5584), one undo step (Edit Model Space View): window (a new window, the scale kept: the frame follows about its place), scale (the window kept, the frame follows), zoom (a factor about the window's middle, the frame kept), pan (moves the window by model units), frame (a new frame on the sheet, the scale kept: the window follows, the model staying where it is on the sheet), place (moves the frame's middle), show_frame (mitcad#5813: false hides the frame's outline on the sheet, in prints, PDF and SVG, a DXF or DWG file writing it on Defpoints; true shows it again; alone its undo step is Hide or Show Model Space View Frame). A viewport whose display is locked refuses window, scale, zoom, pan and frame; place and show_frame change it. Its paper space VIEWPORT follows. Result as drafting_add_viewport's, with show_frame. Its reference: model_reference {\"command\": \"drafting_edit_viewport\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_viewport",
      "drawing": "D1",
      "scale": 0.2,
      "view": 1
    },
    {
      "cmd": "drafting_edit_viewport",
      "drawing": "D1",
      "frame": [
        [
          100,
          100
        ],
        [
          160,
          140
        ]
      ],
      "view": 1
    },
    {
      "cmd": "drafting_edit_viewport",
      "drawing": "D1",
      "pan": [
        10,
        0
      ],
      "view": 1,
      "zoom": 2
    },
    {
      "cmd": "drafting_edit_viewport",
      "drawing": "D1",
      "show_frame": false,
      "view": 1
    }
  ],
  "properties": {
    "anchor": {
      "additionalProperties": false,
      "description": "Instead of place or frame (mitcad#5816): the view moved, after the other changes, so that a point of the model space lies on a sheet point",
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
      "const": "drafting_edit_viewport"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "frame": {
      "description": "A new frame on the sheet (two opposite corners, millimeters)",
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
    "pan": {
      "description": "Moves the window by these model units",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "place": {
      "description": "A new place of the frame's middle on the sheet, millimeters",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "scale": {
      "description": "A new scale, sheet millimeters per model millimeter (0.1 is 1:10); or \"sheet\": the sheet's scale, followed as it changes",
      "exclusiveMinimum": 0,
      "type": [
        "number",
        "string"
      ]
    },
    "sheet": {
      "description": "The sheet (from 0) the view is on; found by view when left out",
      "minimum": 0,
      "type": "integer"
    },
    "show_frame": {
      "description": "Show Frame: false hides the frame's outline on the sheet and in prints and files, true shows it again",
      "type": "boolean"
    },
    "view": {
      "description": "The model space viewport's view id",
      "minimum": 1,
      "type": "integer"
    },
    "window": {
      "description": "A new window of the model space (two opposite corners, the drawing's unit)",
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
    "zoom": {
      "description": "Zooms about the window's middle by this factor: 2 shows half the window twice as large",
      "exclusiveMinimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "drafting_edit_viewport",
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

### `drafting_edit_viewport`

```json
{"cmd": "drafting_edit_viewport", "drawing": "D1", "view": 1, "scale": 0.2}
{"cmd": "drafting_edit_viewport", "drawing": "D1", "view": 1,
 "frame": [[100, 100], [160, 140]]}
{"cmd": "drafting_edit_viewport", "drawing": "D1", "view": 1, "pan": [10, 0], "zoom": 2}
```

- `view`: the model space viewport by its view id; `sheet` (optional)
  must be its sheet.
- What changes, in this order: `window` (a new window, the scale kept:
  the frame grows or shrinks about the place), `scale` (the window kept:
  the frame grows or shrinks about the place; `"sheet"`: the sheet's,
  followed as it changes), `zoom` (a positive factor
  about the window's middle, the frame kept: 2 shows half the window
  twice as large), `pan` (`[dx, dy]` model units: the window moves so, the
  model the other way on the sheet, turned as the view is), `frame` (two corners of a new frame
  on the sheet, the scale kept: the window becomes what the new frame
  covers, so the model stays where it is on the sheet and the place
  becomes the frame's middle), `place` (moves the frame, and the model in
  it, to a new middle), `anchor` (`{"model": [x, y], "at": [x, y]}`,
  instead of `place` and `frame`: moves the view, as the other changes
  leave it, so that that point of the model space lies on that sheet
  point). At least one; `frame` with neither `window` nor `place`.
- **Display Locked** refuses `window`, `scale`, `zoom`, `pan` and `frame`
  in words (unlock it in the frame's Properties first); `place` moves a
  locked view. One at the sheet's scale still changes with it.
- A view at the sheet's scale stays at it through `window`, `pan`, `frame`
  and `place`; a `scale` of its own and `zoom` end it.
- `show_frame` (Show Frame): `false` hides the frame's
  outline, `true` shows it again; the view keeps it as its subject's
  `hide_frame` (`true`, left out when shown), saved with it. A hidden
  frame's `VIEWPORT` stays, on its layer: `drafting_view` of the sheet
  leaves it out (its `style` names the hidden frames, so that an asker
  holding the sheet's tiles asks again), as do prints and PDF and SVG
  files; `drafting_export_dxf` writes it on the layer `Defpoints`, which
  is not plotted (added to the file, not to the drawing, when the
  drawing has none), and a file read back shows it, on that layer. Alone
  it is one undo step of its own, `Hide Model Space View Frame` or `Show
  Model Space View Frame`, and nothing when it is as given; a display
  locked allows it.
- The view's `VIEWPORT` follows (its middle, width, height, view middle
  and view height; a file's own view target stays, the `view_center`
  measured from it); a view without one (a sheet whose `VIEWPORT`s were
  erased) gets one, as `drafting_add_viewport` makes it.
- One undo step, `Edit Model Space View`. Answer as
  `drafting_add_viewport`'s. Refused in words as it is, and for a view
  that is not a model space viewport, nothing to change, a hidden view.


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

## 2D drafting: details of a model space view

`add_drawing_view` with `type` `detail` takes a model space viewport, or a
detail of one, as its `parent`:

- It shows the drawing's model space inside the circle, cut to the circle,
  and follows it. It keeps no window and no frozen layers of its own: both
  come from the viewport it is made from, whose `drafting_viewport_layers`
  hold in it too. `drafting_edit_viewport` and `drafting_viewport_layers`
  refuse the detail itself.
