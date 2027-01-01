{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_drawing_view.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_drawing_view.json)

## Native command JSON Schema

Adds a view to a sheet: a base view of the model, or a projected, section, detail or auxiliary view of another view; points in sheet mm. Not on a cut sheet. Result: the view's id and place. Its reference: model\_reference \{"command": "add\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` type ` | ` string ` | Yes | The view's type (auxiliary: looking along the parent's plane square to a straight edge picked on it, so that a face seen edge on along that edge shows its true shape) | enum: ` ["base", "projected", "section", "detail", "auxiliary"] ` |
| ` at ` | ` array ` of (` number `) | No | Where the view's middle goes (a detail's center); beside its parent or in the sheet's middle when left out: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` bounded ` | ` boolean ` | No | A section limited to its line: only that stretch is cut and hatched, and its mark runs along it (a half section: from an outside edge to the symmetry axis); the whole plane, marked across the whole parent, when false; the drawing's sections\_along\_line when left out |  |
| ` camera ` | ` object ` | No | A base view seen as the 3D view's camera sees it: toward the eye and up in the design's coordinates, turned into the view's frame (instead of direction) |  |
| ` center ` | ` array ` of (` number `) | No | A detail's circle on its parent: its center: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center_marks ` | ` boolean ` | No | Center marks and center lines worked out from the model (on when left out) |  |
| ` cut ` | ` string ` | No | What path makes (offset when left out) | enum: ` ["offset", "angled"] ` |
| ` depth ` | ` number ` | No | A section view's depth, model mm: only what lies within it behind the cut is shown, the cut faces staying; everything behind the cut when left out. Not for a cross-section | exclusiveMinimum: ` 0 ` |
| ` direction ` | ` string \| object ` | No | A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso\_top\_left, iso\_bottom\_right, iso\_bottom\_left), \{"toward\_eye": \[x, y, z\], "x\_axis": \[x, y, z\]\} or \{"toward\_eye", "up"\} (a camera's); the front when left out |  |
| ` edge ` | ` not specified ` | No | An auxiliary view's straight edge on its parent: a model edge as drawing\_pick answers it (\{"body", "edge", ...\}), or a sheet point \[x, y\] where the parent's straight edge nearest it is found; an edge seen as a point or a curved one is refused |  |
| ` explode ` | ` string ` | No | A base view's explode view by name: its subject at the explode's places with thin phantom trail lines; assembled when left out |  |
| ` explode_step ` | ` integer ` | No | One step of it alone, by its number in assembly instructions (1 is the first thing put in place: the explode view's last step): what is in place before it light, what it adds in its color with trail lines ending in an arrowhead, what comes later left out; every step done when left out | minimum: ` 0 ` |
| ` flip ` | ` boolean ` | No | A section seen the other way; an auxiliary view looking from the other side of its edge than at says | default: ` false ` |
| ` frame ` | ` string ` | No | What a base view is oriented in: component (the shown occurrence's own origin and axes, so it keeps its orientation when the occurrence moves or turns; only for an occurrence subject or a flat\_pattern with its occurrence) or assembly (the drawing's component's); the default is component for those and assembly otherwise. Its direction's axes are this frame's | enum: ` ["component", "assembly"] ` |
| ` hatch ` | ` boolean ` | No | A section's cut faces hatched (on when left out) |  |
| ` inherit_breaks ` | ` boolean ` | No | Inherit Break: a projected view beside, above or below its parent takes the parent's breaks across the axis both share (on when left out for such a view; true for another view is refused) |  |
| ` label ` | ` string ` | No | Its label; when left out the default, with its scale where that is not the sheet's (SCALE 1:2, SECTION A-A (1:2)) |  |
| ` letter ` | ` string ` | No | A section's, a detail's or an auxiliary view's letter; the next free one when left out |  |
| ` line ` | ` array ` of (` array ` of (` number `)) | No | A section's line on its parent: two sheet points \[\[x, y\], \[x, y\]\] | minItems: ` 2 `; maxItems: ` 2 ` |
| ` model_annotations ` | ` boolean ` | No | The model's annotations it sees square on (off when left out) |  |
| ` on_grid ` | ` boolean ` | No | Its place snapped to the drawing's grid while the drawing's Snap to Grid is on (an aligned view's along its parent only); as worked out when left out |  |
| ` parent ` | ` integer ` | No | The view it comes from (projected, section, detail and auxiliary views) |  |
| ` path ` | ` array ` of (` array ` of (` number `)) | No | A section's cutting line of more than one leg on its parent, in place of line: its corners, sheet points \[\[x, y\], \[x, y\], ...\]; an offset section's are squared into legs along the line and jogs across it, an angled section's are its start, its bends (one or more, a degree at least at each) and its end | minItems: ` 3 ` |
| ` placement ` | ` string ` | No | A cross-section drawn as a view of its own (removed; when left out) or turned a quarter onto its line on the parent and drawn there at the parent's scale, without label or section line (revolved; makes it a cross-section when section\_type is left out) | enum: ` ["removed", "revolved"] ` |
| ` radius ` | ` number ` | No | A detail's circle on its parent: its radius on the sheet, mm |  |
| ` retrieved_dimensions ` | ` boolean ` | No | The sketch dimensions it sees square on (off when left out) |  |
| ` scale ` | ` string \| number ` | No | "1:2", "2:1", an architectural scale ("3/4\\" = 1'", "5/8\\" = 1'", "1 1/2\\" = 1'-0\\""; its label and the title block then write it so) or a positive number; "parent" for its parent's; "sheet" for the sheet's, the first base view's, which it then follows (not for that view itself; a linked design's view takes neither it nor "fit"); "fit" for one that fits the sheet (a base view's) |  |
| ` section_type ` | ` string ` | No | A section view (what lies in the plane and behind it; when left out) or a cross-section (only what lies in the plane: the cut faces, hatched, and their outlines) | enum: ` ["view", "cross_section"] ` |
| ` sheet ` | ` integer ` | No | The sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` side ` | ` string ` | No | A projected view's side of its parent; from at when left out | enum: ` ["right", "left", "above", "below", "above_right", "above_left", "below_right", "below_left"] ` |
| ` style ` | ` object ` | No | How the view is drawn |  |
| ` subject ` | ` object ` | No | What a base view shows: \{"type": "design"\} (the bodies shown now), \{"type": "occurrence", "occurrence": "O1/O4"\} or \{"type": "bodies", "bodies": \[\{"body": "F2.b0", "occurrence": "O1"\}\]\} or a sheet-metal body's Flat Pattern \{"type": "flat\_pattern", "body": "F3.b0", "occurrence": "O1", "bend\_notes": false, "flipped": true\} (its developed blank seen square on with its bend lines; occurrence, bend\_notes and flipped optional; flipped shows the other side of the body's Seen From) or a model space viewport \{"type": "model\_space", "window": \{"min": \[0, 0\], "max": \[4000, 3000\]\}, "scale": 0.02, "frozen\_layers": \["1A"\]\} (a window of the drawing's 2D model space, model mm, drawn at scale without the layers of those handles; give the view no scale of its own; "hide\_frame": true hides its frame, Show Frame off) or the bodies a display state shows \{"type": "display\_state", "name": "Review"\} (worked out each time the view is drawn, without applying the state; it follows the state's renames) |  |
| ` thread_symbols ` | ` boolean ` | No | Thread Symbols: its threads drawn by the drawing convention, or as their edges show them; off for an isometric or shaded view, on for others when left out |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` camera `

- ` toward_eye ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` up ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` line `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` path `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` style `

- ` hidden_lines ` — ` boolean `: default: ` false `
- ` polygonal ` — ` boolean `: Projected from a triangulation (quicker on large bodies); default: ` false `
- ` shaded ` — ` boolean `: default: ` false `
- ` tangent_edges ` — ` boolean `: default: ` false `

### Structure: ` subject `

- ` type ` — ` string ` (required in this object): enum: ` ["design", "occurrence", "bodies", "flat_pattern", "model_space", "display_state"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      120,
      150
    ],
    "cmd": "add_drawing_view",
    "direction": "front",
    "drawing": "D1",
    "scale": "1:2",
    "type": "base"
  },
  {
    "cmd": "add_drawing_view",
    "drawing": "D1",
    "parent": 1,
    "side": "right",
    "type": "projected"
  },
  {
    "cmd": "add_drawing_view",
    "drawing": "D1",
    "line": [
      [
        100,
        150
      ],
      [
        140,
        150
      ]
    ],
    "parent": 1,
    "type": "section"
  },
  {
    "at": [
      160,
      200
    ],
    "cmd": "add_drawing_view",
    "drawing": "D1",
    "edge": [
      112,
      158
    ],
    "parent": 1,
    "type": "auxiliary"
  },
  {
    "cmd": "add_drawing_view",
    "cut": "offset",
    "drawing": "D1",
    "parent": 1,
    "path": [
      [
        90,
        140
      ],
      [
        110,
        140
      ],
      [
        110,
        155
      ],
      [
        130,
        155
      ]
    ],
    "type": "section"
  },
  {
    "cmd": "add_drawing_view",
    "direction": "right",
    "drawing": "D1",
    "frame": "component",
    "subject": {
      "occurrence": "O2",
      "type": "occurrence"
    },
    "type": "base"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a view to a sheet: a base view of the model, or a projected, section, detail or auxiliary view of another view; points in sheet mm. Not on a cut sheet. Result: the view's id and place. Its reference: model_reference {\"command\": \"add_drawing_view\"}.",
  "examples": [
    {
      "at": [
        120,
        150
      ],
      "cmd": "add_drawing_view",
      "direction": "front",
      "drawing": "D1",
      "scale": "1:2",
      "type": "base"
    },
    {
      "cmd": "add_drawing_view",
      "drawing": "D1",
      "parent": 1,
      "side": "right",
      "type": "projected"
    },
    {
      "cmd": "add_drawing_view",
      "drawing": "D1",
      "line": [
        [
          100,
          150
        ],
        [
          140,
          150
        ]
      ],
      "parent": 1,
      "type": "section"
    },
    {
      "at": [
        160,
        200
      ],
      "cmd": "add_drawing_view",
      "drawing": "D1",
      "edge": [
        112,
        158
      ],
      "parent": 1,
      "type": "auxiliary"
    },
    {
      "cmd": "add_drawing_view",
      "cut": "offset",
      "drawing": "D1",
      "parent": 1,
      "path": [
        [
          90,
          140
        ],
        [
          110,
          140
        ],
        [
          110,
          155
        ],
        [
          130,
          155
        ]
      ],
      "type": "section"
    },
    {
      "cmd": "add_drawing_view",
      "direction": "right",
      "drawing": "D1",
      "frame": "component",
      "subject": {
        "occurrence": "O2",
        "type": "occurrence"
      },
      "type": "base"
    }
  ],
  "properties": {
    "at": {
      "description": "Where the view's middle goes (a detail's center); beside its parent or in the sheet's middle when left out: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "bounded": {
      "description": "A section limited to its line: only that stretch is cut and hatched, and its mark runs along it (a half section: from an outside edge to the symmetry axis); the whole plane, marked across the whole parent, when false; the drawing's sections_along_line when left out",
      "type": "boolean"
    },
    "camera": {
      "additionalProperties": false,
      "description": "A base view seen as the 3D view's camera sees it: toward the eye and up in the design's coordinates, turned into the view's frame (instead of direction)",
      "properties": {
        "toward_eye": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "toward_eye",
        "up"
      ],
      "type": "object"
    },
    "center": {
      "description": "A detail's circle on its parent: its center: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center_marks": {
      "description": "Center marks and center lines worked out from the model (on when left out)",
      "type": "boolean"
    },
    "cmd": {
      "const": "add_drawing_view"
    },
    "cut": {
      "description": "What path makes (offset when left out)",
      "enum": [
        "offset",
        "angled"
      ],
      "type": "string"
    },
    "depth": {
      "description": "A section view's depth, model mm: only what lies within it behind the cut is shown, the cut faces staying; everything behind the cut when left out. Not for a cross-section",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "direction": {
      "description": "A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso_top_left, iso_bottom_right, iso_bottom_left), {\"toward_eye\": [x, y, z], \"x_axis\": [x, y, z]} or {\"toward_eye\", \"up\"} (a camera's); the front when left out",
      "type": [
        "string",
        "object"
      ]
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge": {
      "description": "An auxiliary view's straight edge on its parent: a model edge as drawing_pick answers it ({\"body\", \"edge\", ...}), or a sheet point [x, y] where the parent's straight edge nearest it is found; an edge seen as a point or a curved one is refused"
    },
    "explode": {
      "description": "A base view's explode view by name: its subject at the explode's places with thin phantom trail lines; assembled when left out",
      "type": "string"
    },
    "explode_step": {
      "description": "One step of it alone, by its number in assembly instructions (1 is the first thing put in place: the explode view's last step): what is in place before it light, what it adds in its color with trail lines ending in an arrowhead, what comes later left out; every step done when left out",
      "minimum": 0,
      "type": "integer"
    },
    "flip": {
      "default": false,
      "description": "A section seen the other way; an auxiliary view looking from the other side of its edge than at says",
      "type": "boolean"
    },
    "frame": {
      "description": "What a base view is oriented in: component (the shown occurrence's own origin and axes, so it keeps its orientation when the occurrence moves or turns; only for an occurrence subject or a flat_pattern with its occurrence) or assembly (the drawing's component's); the default is component for those and assembly otherwise. Its direction's axes are this frame's",
      "enum": [
        "component",
        "assembly"
      ],
      "type": "string"
    },
    "hatch": {
      "description": "A section's cut faces hatched (on when left out)",
      "type": "boolean"
    },
    "inherit_breaks": {
      "description": "Inherit Break: a projected view beside, above or below its parent takes the parent's breaks across the axis both share (on when left out for such a view; true for another view is refused)",
      "type": "boolean"
    },
    "label": {
      "description": "Its label; when left out the default, with its scale where that is not the sheet's (SCALE 1:2, SECTION A-A (1:2))",
      "type": "string"
    },
    "letter": {
      "description": "A section's, a detail's or an auxiliary view's letter; the next free one when left out",
      "type": "string"
    },
    "line": {
      "description": "A section's line on its parent: two sheet points [[x, y], [x, y]]",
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
    "model_annotations": {
      "description": "The model's annotations it sees square on (off when left out)",
      "type": "boolean"
    },
    "on_grid": {
      "description": "Its place snapped to the drawing's grid while the drawing's Snap to Grid is on (an aligned view's along its parent only); as worked out when left out",
      "type": "boolean"
    },
    "parent": {
      "description": "The view it comes from (projected, section, detail and auxiliary views)",
      "type": "integer"
    },
    "path": {
      "description": "A section's cutting line of more than one leg on its parent, in place of line: its corners, sheet points [[x, y], [x, y], ...]; an offset section's are squared into legs along the line and jogs across it, an angled section's are its start, its bends (one or more, a degree at least at each) and its end",
      "items": {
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
    "placement": {
      "description": "A cross-section drawn as a view of its own (removed; when left out) or turned a quarter onto its line on the parent and drawn there at the parent's scale, without label or section line (revolved; makes it a cross-section when section_type is left out)",
      "enum": [
        "removed",
        "revolved"
      ],
      "type": "string"
    },
    "radius": {
      "description": "A detail's circle on its parent: its radius on the sheet, mm",
      "type": "number"
    },
    "retrieved_dimensions": {
      "description": "The sketch dimensions it sees square on (off when left out)",
      "type": "boolean"
    },
    "scale": {
      "description": "\"1:2\", \"2:1\", an architectural scale (\"3/4\\\" = 1'\", \"5/8\\\" = 1'\", \"1 1/2\\\" = 1'-0\\\"\"; its label and the title block then write it so) or a positive number; \"parent\" for its parent's; \"sheet\" for the sheet's, the first base view's, which it then follows (not for that view itself; a linked design's view takes neither it nor \"fit\"); \"fit\" for one that fits the sheet (a base view's)",
      "type": [
        "string",
        "number"
      ]
    },
    "section_type": {
      "description": "A section view (what lies in the plane and behind it; when left out) or a cross-section (only what lies in the plane: the cut faces, hatched, and their outlines)",
      "enum": [
        "view",
        "cross_section"
      ],
      "type": "string"
    },
    "sheet": {
      "description": "The sheet, from 0 (default 0)",
      "minimum": 0,
      "type": "integer"
    },
    "side": {
      "description": "A projected view's side of its parent; from at when left out",
      "enum": [
        "right",
        "left",
        "above",
        "below",
        "above_right",
        "above_left",
        "below_right",
        "below_left"
      ],
      "type": "string"
    },
    "style": {
      "additionalProperties": false,
      "description": "How the view is drawn",
      "properties": {
        "hidden_lines": {
          "default": false,
          "type": "boolean"
        },
        "polygonal": {
          "default": false,
          "description": "Projected from a triangulation (quicker on large bodies)",
          "type": "boolean"
        },
        "shaded": {
          "default": false,
          "type": "boolean"
        },
        "tangent_edges": {
          "default": false,
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "subject": {
      "description": "What a base view shows: {\"type\": \"design\"} (the bodies shown now), {\"type\": \"occurrence\", \"occurrence\": \"O1/O4\"} or {\"type\": \"bodies\", \"bodies\": [{\"body\": \"F2.b0\", \"occurrence\": \"O1\"}]} or a sheet-metal body's Flat Pattern {\"type\": \"flat_pattern\", \"body\": \"F3.b0\", \"occurrence\": \"O1\", \"bend_notes\": false, \"flipped\": true} (its developed blank seen square on with its bend lines; occurrence, bend_notes and flipped optional; flipped shows the other side of the body's Seen From) or a model space viewport {\"type\": \"model_space\", \"window\": {\"min\": [0, 0], \"max\": [4000, 3000]}, \"scale\": 0.02, \"frozen_layers\": [\"1A\"]} (a window of the drawing's 2D model space, model mm, drawn at scale without the layers of those handles; give the view no scale of its own; \"hide_frame\": true hides its frame, Show Frame off) or the bodies a display state shows {\"type\": \"display_state\", \"name\": \"Review\"} (worked out each time the view is drawn, without applying the state; it follows the state's renames)",
      "properties": {
        "type": {
          "enum": [
            "design",
            "occurrence",
            "bodies",
            "flat_pattern",
            "model_space",
            "display_state"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "thread_symbols": {
      "description": "Thread Symbols: its threads drawn by the drawing convention, or as their edges show them; off for an isometric or shaded view, on for others when left out",
      "type": "boolean"
    },
    "type": {
      "description": "The view's type (auxiliary: looking along the parent's plane square to a straight edge picked on it, so that a face seen edge on along that edge shows its true shape)",
      "enum": [
        "base",
        "projected",
        "section",
        "detail",
        "auxiliary"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "type"
  ],
  "title": "add_drawing_view",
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

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `add_drawing_view` | `drawing`, `sheet` (0), `type` (`base`, `projected`, `section`, `detail`, `auxiliary`) and the fields of its type ([Views](#views)): a base view's `direction`, `camera`, `subject`, `frame`, `explode`; `parent` of the others; a projected view's `side` and `inherit_breaks`; an auxiliary view's `edge`; a section's `line` or `path` with `cut`, `flip`, `bounded`, `section_type`, `placement` and `hatch` ([Section views](#section-views)); a detail's `center` and `radius` ([Detail views](#detail-views)); `letter`; and for every view `at`, `scale`, `style`, `label`, `center_marks`, `retrieved_dimensions`, `model_annotations`, `thread_symbols` and `on_grid`. Refused on a cut sheet | `drawing`, `sheet`, `view` (its id); undo step `Add view 3 to Drawing1` |

### Exploded views > Exploded views in drawings and export

- **Drawings.** A base view of a drawing (`add_drawing_view`,
  `edit_drawing_view`: `explode`, a view's name; `""` assembled again)
  shows its subject at the explode's places, every step done: each body
  moved by its occurrence's offset, and the trail lines as thin phantom
  lines (ISO 128 type 05, narrow) cut by a detail's circle and breaks as
  the edges are. Its projected, section and detail views show their base
  view's explode (giving one of them `explode` is refused). The explode
  view must be of the drawing's component. Balloons and the parts list
  work on it as on an assembled view. The `drawing` query gives each
  view's `explode` (its base view's). An explode view that is gone draws
  the view assembled, with a warning.

## Drawings in the design

On a cut sheet ([Cut sheets](manufacturing.md#cut-sheets)) the generic
commands work on its parts as on views: `edit_drawing_view` with `place`,
`move` or `rotation` (any other field is refused), `delete_drawing_view`,
`edit_drawing` (its name) and `delete_drawing`; `add_drawing_view` is
refused. `export_drawing` with the cut sheet as `drawing` writes it as
`export_cut_sheet` does, without labels.

## Drawing settings

| Setting | Values | What |
|---|---|---|
| `decimals` | 0 to 6; `null` none | the decimals of every dimension without its own `format.decimals` (that one wins; clearing it takes the drawing's again), and of the retrieved sketch dimensions; without either, as many as a value needs, up to three |
| `text_height` | paper mm, more than 0 and at most 100; `null` none | the letters' height of every annotation without its own `height` (dimensions, leaders, datum labels, frames, finish symbols, balloons, tables, whose cells and rows grow with them; text notes and texts); without either 3.5 mm |
| `standard` | `iso` (the default), `asme` | the dimensioning standard ([below](#the-dimensioning-standard)) |
| `center_pattern` | `continuous`, `dashed`, `chain`, `phantom`; `null` | the pattern of the centre marks and centrelines added by hand whose own is Auto; `null`: long dash dotted ([Centre marks' and centrelines' ends](#centre-marks-and-centrelines-ends-and-pattern)) |
| `center_reach` | paper mm, -100 to 100; `null`: 0 | added to every end of those centre marks and centrelines |
| `letter_gap` | paper mm, 0 to 100; `null`: 1.5 | how far a section's letters stand behind their arrows ([Labels and letters of views](#labels-and-letters-of-views)) |
| `sections_along_line` | bool | new section views are made with `bounded` true when `add_drawing_view` leaves `bounded` out ([Section views](#section-views)) |
| `drag_box` | bool | Show Dimension Drag Box, read by the application: a dimension dragged shows its whole box as well as itself |
| `extension_gap` | paper mm, 0 to 10; `null`: 1 | Extension Line Gap (*Extension Line Gap* in [drawing-annotations.md](drawing-annotations.md)); outside the range refused (`an extension line's gap is 0 to 10 mm`) |
| `decimal_separator` | `point` (the default), `comma` | Decimal Separator ([below](#the-decimal-separator)) |
| `grid`, `snap_grid` | paper mm, 0.1 to 100 (`null`: 5); bool | the sheet's grid and Snap to Grid ([Snap to Grid](#snap-to-grid)) |
| `label_height` | paper mm, 1.8 to 20; `null`: 5 | View Label Height ([Labels and letters of views](#labels-and-letters-of-views)) |
| `paper_units` | a length unit; `null` or `""` none | Paper Units ([below](#paper-units)) |
| `line_widths` | `iso_128` (0.18, 0.35, 0.7 mm; the default), `asme_y14_2` (ASME Y14.2's thin 0.3 and thick 0.6 mm; the standard has no extra-thick width, so MitCad's own 1.2 mm, twice the thick line), `custom` with `thin_width`, `thick_width`, `extra_thick_width` (paper mm, 0.05 to 2, refused in words outside; `null` ISO 128's; kept while another set is chosen) | Line Widths: the widths of every narrow, wide and extra wide line of the drawing; hatching (0.13) and the frame (0.5) keep theirs, and `standard` does not change them. The `drawing` query answers `line_widths`, the three Custom widths and `widths` (the three it draws with). What follows them: *Line Widths* in [drawing-annotations.md](drawing-annotations.md) |
| `length_display`, `fraction_precision` | `decimal` (the default), `fractional_inches`, `feet_inches`; 2, 4, 8, 16, 32 or 64 (`null` and left out: 64; another refused: `a fraction precision is 1/2, 1/4, 1/8, 1/16, 1/32 or 1/64 inch`) | Length Display and Fraction Precision: how every sheet whose units are `in` or `ft` writes lengths (`drawing::Units::for_drawing`; a metric sheet stays decimal); the `drawing` query answers both (`fraction_precision` always a number). What follows them: *Fractional inches* in [drawing-annotations.md](drawing-annotations.md) |
| `alternate_units` | `fractional_inches`, `feet_inches`, `mm`, `cm`, `m`, `in`, `ft`; `null`: off (the default) | Alternate Units: the length of every dimension (linear, aligned, ordinate, radius, diameter, those retrieved from sketches too) written a second time in this unit, `25.4 mm / 1 in`, a fraction at the drawing's Fraction Precision; a dimension's own `format.alternate_units` wins, `off` for none. Not for angles, a Replace Value text, Limits or a thread's designation. How it is written: *A dimension's value* in [drawing-annotations.md](drawing-annotations.md#a-dimensions-value) |
| `dimension_color` | `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`, `gray`; `null` none | New Dimension Color: the `color` a dimension (`linear`, `angle`, `radius`, `diameter`, `ordinate`) added without its own is stored with; dimensions there keep theirs, and every other annotation, a hole callout too, stays Auto. `null`: new dimensions are Auto. *New dimensions' colour* in [drawing-annotations.md](drawing-annotations.md#colours-letters-and-hidden-annotations) |

## Views

**The view types** (`add_drawing_view`'s `type`, with `drawing`, `sheet`
(0) and the fields of its type):

| `type` | Fields when added | What it shows |
|---|---|---|
| `base` | `direction` (`front` (default, from -Y), `back`, `top` (+Z), `bottom`, `left`, `right` (+X), `iso` (front, right, above), `iso_top_left`, `iso_bottom_right`, `iso_bottom_left`; `{"toward_eye", "x_axis"}`; or `{"toward_eye", "up"}`: the application's camera), `subject`, `frame`, `camera`, `explode`, `at` (where its box's middle goes; the sheet's middle, moved right clear of the other views; a view placed for itself is moved on while it overlaps another, then the other way, never out of the sheet's area for views, and stays where it would go, overlapping, when there is no room), `scale` (`"fit"` or left out: the largest ISO 5455 scale at which it takes two fifths of the sheet at most each way) | the subject from that direction ([Base views](#base-views)) |
| `projected` | `parent`, `side` (`right`, `left`, `above`, `below`, or a corner `above_right`, …; from `at` when left out), `at` (where its box's middle goes; beside its parent, moved away from it clear of the other views, never back past it: with no room that way it stays beside its parent, overlapping), `inherit_breaks` | an orthographic view seen from that side of its parent (third angle) or from the opposite one (first angle); at a corner, the view from that corner (an isometric view of a standard one) ([Projected views](#projected-views)) |
| `auxiliary` | `parent`, `edge`, `at`, `flip`, `letter` | the parent looked at square to a straight edge picked on it, along the parent's plane ([Auxiliary views](#auxiliary-views)) |
| `section` | `parent`, `line` (two sheet points on the parent), `flip` (look the other way), `bounded` (false: the whole plane; true: limited to the line), `depth` (a section view's, model millimetres: only what lies within it behind the cut is shown; everything when left out, [Section Depth](#section-depth)), `section_type` (`view`: what lies in the plane and behind it; `cross_section`: only what lies in the plane), `placement` (`removed`; `revolved`: a cross-section turned onto its line on the parent, its `at` not used), `letter` (the next free: A, B, … without I, O, Q), `hatch` (true), `at` (where its box's middle goes; beside its parent on the side it is seen from in third angle, on the other side in first angle, clear of the other views, moved away from its parent only) | the parent's subject cut by the plane through the line and the parent's direction; what lies on the normal's side (left of the line as drawn, `flip`: right) goes and the view looks at the cut along -normal; the line, its arrows and letters are drawn on the parent ([Section views](#section-views)) |
| `detail` | `parent`, `center` (a sheet point on the parent), `radius` (sheet millimetres on the parent, 10), `letter`, `at` (where its centre goes; right of its parent, clear of the other views, moved away from its parent only) | what the parent shows inside the circle, projected in the detail's own style as its parent looks (a detail of a section cut by the section's plane), at twice the parent's scale unless given; the circle and its letter are drawn on the parent ([Detail views](#detail-views)) |

- `thread_symbols` (Thread Symbols): its threads drawn by the drawing
  convention (on) or as their edges show them (off). Left out on
  `add_drawing_view`, a view starts with it off when it is isometric (a
  base view along an isometric direction, a view projected at a corner, a
  detail of one) or shaded (its own style or its parent's), on otherwise;
  this is worked out once, when the view is added, and a later style,
  orientation or parent edit leaves it as it is. `edit_drawing_view`
  sets the view's own, its parent, children and other views keeping
  theirs; refused for a linked view and a cut sheet's part as their other
  view fields are. A design file without the field reads every view with
  it on ([Thread Symbols](drawing-annotations.md)).

### Views > Orient In: a base view's frame

`add_drawing_view` and `edit_drawing_view` take `frame`: `"component"`
or `"assembly"`, a base view's only (another view's is its base view's:
`only a base view is oriented in a frame of its own; …`).

Left out on `add_drawing_view`: `component` for a single occurrence and
for a Flat Pattern given with its `occurrence`, `assembly` for the whole
design, chosen bodies and any other Flat Pattern. `component` with
another subject is refused: "a view is oriented in its component only
when it shows one occurrence: choose the occurrence to show, or orient it
in the assembly". `edit_drawing_view` that changes `subject` away from a
single occurrence sets the frame back to `assembly`. A view without the
field in the design file opens as `assembly` and can be switched; the
file keeps the field only when it is `component`. Switching the frame of
a base view maps its section views' planes and its detail views' circle
centres with it, so that they still cut and enlarge the same place of
the model.

```json
{"cmd": "add_drawing_view", "drawing": "D1", "type": "base", "subject": {"type": "occurrence", "occurrence": "O2"}, "direction": "right"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1, "frame": "assembly"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1, "camera": {"toward_eye": [1, -1, 1], "up": [0, 0, 1]}}
```

Code: `core/model/src/drawing/def.rs` (`ViewFrame`, `DrawingSheet::frame`),
`core/model-api/src/drawings.rs` (`frame_back`, `camera_direction`,
`evaluate_views`, `box_fitting_scale`). Tests:
`core/model-tests/drawing-views/src/model_follow_tests.rs`
(`a_moved_occurrence_takes_the_drawings_views_dimensions_and_balloons_along`:
the turned, moved and re-placed occurrence),
`core/model-tests/drawing-views/src/view_frame_tests.rs`.

### Views > Auxiliary views

- `add_drawing_view` with `"type": "auxiliary"`, `parent` (a base,
  projected, section, detail or auxiliary view) and `edge`: a model edge
  as `drawing_pick` answers it (`{"body", "edge"}`, with `occurrence`), or
  a sheet point `[x, y]` where the parent's straight edge nearest it is
  found (`want: line`). It must be a whole straight edge the parent draws
  as a line of some length: an edge seen as a point, a curved edge, a
  point of an edge or a face is refused with "an auxiliary view is taken
  square to a straight edge of its parent: what was picked is no straight
  line there". `edge` on another type is refused. A parent that is a Flat
  Pattern view, or a detail of one, is refused with the drawing's own
  refusal, "a Flat Pattern view has no projected, auxiliary or section
  views", before the `edge` is looked for on the parent (the ViewType
  Auxiliary arm of `add_view_command`, `core/model-api/src/drawings.rs`).

```json
{"cmd": "add_drawing_view", "drawing": "D1", "type": "auxiliary", "parent": 1,
 "edge": {"body": "F2.b0", "edge": "E{...}"}, "at": [150, 190]}
{"cmd": "add_drawing_view", "drawing": "D1", "type": "auxiliary", "parent": 1,
 "edge": [112, 158], "at": [160, 200]}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "letter": "K", "flip": true}
```

Tests: `core/model-tests/drawing-views/src/auxiliary_view_5184_tests.rs`
(a block with a 30° chamfer: the auxiliary view on its edge in the front
view shows the face at its true width and length, a dimension measures
the slope's true length; a secondary auxiliary view shows a face oblique
to every standard view in its true shape; an edge seen as a point, a
circle and a point of an edge refused; the drag along the projection
line, the parent's move and turn; the letter sequence, its letter and
arrow moved; saved, reopened and exported to PDF, SVG and DXF; local
sections, projected and detail views on it, a Flat Pattern view refusing
it) and `a_flat_pattern_view_has_no_views_projected_or_cut_from_it`
(`flat_flip_views_4967_tests.rs`: projected, section and auxiliary views
of a Flat Pattern view and of its detail, each with that refusal, and
nothing added).

### Views > Breaks

- `add_drawing_view` takes `inherit_breaks` (on when left out for a view
  that can take them; `true` for another view is refused: *only a
  projected view in line with its parent beside, above or below it takes
  its parent's breaks*). The setting is made before the view is placed,
  so it is placed as short as its parent.

### Views > Out-of-date views

- `add_drawing_view` with the whole design (`subject` left out or
  `design`) records the component's scope; with a list of bodies,
  `chosen`. `add_drawing` with a `layout` of the bodies shown records the
  whole design's; with `bodies` or `per_body`, `chosen`. Views of a
  design file without `subject` are pinned when it opens with the whole
  component's scope.

## Flat Pattern views

A base view of a drawing can show a sheet-metal body's Flat Pattern, so
that the flat blank is dimensioned on a drawing sheet: `add_drawing_view`
(and `edit_drawing_view`) with `"subject": {"type": "flat_pattern",
"body": "F3.b0"}`, with the body's `occurrence` (a path from the drawing's
component, as a chosen body's; left out: wherever the design places it),
`"bend_notes": false` to leave its bend notes out (on when left out, not
written then) and `"flipped": true` to show the other side (below). The
blank is the body's Flat Pattern with its own settings (fixed panel, x
axis, Seen From side; a new item's when the body has none), as the cut
sheet's Flat Pattern parts and the DXF take it
(`Document::developed_flat_pattern`).

- **Its direction is the pattern's.** The view looks square onto the
  developed solid along the pattern's frame where the body is placed:
  the view's x is the frame's x and its y the frame's y (the direction to
  the eye their cross product), so that it is the flat picture the cut
  sheet and the DXF draw, mirrored when the pattern is seen from the
  back. With an `occurrence` the view is oriented in the body's own
  component ([`frame`](#orient-in-a-base-views-frame) `component` when
  left out): its coordinates are that component's, so that `flipped`,
  another Seen From and a moved or turned occurrence leave the blank where
  the component's own drawing would have it. With `frame` `assembly`, as a
  design file's views without the field, they are the drawing's
  component's, and the blank shifts on the sheet as the occurrence moves.
  Whatever `direction` `add_drawing_view` is given is replaced by it
  (it is written as a given `{"toward_eye", "x_axis"}`); whenever the
  sheet is drawn it follows the pattern (a moved body, another fixed
  panel or side), and the `drawing` query's `direction` is the one it is
  drawn with. `edit_drawing_view` with a `direction` for it is refused
  (`a Flat Pattern view looks square onto its blank: its orientation
  follows the Flat Pattern`); its `scale`, `rotation`, `label`, breaks,
  style and line styles work as on any base view.

- **No projected, auxiliary or section views** come from it (a flat
  blank's side views add little): `add_drawing_view` of one is refused
  (`view 2: a Flat Pattern view has no projected, auxiliary or section
  views`; for a detail of one too). Details of it are drawn as of any
  view, with its bend lines and the notes inside their circle; they are
  all that share its coordinates.

The application places one with Flat Pattern View on the drawing and
Create Drawing of Flat Pattern from the model (app/COMMANDS.md), each the
same `add_drawing_view`.

### Flat Pattern views > Flip: the other side of the blank

```json
{"cmd": "add_drawing_view", "drawing": "D1", "type": "base",
 "subject": {"type": "flat_pattern", "body": "F3.b0", "flipped": true},
 "at": [300, 150], "scale": "1:1"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "flipped": false}
```

### Section views > The cutting line

`add_drawing_view` with `"type": "section"` takes `line` (two sheet points
on the parent) or `path` (three sheet points or more on the parent) with
`cut`; giving both `line` and `path` is refused.

### Section views > A section limited to its line

A section cuts the whole plane through its line unless it is limited to
it: what lies on the normal's side goes across the whole part, however
short the line drawn on the parent, and its mark runs across the whole
parent view. `bounded` (`add_drawing_view`; when left out, the drawing's
`sections_along_line`, [Drawing settings](#drawing-settings), off unless
set) limits it to its line: only what lies on the normal's side **and**
within the line's stretch goes (the prism of that stretch of the plane
along the normal, as deep as the part), and only that stretch of the plane
is cut and hatched; the rest of the part stays whole and is drawn as seen.
A flange cut along a radius from beyond its rim to near its middle shows
the upper profile hatched and the lower half seen from outside, its holes
hidden. The mark on the parent runs along the line as drawn. With a path,
`bounded` limits the first leg to its start and the last to its end, else
they run on across the parent; between its bends an angled section cuts as
one of the whole plane does.

### Section views > Cross-sections

- `add_drawing_view` with `"type": "section"` takes `section_type`
  (`"view"`, the default, or `"cross_section"`) and `placement`
  (`"removed"`, the default, or `"revolved"`). A revolved section is a
  cross-section: `placement: "revolved"` alone makes one, and
  `"section_type": "view"` with it is refused (`only a cross-section is
  revolved onto its line`). A revolved section needs its line on a parent
  the parent sees edge on, and ignores `at`.

- A removed cross-section may have a `path` of more than one leg:
  `add_drawing_view` with `"section_type": "cross_section"` and a `path`
  makes one, and `edit_drawing_view` with `"section_type":
  "cross_section"` makes a section view along such a line one (one undo
  step). A revolved cross-section is turned about its line, which is
  straight: `"placement": "revolved"` with a `path` is refused when added
  or edited (`a revolved cross-section is cut along a straight line, not
  one of more than one leg`), and the view stays as it was.

## Section hatching per body

**What a sheet draws by itself.** Each cut face of a section (and of its
details and broken views, also a section limited to its line, and a local
section's) knows its body. Every body cut in a hatched view of the sheet
gets one pattern for all the sheet's views: in the order the sheet shows
the bodies, the first of 45° at 2.5 mm, 135° at 2.5 mm, 45° at 4 mm,
135° at 4 mm, 45° at 1.5 mm, 135° at 1.5 mm (paper mm between the lines)
that no body whose cut faces come within 0.5 mm of its own on the sheet
has. A body that touches none keeps the plain 45° at 2.5 mm. A view's
**Hatching** switch (`hatch` of `add_drawing_view` and
`edit_drawing_view`, on unless given) turns all of its hatching off; a
view without hatching does not count for which bodies touch.
`export_drawing` without a stored drawing hatches its section the same
way.

### How views are projected > Projected once, inside the command

A view added or edited is projected at the scale it keeps inside its
command: `add_drawing_view`, `edit_drawing_view` (all but a move or a
label's move) and `edit_drawing_sheet` (when its projection method turns
views) work their sheet out before they keep it, so the `drawing` query
after them takes every view from the cache, and the work is the command's
job in the application (its progress after 400 ms, its Cancel). A base
view's scale that fits the sheet (`"fit"`, left out, or `"parent"` on a
base view) comes from the boxes of its bodies seen along it, not from a
projection: the view is projected once, at that scale (only a kernel
without bodies' boxes projects it first to measure it). In a job the
kernel's projection is given up on a Cancel (OCCT's hidden-line removal
looks at no progress, `core/ffi-kernel/src/kernel/abandon.rs`) and the command is
refused (`the computation was canceled`), the drawing as it was; the
kernel's time limit (300 s, `MITCAD_KERNEL_TIME_LIMIT`) gives a projection
up too, and the view is then not drawn (its `error`). For tests the job's
delay (`RecomputeMonitor::set_test_delay`; the application's
`MITCAD_TEST_RECOMPUTE_DELAY_MS=add_drawing_view=3000`) holds each
projection that long, ending early on a cancel.

### Lines of a view > Hidden edges in isometric views

An isometric view's Hidden Edges is its own, never its parent's, and it
starts off:

- `add_drawing_view` and `edit_drawing_view` with a `style` whose
  `hidden_lines` is true on an isometric view mark the view
  (`isometric_hidden_lines: true` in the design file, written only then);
  only a marked isometric view draws hidden edges. The `drawing` query's
  `style` of an unmarked isometric view has `hidden_lines` off.

Code: `core/model/src/drawing/def.rs` (`DrawingSheet::style`,
`DrawingSheet::isometric`, `DrawingSheet::mark_isometric_hidden_lines`,
`no_hidden_lines`, `DrawingView::isometric_hidden_lines`),
`core/model-api/src/drawings.rs` (`add_drawing_view`,
`edit_drawing_view`), `core/model-api/src/drawing.rs` (a layout's views),
`app/drawings/DrawingWorkspace.cpp` (`noHiddenLinesReason`). Tests:
`mitcad-model-tests-drawing` (`isometric_hidden_4116_tests`: a hollow
box's isometric view with Hidden Edges on draws the cavity's edges with
the hidden pen and none when off; a section view none whatever its style;
a corner view of a parent with Hidden Edges on and a laid out isometric
view start off; an isometric view of a file without the mark is read off,
drawn without hidden edges and saved so) and
the UI test `ui-drawing-isometric-hidden-edges` (the switch enabled for an
isometric view and drawing the hidden pen, disabled for a section view, in
the Docked and the Floating layout).

## The model's items in drawing views

**A view's `model_annotations`** (`add_drawing_view`, `edit_drawing_view`;
off when left out; the `drawing` query's views and the file list it,
left out when off): the model's shown annotations whose plane the view
sees square on, each laid out by the drawing's engine (the same as the
drawing's own annotations: its paper text height, its defaults, the
drawing's decimals where the annotation has none) with the model's value,
format, tolerance, letter, frame and words, worked out whenever the sheet
is drawn, so they follow the model:

- a length (`distance`, `offset`, `axis_distance`, `center_distance`) a
  linear dimension between its measured ends, horizontal or vertical
  where they lie level or plumb in the view, else aligned; a radius and a
  diameter of their circle (end on, or from the side for a diameter on a
  leader); an angle between its rays;

- a note, a material or process note and a hole callout a note on a
  leader to the arrow's point with the model's lines; a datum label a
  datum label of its letter; a feature control frame a frame (one that
  stands under a dimension on a leader to that dimension's first point);

- a hole callout (and a frame under it) where the view sees its hole end
  on, whatever its own plane.

### Snap to Grid > New views on the grid

`add_drawing_view` takes `on_grid` (a boolean; false when left out): with
`true` the place it works out for the new view snaps to the drawing's grid
while its Snap to Grid is on, an aligned view's along its parent only (its
other coordinate in line with the parent); a revolved cross-section stays
on its line. `add_linked_drawing_view` takes `on_grid` the same way: the
linked view's place on the sheet's grid.

### Snap to Grid > Labels and letters moved

Code: `core/model-drawing/src/grid.rs` (the grid's arithmetic and the
snaps), `annotate::placing_point`, `core/model-api/src/drawing_spacing.rs`
(`drawing_snap`, `snap_point`, `snap_new`), `core/model-api/src/drawings.rs`
(`edit_drawing`, `add_drawing_view`'s `on_grid`, `edit_drawing_view`'s
letters, `label_move`, `label_offset`, the sheet's `label_at` and
`letter_at`), `mitcad_model_drawing::compose` (`PlacedView::label_group`,
`PlacedView::label_at`, `detail_letter_at`, `detail_letter_box`,
`DetailMark::letter_offset`). Tests:
`core/model-tests/drawing-views/src/grid_snap_tests.rs` (the mock kernel:
the grid and the switch kept, refused out of range, saved and read back,
undone; a view dragged lands its place on a 5 mm point, free and off as
dragged; a projected view snaps along its parent only and stays in line;
a new view placed `on_grid` takes a grid point, its projected view along
it; a dimension's line and text, and a note's text, land on the view's
grid (through its place, not the sheet's origin) and stay on it when the
view is dragged onto the sheet's grid; a text on the sheet snaps to the
sheet's grid), `core/model-tests/drawing-views/src/grid_picks_tests.rs`
(points, labels, letters, Line, Arc, Break and Detail View),
`core/model-tests/drawing-views/src/silhouette_tests.rs` (a section's and
a detail's labels dragged, moved with their views, put back and kept in
the file), the unit tests of `grid.rs`; the Linux UI test
`tools/ui-drawing-snap-grid-test.sh`.

## Previews of views being placed

The `drawing_view_preview` query answers the view an
`add_drawing_view` command would add, worked out and placed exactly as the
command does it (the same code: its subject, direction or camera, frame,
explode, style, scale with `"fit"`, a projected view's side from `at`, a
section's plane, a detail's circle, an auxiliary view's edge, `on_grid`
and the alignment with its parent), without keeping anything: no view, no
undo step. The application draws it under the pointer while a view tool
places a view.

```json
{"query": "drawing_view_preview",
 "command": {"cmd": "add_drawing_view", "drawing": "D1", "type": "projected", "parent": 1,
             "at": [200, 120], "on_grid": true},
 "pixel": 0.25, "limit": 20000, "cached": false}
```

- `command`: the `add_drawing_view` command, with `at`; refused for any
  other command (`drawing_view_preview previews an add_drawing_view`) and
  as the command itself is refused (a cut sheet, a linked view's parent,
  nothing of the design shown, …).

**Moved without asking again.** For another `at` with the same key (the
command's other fields; for a projected view the same `side`, for an
auxiliary view the same side of its edge) the view lands at
`at + offset`, on the grid of step `grid` through the sheet's origin when
the answer has one, then on the line through `place` along `along`
(`motion: along`) or at `place` (`fixed`): where `add_drawing_view` puts
it, with the same `lines` about its place. The projection's cache key has
no place in it, so asking again at another point, and the command after
the preview, project nothing again (the projections say `cached`).
Nothing of the sheet is shaded for a preview: shading is no part of a
projection's key.

Code: `core/model-api/src/drawing_view_preview.rs` (`view_preview_json`,
`preview_lines`), `core/model-api/src/drawings.rs` (`define_added_view`,
which `add_drawing_view` uses too; `preview_added_view`, `AddedMotion`).
Tests: `model-tests/drawing-views` `view_preview_5931_tests.rs` (a base
view at 1:2 along another direction and one fitted, a projected view
above its parent, a section at 2:1, a detail at 3:1, an auxiliary view:
each where and as large as the command then places it; moved from one
answer to another point on the grid, where the command places it, with
nothing projected again; the cache-only answer, the limit, the
refusals).

## A point sliding along a line

The application asks it for a section's line on the sheet's grid, near no
point of its parent: an end turned onto a multiple of 45 degrees from the
corner before it (`slide` the line's direction), an offset section's end
along its leg and a leg's middle across the leg; a point of the line that is
not turned asks without `slide`. `add_drawing_view` and `edit_drawing_view`
take the section's `line` or `path` exactly as given.

## The scale that fits the sheet

**A base view** (`add_drawing_view`, `edit_drawing_view`): the largest at
which the box of what it draws takes at most two fifths of the sheet's area
for views each way; when none does, the largest at which it fits in that
area. The box is of the bodies the view shows, without those it alone hides,
at their places in its explode view and in the frame it is oriented in. A
body without a size (empty, or unbounded) counts for nothing. A view that
draws nothing keeps the scale it has. The lines of an unbounded body that
have no end are not drawn, in any view.

## Section Depth

| `depth` | Set by | What it does |
|---|---|---|
| model millimetres | `add_drawing_view` (`section`) | the new section view shows what lies within it behind the cut |
| model millimetres | `edit_drawing_view` | sets it; one undo step, `Edit view 3 of Drawing1` |
| `{"leg": k, "to": [x, y]}` | `edit_drawing_view` | as far as the sheet point on the parent lies behind the plane of the cutting line's leg `k` (0 the first, and a straight line's only one): the depth line dragged |
| `null` | `edit_drawing_view` | removes it |

## Views at the sheet's scale

The sheet's scale is its first base view's (on a sheet without one, its
first view's that is not a linked drawing's): what the title block's
`{scale}` gives (`DrawingSheet::title_scale_view`). A view can follow it:

```json
{"cmd": "add_drawing_view", "drawing": "D1", "sheet": 0, "type": "base", "direction": "top", "at": [300, 200], "scale": "sheet"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "scale": "sheet"}
```

- **Without `scale`** `add_drawing_view` works as before: a base view fits
  the sheet, but the first one of a sheet with a scale of its own takes that
  (below). The application's tools send `"sheet"` on a sheet that has a
  base view or a scale of its own.

## One step of an explode view

A base view with an explode view shows every step done. `explode_step` of
`add_drawing_view` and `edit_drawing_view` shows one of its steps alone, as
the design is put together:

```json
{"cmd": "add_drawing_view", "drawing": "D1", "type": "base", "direction": "iso",
 "explode": "Explode1", "explode_step": 1}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1, "explode_step": 0}
```

- **The number.** Things are put in place in the opposite order to the
  explode view: 1 is its last step, and an explode view of `n` steps has the
  numbers 1 to `n`. Left out, every step is done, as before; in
  `edit_drawing_view` 0 shows every step again. A number the view has no
  step for, and one without an explode view, are refused in words. Another
  `explode` shows every step done unless `explode_step` is given with it.

- **What it shows.** What is in place before the step at its place, and
  what the step moves where the step leaves it. A component moved in
  several steps appears at the first number that moves it and is in its
  place after the last; until then it stays where its remaining steps have
  it. What comes later is left out. A turn is shown as the explode view
  shows it.

- **How it looks.** Unless `style` is given the view is shaded with its
  edges, also when `edit_drawing_view` turns a step on. What the step adds is in its display color with wide edges, what
  is in place in light shades with thin edges, so that they are told apart
  in black and white too. A line whose width was chosen in the view keeps
  it. The step's trail lines end in an arrowhead at the place the part goes
  to.

- **What follows it.** Its projected, section and detail views show the
  same step; giving one of them `explode_step` is refused.

- **The step is kept, not its number.** The view keeps the step's identity
  (`explode_step_id` in the `drawing` query, `id` in `explode_views`): a
  step added, moved or removed elsewhere changes the view's number, not
  what it shows. Once its step is removed, the view shows the design
  assembled and says so in its `warnings`.

### Drawing annotations' commands and queries > `drawing_snap`

| Query | Fields | Result |
|---|---|---|
| `drawing_snap` | `command`: an `add_drawing_annotation` with its `at`, an `edit_drawing_annotation` with its `move`, an `add_drawing_view` with its `at` or an `edit_drawing_view` with its `move` or its `arrow_move` ([Snap to Grid for views and arrows](#snap-to-grid-for-views-and-arrows)); or `point`: `{"drawing", "at": [x, y], "view"?: id, "along"?: "x" \| "y", "slide"?: [dx, dy]}` ([A point sliding along a line](drawing-views.md#a-point-sliding-along-a-line)); `free` (false): placed as given, only the result's description | `at` (a new one) or `move` (a drag): the snapped place, or the one given; `snapped`; what that place gives (below) |

## Drawing settings that annotations follow

Settings of a drawing and of its views that decide how annotations and
lines are written and drawn. The commands that set them,
`edit_drawing`, `add_drawing_view` and `edit_drawing_view`, are described
in [Drawing views](drawing-views.md); the [`drawing`](#drawing) query
answers each setting under its name.

**Architectural scales.** A view's `scale` (`add_drawing_view`,
`edit_drawing_view`, and `export_drawing`'s) takes `a" = b'`: `a` inches
on the sheet for `b` feet of the model, `a` a whole number, decimal,
fraction or mixed number (`3/4" = 1'`, `1 1/2" = 1'-0"`, `1-1/2" = 1'`,
`1" = 10'`), as the ratio `a / 12 b` (`3/4" = 1'` is 1:16, `5/8" = 1'`
1:19.2; `drawing::parse_architectural_scale`,
`drawing::ARCHITECTURAL_SCALES` the eleven offered). A view's scale given
so keeps its notation (`scale_notation` in the file, written `5/8" =
1'-0"`, the inches in lowest terms): the view's `scale_text` and
`automatic_scale` (a projected view or section after it), a detail's label
and the title block's SCALE (the simple one and a template's field) and the
sheet's `scale` write it, not `1:19.2`. Any other scale given after it (a
ratio, `parent`, `fit`) clears it; a notation that does not read as the
view's scale is not written. A linked view keeps the notation the same way
(`LinkedView::scale_notation` in the file): its `scale_text` writes it, as
do a detail's label drawn with it; at its own drawing's scale it writes
that view's notation, if any (`DrawingView::scale_notation`,
`DrawingSheet::scale_text`).

**Thread Symbols.** A view's flag `thread_symbols`
(`DrawingView::thread_symbols`, on when left out of the design file and
written only where it is off): on, the view draws its threads by ISO 6410
(`convention::with_threads_noted` in `evaluate_views`); off, the
convention is not applied, so the view keeps the kernel's lines: a
cosmetic thread's bore or shaft with its own outline, a modelled thread's
projected geometry. A cross-section and a Flat Pattern's blank never take
the convention. The threads' data (the `threads` query, dimensions and
Hole Callout on a thread, hole tables) does not depend on it, and no
warning of a thread whose face does not fit it comes from a view with the
flag off. `add_drawing_view` takes `thread_symbols` (bool); left out, a
new view starts with it off when it is isometric
(`DrawingSheet::isometric`: a base view along an isometric direction, a
view projected at a corner, a detail of one) or shaded
(`DrawingSheet::style`, its own or its parent's), on otherwise
(`DrawingSheet::thread_symbols_at_start`); it is worked out once, when the
view is added: a later style, orientation or parent edit leaves it as it
is. `edit_drawing_view` takes `thread_symbols` (bool): the view's own, its
parent, children and other views keep theirs; one undo step as any view
edit; refused for a linked view and a cut sheet's part as their other view
fields are. The `drawing` query lists each view's `thread_symbols`, and
for a drawn view `threaded`: whether it sees a thread its symbols draw
(one of its bodies' threads, not in a cross-section or a Flat Pattern's
blank), on or off; the view's panel offers the setting only then. An
export without a drawing (`export_drawing` with `options`) lays its views
out with it on. File › Print and the PDF, SVG, DXF and DWG exports draw
each view as the sheet does (`draw_sheet`). A cosmetic thread on a face
that does not fit it draws no thread and warns with both diameters ([A
thread whose face does not fit it, in a drawing
view](holes-machine-elements.md#a-thread-whose-face-does-not-fit-it)).

```json
{"cmd": "add_drawing_view", "drawing": "D1", "type": "base", "direction": "iso", "at": [330, 220],
 "thread_symbols": true}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 4, "thread_symbols": false}
```

Code: `DrawingView::thread_symbols`, `DrawingSheet::thread_symbols_at_start`
(`core/model/src/drawing/def.rs`); `AddViewCommand`, `EditViewCommand`,
`add_view_command`, `edit_view_command`, `view_json`, `evaluate_views`
(`core/model-api/src/drawings.rs`). Tests:
`core/model-tests/drawing-views/src/thread_symbols_4690_tests.rs` (a
shaft's cosmetic and modelled thread; the unshaded front, an isometric
base view, a corner projected view, a shaded front, a view projected to
the right and a detail on one sheet: their starting choices, each turned
on and off alone with undo and redo, kept through style and orientation
edits, saved and opened again, a file without the flag drawing with it on,
a dimension on the thread with the symbols off, the SVG export).

## Snap to Grid for views and arrows

[`drawing_snap`](#drawing_snap) answers two more commands, so that the
application shows where a click or a drag lands before it runs the
command:

- **A new view's placing click**: an `add_drawing_view` with its `at`
  (Base View, Flat Pattern View, a projected, an auxiliary, a section or
  a detail view). The view is worked out exactly as the command works it
  out (the same function, `define_added_view`, which the
  `drawing_view_preview` query shares), with `on_grid` unless `free`,
  and nothing is stored. Answer: `place` (the view's place: on the
  sheet's grid while the drawing's Snap to Grid is on, an aligned view's
  along its parent only, in line with it), `box` (`[[x0, y0], [x1, y1]]`,
  its box on the sheet as the drawing's `box` then has it), `at` (the
  box's middle), `snapped` (whether the grid took part; false while Snap
  to Grid is off, with `free` and for a revolved cross-section, which
  stays on its line) and, when snapped, `grid` (the step, mm). The
  command with the same fields and `"on_grid": true` stores the view at
  that `place` with that `box`. The view is projected as the command
  projects it; the projection is kept in the drawing's projection cache,
  so the click's command reuses it. A command without `at` is refused
  (*drawing_snap snaps a placing click: the command has no `at`*), and so
  is anything the command itself refuses.

### Cut sheets > Cut sheet parts

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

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

## 2D drafting: details of a model space view

`add_drawing_view` with `type` `detail` takes a model space viewport, or a
detail of one, as its `parent`:

```json
{"cmd": "add_drawing_view", "drawing": "D1", "sheet": 0, "type": "detail",
 "parent": 1, "center": [150, 225], "radius": 10, "at": [300, 150]}
```

- It is a detail view as one of a design's view is: its `center` and
  `radius` are on the parent (sheet millimetres), its scale twice its
  parent's unless given, its `letter` the next free, its label
  `DETAIL A (1:1)`, the circle and the letter drawn on the parent. Moved,
  scaled, lettered, hidden and deleted by the same commands.

- It shows the drawing's model space inside the circle, cut to the circle,
  and follows it. It keeps no window and no frozen layers of its own: both
  come from the viewport it is made from, whose `drafting_viewport_layers`
  hold in it too. `drafting_edit_viewport` and `drafting_viewport_layers`
  refuse the detail itself.

- When the viewport's window or scale, or the drawing's unit, changes, the
  circle moves and grows with what it is round, so the detail goes on
  enlarging the same place of the model space. When the viewport is turned,
  the circle turns with it and the detail's drafting too (`rotation` in its
  `drafting_view` answer); the detail itself takes no `rotation`.

- Moved to another sheet (`move_drawing_views`), it goes on showing and
  following the same place. The viewport's sheet keeps the circle and the
  letter with the detail's sheet named beside it, in `drafting_export_dxf`'s
  layouts too.

- `projected`, `auxiliary` and `section` views of a model space viewport or
  of its detail are refused, and nothing is added: "A view of the drafting
  cannot be the parent of this view: use Plot to Sheet for another area or
  scale."

- The `drawing` query gives such a detail `"model_space": true`, and its
  `box` is its circle's. `drafting_view` with its `view` answers as for a
  viewport, `viewport` with a `circle` as well: `center` and `radius` in
  the drawing's unit, inside `window`.

- PDF and SVG files and prints cut it to the circle, and so does
  `export_drawing` to DXF or DWG, whose lines end at the circle.

- `drafting_export_dxf` writes it as a paper space `VIEWPORT` clipped by a
  `CIRCLE` (flag bit 65536, group 340), turned as the viewport it is made
  from (DXF 51), both on the layer `Defpoints`,
  which is not plotted (added to the file, not to the drawing), with the
  parent's circle and letter and the detail's label as a `CIRCLE` and
  `TEXT`s. The drafting's DWG writer writes the same entities. The drawing
  itself gets no `VIEWPORT` for it.

- A clipped `VIEWPORT` of a file that is read becomes a model space
  viewport of its whole window, not a detail: a detail written to a layout
  and read back shows the square round its circle.
