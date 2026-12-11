{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "edit_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/edit_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/edit_drawing_view.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/edit_drawing_view.json)

## Native command JSON Schema

Changes a view; what is given changes. On a cut sheet a part is moved and turned only (place, move, rotation); a view of a linked design's drawing is moved, scaled and hidden only (place, move, scale, hidden). Its reference: model\_reference \{"command": "edit\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` add_break ` | ` object ` | No | A break: two sheet points whose coordinates along direction bound the band taken out |  |
| ` add_local_section ` | ` object ` | No | A local section of a base or projected view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched |  |
| ` aligned ` | ` boolean ` | No | Kept in line with its parent |  |
| ` arrow_move ` | ` object ` | No | A section's arrow moved along its end leg by \`by\` (sheet mm, away from the view positive), its letter following; the cut stays. End 0 the one at the line's start, 1 at its end; an arrow comes no nearer than the cut's end |  |
| ` arrow_reset ` | ` integer ` | No | A section's arrow put back to its place: 0 the one at the line's start, 1 at its end | enum: ` [0, 1] ` |
| ` bend_notes ` | ` boolean ` | No | A Flat Pattern view's bend notes (direction, angle and inside radius beside each bend line) on or off |  |
| ` bounded ` | ` boolean ` | No | A section limited to its line, or of the whole plane (one with its line on a parent) |  |
| ` breaks ` | ` array ` of (` object `) | No | The breaks, all of them (an empty list removes them) |  |
| ` camera ` | ` object ` | No | A base view seen as the 3D view's camera sees it: toward the eye and up in the design's coordinates, turned into the view's frame (instead of direction) |  |
| ` center ` | ` array ` of (` number `) | No | A detail's circle: its centre: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center_marks ` | ` boolean ` | No | Centre marks and centre lines worked out from the model |  |
| ` cut ` | ` string ` | No | What path makes (the section's own kind when left out, else offset) | enum: ` ["offset", "angled"] ` |
| ` direction ` | ` string \| object ` | No | A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso\_top\_left, iso\_bottom\_right, iso\_bottom\_left), \{"toward\_eye": \[x, y, z\], "x\_axis": \[x, y, z\]\} or \{"toward\_eye", "up"\} (a camera's); the front when left out |  |
| ` edit_local_section ` | ` object ` | No | A local section changed in place, by its index among the view's: its boundary drawn again (boundary with shape, sketch\_at or sketch; its depth and pick kept), only its boundary's shape, its depth value, or its depth pick (null: back to the depth value) |  |
| ` explode ` | ` string ` | No | A base view's explode view by name; "" shows the design assembled |  |
| ` flip ` | ` boolean ` | No | A section seen the other way | default: ` false ` |
| ` frame ` | ` string ` | No | What a base view is oriented in: component (the shown occurrence's own origin and axes, so it keeps its orientation when the occurrence moves or turns; only for an occurrence subject) or assembly (the drawing's component's); the default is component for an occurrence subject and assembly otherwise. Its direction's axes are this frame's | enum: ` ["component", "assembly"] ` |
| ` hatch ` | ` boolean ` | No | A section's cut faces hatched |  |
| ` hidden ` | ` boolean ` | No | Hidden on the sheet (kept with its annotations and links, not drawn, exported or printed), or shown again |  |
| ` label ` | ` string ` | No | Its label; "" for the default |  |
| ` label_move ` | ` array ` of (` number `) | No | Its label moved by this on the sheet (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` label_offset ` | ` array ` of (` number `) | No | Where its label goes from under the middle of its box, sheet mm; \[0, 0\] puts it back: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` letter ` | ` string ` | No | A section's or a detail's letter |  |
| ` letter_move ` | ` object ` | No | A section's letter on its parent's cutting line moved on the sheet by \`by\` (mm): end 0 the one at the line's start, 1 at its end; the other letter stays |  |
| ` letter_reset ` | ` integer ` | No | A section's letter put back behind its arrow: 0 the one at the line's start, 1 at its end | enum: ` [0, 1] ` |
| ` line ` | ` array ` of (` array ` of (` number `)) | No | A section's cutting line drawn again on its parent: two sheet points \[\[x, y\], \[x, y\]\]; the section is then straight and keeps looking the way it looked | minItems: ` 2 `; maxItems: ` 2 ` |
| ` local_section_depth ` | ` object ` | No | A local section's new depth (model mm), by its index among the view's; a depth pick it had is dropped |  |
| ` local_sections ` | ` array ` of (` object `) | No | A base or projected view's local sections, all of them (an empty list removes them) |  |
| ` model_annotations ` | ` boolean ` | No | The model's annotations it sees square on |  |
| ` move ` | ` array ` of (` number `) | No | Moved by this (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` path ` | ` array ` of (` array ` of (` number `)) | No | A section's cutting line of more than one leg on its parent, in place of line: its corners, sheet points \[\[x, y\], \[x, y\], ...\]; an offset section's are squared into legs along the line and jogs across it, an angled section's are three (start, bend, end) | minItems: ` 3 ` |
| ` place ` | ` array ` of (` number `) | No | Its anchor's new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` placement ` | ` string ` | No | A cross-section removed (a view of its own beside its parent) or revolved onto its line on the parent (one with its line on a parent; makes it a cross-section when section\_type is left out) | enum: ` ["removed", "revolved"] ` |
| ` radius ` | ` number ` | No | A detail's circle: its radius on the sheet, mm |  |
| ` remove_local_section ` | ` integer ` | No | A local section taken out, by its index among the view's | minimum: ` 0 ` |
| ` retrieved_dimensions ` | ` boolean ` | No | The sketch dimensions it sees square on |  |
| ` rotation ` | ` number ` | No | How far it is turned on the sheet, degrees counter-clockwise |  |
| ` scale ` | ` string \| number ` | No | "1:2", "2:1" or a positive number; "parent" for its parent's; "fit" for one that fits the sheet (a base view's) |  |
| ` section_type ` | ` string ` | No | A section view or a cross-section (only what lies in the plane); a section view is removed | enum: ` ["view", "cross_section"] ` |
| ` side ` | ` string ` | No | A projected view's side of its parent | enum: ` ["right", "left", "above", "below", "above_right", "above_left", "below_right", "below_left"] ` |
| ` style ` | ` object ` | No | How the view is drawn |  |
| ` subject ` | ` object ` | No | What a base view shows: \{"type": "design"\} (the bodies shown now), \{"type": "occurrence", "occurrence": "O1/O4"\} or \{"type": "bodies", "bodies": \[\{"body": "F2.b0", "occurrence": "O1"\}\]\} or a sheet-metal body's Flat Pattern \{"type": "flat\_pattern", "body": "F3.b0", "occurrence": "O1", "bend\_notes": false\} (its developed blank seen square on with its bend lines; occurrence and bend\_notes optional) |  |
| ` warn_out_of_date ` | ` boolean ` | No | Warn When View Is Out of Date, of a base view placed with the whole component (others are refused): false keeps it off the sheet's marks and warnings; the drawing query still reports it |  |


### Structure: ` add_break `

- ` direction ` — ` string ` (required in this object): enum: ` ["horizontal", "vertical"] `
- ` from ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` gap ` — ` number `: Paper left between the sides, mm (6)
- ` to ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` add_local_section `

- ` boundary ` — ` array ` of (` array ` of (` number `)): The boundary's corners as sheet points (mm), the last not repeated, its sides not crossing; none with sketch\_at; minItems: ` 3 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
- ` depth ` — ` number ` (required in this object): Model mm from the front of what the view shows; exclusiveMinimum: ` 0 `
- ` depth_from ` — ` object `: The depth picked on another view of the sheet that comes from the same base view and looks square across this one: the cut goes through the picked edge across the view, edge point, hole center or axis, square to this view's direction, and follows model changes; depth is used when the pick is lost
    - ` at ` — ` array ` of (` number `): In place of pick: a sheet point on that view where the nearest pick is found; minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` pick ` — ` object `: A pick of model topology seen in that view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center\}, as the drawing\_pick query answers)
    - ` view ` — ` integer ` (required in this object): The view the depth is picked on; minimum: ` 1 `
- ` shape ` — ` string `: How the boundary runs between its corners: straight (the default), a thin freehand line in gentle waves, a smooth spline through them; sketched with sketch\_at or sketch; enum: ` ["straight", "freehand", "spline", "sketched"] `
- ` sketch ` — ` array ` of (` integer `): The ids of the lines and arcs drawn in the view that the boundary runs along (a linked sketched boundary's sketch, as the drawing query lists it), in place of sketch\_at: the closed loop of those; minItems: ` 1 `
    - ` Array item ` — ` integer `: minimum: ` 1 `
- ` sketch_at ` — ` array ` of (` number `): A sheet point on a line or arc drawn in the view: the boundary is the closed loop of the lines and arcs drawn there, linked to them (their later edits move it); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` arrow_move `

- ` by ` — ` number ` (required in this object)
- ` end ` — ` integer ` (required in this object): enum: ` [0, 1] `

### Structure: ` breaks `

- ` Array item ` — ` object `: A break: two sheet points whose coordinates along direction bound the band taken out
    - ` direction ` — ` string ` (required in this object): enum: ` ["horizontal", "vertical"] `
    - ` from ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` gap ` — ` number `: Paper left between the sides, mm (6)
    - ` to ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `

### Structure: ` camera `

- ` toward_eye ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` up ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` edit_local_section `

- ` boundary ` — ` array ` of (` array ` of (` number `)): The new boundary's corners as sheet points (mm); minItems: ` 3 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
- ` depth ` — ` number `: The new depth value, model mm from the front; exclusiveMinimum: ` 0 `
- ` depth_from ` — ` object ` \| ` null `: The depth picked on a view across it, or null to cut at the depth value again
    - ` oneOf 1 ` — ` object `: The depth picked on another view of the sheet that comes from the same base view and looks square across this one: the cut goes through the picked edge across the view, edge point, hole center or axis, square to this view's direction, and follows model changes; depth is used when the pick is lost
        - ` at ` — ` array ` of (` number `): In place of pick: a sheet point on that view where the nearest pick is found; minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `
        - ` pick ` — ` object `: A pick of model topology seen in that view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center\}, as the drawing\_pick query answers)
        - ` view ` — ` integer ` (required in this object): The view the depth is picked on; minimum: ` 1 `
    - ` oneOf 2 ` — ` null `
- ` index ` — ` integer ` (required in this object): minimum: ` 0 `
- ` shape ` — ` string `: How the boundary runs between its corners; alone it changes only that (not to or from sketched); enum: ` ["straight", "freehand", "spline", "sketched"] `
- ` sketch ` — ` array ` of (` integer `): The ids of the drawn lines and arcs the new boundary runs along; minItems: ` 1 `
    - ` Array item ` — ` integer `: minimum: ` 1 `
- ` sketch_at ` — ` array ` of (` number `): A sheet point on a line or arc drawn in the view: the new boundary the closed loop drawn there; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` label_move `

- ` Array item ` — ` number `

### Structure: ` label_offset `

- ` Array item ` — ` number `

### Structure: ` letter_move `

- ` by ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` end ` — ` integer ` (required in this object): enum: ` [0, 1] `

### Structure: ` line `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` local_section_depth `

- ` depth ` — ` number ` (required in this object): exclusiveMinimum: ` 0 `
- ` index ` — ` integer ` (required in this object): minimum: ` 0 `

### Structure: ` local_sections `

- ` Array item ` — ` object `: A local section of a base or projected view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched
    - ` boundary ` — ` array ` of (` array ` of (` number `)): The boundary's corners as sheet points (mm), the last not repeated, its sides not crossing; none with sketch\_at; minItems: ` 3 `
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `
    - ` depth ` — ` number ` (required in this object): Model mm from the front of what the view shows; exclusiveMinimum: ` 0 `
    - ` depth_from ` — ` object `: The depth picked on another view of the sheet that comes from the same base view and looks square across this one: the cut goes through the picked edge across the view, edge point, hole center or axis, square to this view's direction, and follows model changes; depth is used when the pick is lost
        - ` at ` — ` array ` of (` number `): In place of pick: a sheet point on that view where the nearest pick is found; minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `
        - ` pick ` — ` object `: A pick of model topology seen in that view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center\}, as the drawing\_pick query answers)
        - ` view ` — ` integer ` (required in this object): The view the depth is picked on; minimum: ` 1 `
    - ` shape ` — ` string `: How the boundary runs between its corners: straight (the default), a thin freehand line in gentle waves, a smooth spline through them; sketched with sketch\_at or sketch; enum: ` ["straight", "freehand", "spline", "sketched"] `
    - ` sketch ` — ` array ` of (` integer `): The ids of the lines and arcs drawn in the view that the boundary runs along (a linked sketched boundary's sketch, as the drawing query lists it), in place of sketch\_at: the closed loop of those; minItems: ` 1 `
        - ` Array item ` — ` integer `: minimum: ` 1 `
    - ` sketch_at ` — ` array ` of (` number `): A sheet point on a line or arc drawn in the view: the boundary is the closed loop of the lines and arcs drawn there, linked to them (their later edits move it); minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `

### Structure: ` move `

- ` Array item ` — ` number `

### Structure: ` path `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` place `

- ` Array item ` — ` number `

### Structure: ` style `

- ` hidden_lines ` — ` boolean `: default: ` false `
- ` polygonal ` — ` boolean `: Projected from a triangulation (quicker on large bodies); default: ` false `
- ` shaded ` — ` boolean `: default: ` false `
- ` tangent_edges ` — ` boolean `: default: ` false `

### Structure: ` subject `

- ` type ` — ` string ` (required in this object): enum: ` ["design", "occurrence", "bodies", "flat_pattern"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_drawing_view",
    "drawing": "D1",
    "scale": "1:1",
    "style": {
      "hidden_lines": true
    },
    "view": 2
  },
  {
    "cmd": "edit_drawing_view",
    "drawing": "D1",
    "move": [
      10,
      0
    ],
    "view": 1
  },
  {
    "cmd": "edit_drawing_view",
    "drawing": "D1",
    "frame": "assembly",
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a view; what is given changes. On a cut sheet a part is moved and turned only (place, move, rotation); a view of a linked design's drawing is moved, scaled and hidden only (place, move, scale, hidden). Its reference: model_reference {\"command\": \"edit_drawing_view\"}.",
  "examples": [
    {
      "cmd": "edit_drawing_view",
      "drawing": "D1",
      "scale": "1:1",
      "style": {
        "hidden_lines": true
      },
      "view": 2
    },
    {
      "cmd": "edit_drawing_view",
      "drawing": "D1",
      "move": [
        10,
        0
      ],
      "view": 1
    },
    {
      "cmd": "edit_drawing_view",
      "drawing": "D1",
      "frame": "assembly",
      "view": 1
    }
  ],
  "properties": {
    "add_break": {
      "additionalProperties": false,
      "description": "A break: two sheet points whose coordinates along direction bound the band taken out",
      "properties": {
        "direction": {
          "enum": [
            "horizontal",
            "vertical"
          ],
          "type": "string"
        },
        "from": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "gap": {
          "description": "Paper left between the sides, mm (6)",
          "type": "number"
        },
        "to": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "direction",
        "from",
        "to"
      ],
      "type": "object"
    },
    "add_local_section": {
      "additionalProperties": false,
      "description": "A local section of a base or projected view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched",
      "properties": {
        "boundary": {
          "description": "The boundary's corners as sheet points (mm), the last not repeated, its sides not crossing; none with sketch_at",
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
        "depth": {
          "description": "Model mm from the front of what the view shows",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "depth_from": {
          "additionalProperties": false,
          "description": "The depth picked on another view of the sheet that comes from the same base view and looks square across this one: the cut goes through the picked edge across the view, edge point, hole center or axis, square to this view's direction, and follows model changes; depth is used when the pick is lost",
          "properties": {
            "at": {
              "description": "In place of pick: a sheet point on that view where the nearest pick is found",
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "pick": {
              "description": "A pick of model topology seen in that view ({\"body\", \"occurrence\", \"edge\" or \"face\", \"point\": start|end|center}, as the drawing_pick query answers)",
              "type": "object"
            },
            "view": {
              "description": "The view the depth is picked on",
              "minimum": 1,
              "type": "integer"
            }
          },
          "required": [
            "view"
          ],
          "type": "object"
        },
        "shape": {
          "description": "How the boundary runs between its corners: straight (the default), a thin freehand line in gentle waves, a smooth spline through them; sketched with sketch_at or sketch",
          "enum": [
            "straight",
            "freehand",
            "spline",
            "sketched"
          ],
          "type": "string"
        },
        "sketch": {
          "description": "The ids of the lines and arcs drawn in the view that the boundary runs along (a linked sketched boundary's sketch, as the drawing query lists it), in place of sketch_at: the closed loop of those",
          "items": {
            "minimum": 1,
            "type": "integer"
          },
          "minItems": 1,
          "type": "array"
        },
        "sketch_at": {
          "description": "A sheet point on a line or arc drawn in the view: the boundary is the closed loop of the lines and arcs drawn there, linked to them (their later edits move it)",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "depth"
      ],
      "type": "object"
    },
    "aligned": {
      "description": "Kept in line with its parent",
      "type": "boolean"
    },
    "arrow_move": {
      "additionalProperties": false,
      "description": "A section's arrow moved along its end leg by `by` (sheet mm, away from the view positive), its letter following; the cut stays. End 0 the one at the line's start, 1 at its end; an arrow comes no nearer than the cut's end",
      "properties": {
        "by": {
          "type": "number"
        },
        "end": {
          "enum": [
            0,
            1
          ],
          "type": "integer"
        }
      },
      "required": [
        "end",
        "by"
      ],
      "type": "object"
    },
    "arrow_reset": {
      "description": "A section's arrow put back to its place: 0 the one at the line's start, 1 at its end",
      "enum": [
        0,
        1
      ],
      "type": "integer"
    },
    "bend_notes": {
      "description": "A Flat Pattern view's bend notes (direction, angle and inside radius beside each bend line) on or off",
      "type": "boolean"
    },
    "bounded": {
      "description": "A section limited to its line, or of the whole plane (one with its line on a parent)",
      "type": "boolean"
    },
    "breaks": {
      "description": "The breaks, all of them (an empty list removes them)",
      "items": {
        "additionalProperties": false,
        "description": "A break: two sheet points whose coordinates along direction bound the band taken out",
        "properties": {
          "direction": {
            "enum": [
              "horizontal",
              "vertical"
            ],
            "type": "string"
          },
          "from": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "gap": {
            "description": "Paper left between the sides, mm (6)",
            "type": "number"
          },
          "to": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "direction",
          "from",
          "to"
        ],
        "type": "object"
      },
      "type": "array"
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
      "description": "A detail's circle: its centre: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center_marks": {
      "description": "Centre marks and centre lines worked out from the model",
      "type": "boolean"
    },
    "cmd": {
      "const": "edit_drawing_view"
    },
    "cut": {
      "description": "What path makes (the section's own kind when left out, else offset)",
      "enum": [
        "offset",
        "angled"
      ],
      "type": "string"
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
    "edit_local_section": {
      "additionalProperties": false,
      "description": "A local section changed in place, by its index among the view's: its boundary drawn again (boundary with shape, sketch_at or sketch; its depth and pick kept), only its boundary's shape, its depth value, or its depth pick (null: back to the depth value)",
      "properties": {
        "boundary": {
          "description": "The new boundary's corners as sheet points (mm)",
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
        "depth": {
          "description": "The new depth value, model mm from the front",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "depth_from": {
          "description": "The depth picked on a view across it, or null to cut at the depth value again",
          "oneOf": [
            {
              "additionalProperties": false,
              "description": "The depth picked on another view of the sheet that comes from the same base view and looks square across this one: the cut goes through the picked edge across the view, edge point, hole center or axis, square to this view's direction, and follows model changes; depth is used when the pick is lost",
              "properties": {
                "at": {
                  "description": "In place of pick: a sheet point on that view where the nearest pick is found",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "pick": {
                  "description": "A pick of model topology seen in that view ({\"body\", \"occurrence\", \"edge\" or \"face\", \"point\": start|end|center}, as the drawing_pick query answers)",
                  "type": "object"
                },
                "view": {
                  "description": "The view the depth is picked on",
                  "minimum": 1,
                  "type": "integer"
                }
              },
              "required": [
                "view"
              ],
              "type": "object"
            },
            {
              "type": "null"
            }
          ]
        },
        "index": {
          "minimum": 0,
          "type": "integer"
        },
        "shape": {
          "description": "How the boundary runs between its corners; alone it changes only that (not to or from sketched)",
          "enum": [
            "straight",
            "freehand",
            "spline",
            "sketched"
          ],
          "type": "string"
        },
        "sketch": {
          "description": "The ids of the drawn lines and arcs the new boundary runs along",
          "items": {
            "minimum": 1,
            "type": "integer"
          },
          "minItems": 1,
          "type": "array"
        },
        "sketch_at": {
          "description": "A sheet point on a line or arc drawn in the view: the new boundary the closed loop drawn there",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "index"
      ],
      "type": "object"
    },
    "explode": {
      "description": "A base view's explode view by name; \"\" shows the design assembled",
      "type": "string"
    },
    "flip": {
      "default": false,
      "description": "A section seen the other way",
      "type": "boolean"
    },
    "frame": {
      "description": "What a base view is oriented in: component (the shown occurrence's own origin and axes, so it keeps its orientation when the occurrence moves or turns; only for an occurrence subject) or assembly (the drawing's component's); the default is component for an occurrence subject and assembly otherwise. Its direction's axes are this frame's",
      "enum": [
        "component",
        "assembly"
      ],
      "type": "string"
    },
    "hatch": {
      "description": "A section's cut faces hatched",
      "type": "boolean"
    },
    "hidden": {
      "description": "Hidden on the sheet (kept with its annotations and links, not drawn, exported or printed), or shown again",
      "type": "boolean"
    },
    "label": {
      "description": "Its label; \"\" for the default",
      "type": "string"
    },
    "label_move": {
      "description": "Its label moved by this on the sheet (a drag): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "label_offset": {
      "description": "Where its label goes from under the middle of its box, sheet mm; [0, 0] puts it back: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "letter": {
      "description": "A section's or a detail's letter",
      "type": "string"
    },
    "letter_move": {
      "description": "A section's letter on its parent's cutting line moved on the sheet by `by` (mm): end 0 the one at the line's start, 1 at its end; the other letter stays",
      "properties": {
        "by": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "end": {
          "enum": [
            0,
            1
          ],
          "type": "integer"
        }
      },
      "required": [
        "end",
        "by"
      ],
      "type": "object"
    },
    "letter_reset": {
      "description": "A section's letter put back behind its arrow: 0 the one at the line's start, 1 at its end",
      "enum": [
        0,
        1
      ],
      "type": "integer"
    },
    "line": {
      "description": "A section's cutting line drawn again on its parent: two sheet points [[x, y], [x, y]]; the section is then straight and keeps looking the way it looked",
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
    "local_section_depth": {
      "additionalProperties": false,
      "description": "A local section's new depth (model mm), by its index among the view's; a depth pick it had is dropped",
      "properties": {
        "depth": {
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "index": {
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "index",
        "depth"
      ],
      "type": "object"
    },
    "local_sections": {
      "description": "A base or projected view's local sections, all of them (an empty list removes them)",
      "items": {
        "additionalProperties": false,
        "description": "A local section of a base or projected view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched",
        "properties": {
          "boundary": {
            "description": "The boundary's corners as sheet points (mm), the last not repeated, its sides not crossing; none with sketch_at",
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
          "depth": {
            "description": "Model mm from the front of what the view shows",
            "exclusiveMinimum": 0,
            "type": "number"
          },
          "depth_from": {
            "additionalProperties": false,
            "description": "The depth picked on another view of the sheet that comes from the same base view and looks square across this one: the cut goes through the picked edge across the view, edge point, hole center or axis, square to this view's direction, and follows model changes; depth is used when the pick is lost",
            "properties": {
              "at": {
                "description": "In place of pick: a sheet point on that view where the nearest pick is found",
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "pick": {
                "description": "A pick of model topology seen in that view ({\"body\", \"occurrence\", \"edge\" or \"face\", \"point\": start|end|center}, as the drawing_pick query answers)",
                "type": "object"
              },
              "view": {
                "description": "The view the depth is picked on",
                "minimum": 1,
                "type": "integer"
              }
            },
            "required": [
              "view"
            ],
            "type": "object"
          },
          "shape": {
            "description": "How the boundary runs between its corners: straight (the default), a thin freehand line in gentle waves, a smooth spline through them; sketched with sketch_at or sketch",
            "enum": [
              "straight",
              "freehand",
              "spline",
              "sketched"
            ],
            "type": "string"
          },
          "sketch": {
            "description": "The ids of the lines and arcs drawn in the view that the boundary runs along (a linked sketched boundary's sketch, as the drawing query lists it), in place of sketch_at: the closed loop of those",
            "items": {
              "minimum": 1,
              "type": "integer"
            },
            "minItems": 1,
            "type": "array"
          },
          "sketch_at": {
            "description": "A sheet point on a line or arc drawn in the view: the boundary is the closed loop of the lines and arcs drawn there, linked to them (their later edits move it)",
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "depth"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "model_annotations": {
      "description": "The model's annotations it sees square on",
      "type": "boolean"
    },
    "move": {
      "description": "Moved by this (a drag): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "path": {
      "description": "A section's cutting line of more than one leg on its parent, in place of line: its corners, sheet points [[x, y], [x, y], ...]; an offset section's are squared into legs along the line and jogs across it, an angled section's are three (start, bend, end)",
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
    "place": {
      "description": "Its anchor's new place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "placement": {
      "description": "A cross-section removed (a view of its own beside its parent) or revolved onto its line on the parent (one with its line on a parent; makes it a cross-section when section_type is left out)",
      "enum": [
        "removed",
        "revolved"
      ],
      "type": "string"
    },
    "radius": {
      "description": "A detail's circle: its radius on the sheet, mm",
      "type": "number"
    },
    "remove_local_section": {
      "description": "A local section taken out, by its index among the view's",
      "minimum": 0,
      "type": "integer"
    },
    "retrieved_dimensions": {
      "description": "The sketch dimensions it sees square on",
      "type": "boolean"
    },
    "rotation": {
      "description": "How far it is turned on the sheet, degrees counter-clockwise",
      "type": "number"
    },
    "scale": {
      "description": "\"1:2\", \"2:1\" or a positive number; \"parent\" for its parent's; \"fit\" for one that fits the sheet (a base view's)",
      "type": [
        "string",
        "number"
      ]
    },
    "section_type": {
      "description": "A section view or a cross-section (only what lies in the plane); a section view is removed",
      "enum": [
        "view",
        "cross_section"
      ],
      "type": "string"
    },
    "side": {
      "description": "A projected view's side of its parent",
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
      "description": "What a base view shows: {\"type\": \"design\"} (the bodies shown now), {\"type\": \"occurrence\", \"occurrence\": \"O1/O4\"} or {\"type\": \"bodies\", \"bodies\": [{\"body\": \"F2.b0\", \"occurrence\": \"O1\"}]} or a sheet-metal body's Flat Pattern {\"type\": \"flat_pattern\", \"body\": \"F3.b0\", \"occurrence\": \"O1\", \"bend_notes\": false} (its developed blank seen square on with its bend lines; occurrence and bend_notes optional)",
      "properties": {
        "type": {
          "enum": [
            "design",
            "occurrence",
            "bodies",
            "flat_pattern"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    },
    "warn_out_of_date": {
      "description": "Warn When View Is Out of Date, of a base view placed with the whole component (others are refused): false keeps it off the sheet's marks and warnings; the drawing query still reports it",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "edit_drawing_view",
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

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_view` | `drawing`, `view`, and what changes (below) | undo step `Move view 3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1` |

## Exploded views

**Drawings.** A base view of a drawing (`add_drawing_view`,
`edit_drawing_view`: `explode`, a view's name; `""` assembled again)
shows its subject at the explode's places, every step done: each body
moved by its occurrence's offset, and the trail lines as thin phantom
lines (ISO 128 type 05, narrow) cut by a detail's circle and breaks as
the edges are. Its projected, section and detail views show their base
view's explode (giving one of them `explode` is refused). The explode
view must be of the drawing's component. Balloons and the parts list work
on it as on an assembled view. The `drawing` query gives each view's
`explode` (its base view's). An explode view that is gone draws the view
assembled, with a warning.

## Flat Pattern views

A base view of a drawing can show a sheet-metal body's Flat Pattern, so
that the flat blank is dimensioned on a drawing sheet: `add_drawing_view`
(and `edit_drawing_view`) with `"subject": {"type": "flat_pattern",
"body": "F3.b0"}`, with the body's `occurrence` (a path from the drawing's
component, as a chosen body's; left out: wherever the design places it)
and `"bend_notes": false` to leave its bend notes out (on when left out,
not written then). The blank is the body's Flat Pattern with its own
settings (fixed panel, x axis, Seen From side; a new item's when the body
has none), as the cut sheet's Flat Pattern parts and the DXF take it
(`Document::developed_flat_pattern`).

- **Its direction is the pattern's.** The view looks square onto the
  developed solid along the pattern's frame where the body is placed:
  the view's x is the frame's x and its y the frame's y (the direction to
  the eye their cross product), so that it is the flat picture the cut
  sheet and the DXF draw, mirrored when the pattern is seen from the back.
  Whatever `direction` `add_drawing_view` is given is replaced by it (it
  is written as a given `{"toward_eye", "x_axis"}`); whenever the sheet is
  drawn it follows the pattern (a moved body, another fixed panel or
  side), and the `drawing` query's `direction` is the one it is drawn
  with. `edit_drawing_view` with a `direction` for it is refused (`a Flat
  Pattern view looks square onto its blank: its orientation follows the
  Flat Pattern`); its `scale`, `rotation`, `label`, breaks, style and line
  styles work as on any base view.

- **Its bend lines** are drawn on the blank as thin lines: an up bend
  (its inside on the side the pattern is seen from) long dash dotted
  (`chain`), a down bend long dash double dotted (`phantom`), each piece
  of a bend's centre line (a bend cut across has one each side); a kerf
  bend, whose slits stand for its line, has none (as the cut sheet draws
  it). Each carries its note beside its middle, along it and read from
  the left or from below: the direction, the angle without its sign and
  the inside radius in the sheet's unit, the bend table's values (`UP 90°
  R3`, mitcad#2241). `edit_drawing_view` with `"bend_notes": false` (or
  `true`) turns the notes off (or on); on a view that is no Flat Pattern
  view it is refused (`only a Flat Pattern view has bend notes`).

## A section limited to its line

`add_drawing_view` of a `section` takes `bounded` (false): limited to its
line. Then only what lies on the normal's side **and** within the line's
stretch goes (the prism of that stretch of the plane along the normal, as
deep as the part), and only that stretch of the plane is cut and hatched;
the rest of the part stays whole and is drawn as seen. A flange cut along
a radius from beyond its rim to near its middle shows the upper profile
hatched and the lower half seen from outside, its holes hidden. The mark
on the parent runs along the line as drawn. `edit_drawing_view` takes
`bounded` (true or false) for a section that has its line on a parent
(`view 3 has no line on a parent view to limit its section to`
otherwise); any other view refuses it (`view 1 has no section line`).
The `drawing` query gives a section's `bounded`.

## Hidden views and annotations, and the sheets' contents

**Hidden, kept.** `edit_drawing_view` with `"hidden": true` hides a view
on its sheet, `false` shows it again; `edit_drawing_annotation` with
`hidden` does the same for an annotation on a view (dimensions, centre
marks, notes, symbols, tables, balloons). Alone, the undo step is `Hide
view 3 of Drawing1`, `Show view 3 of Drawing1`, `Hide dimension 4 of
Drawing1`, `Show note 5 of Drawing1`; with other fields it is the edit's
(`Edit view 3 of Drawing1`). Hiding or showing projects nothing and
recomputes nothing, and an annotation is hidden without its view being
worked out (so one whose view cannot be drawn hides too). A text note on
the sheet and a line, an arc or a text drawn on the sheet or in a view
are not hidden (`a text note has a text, a place and a height only`,
`only an annotation on a view is hidden or shown again`). Nothing is
removed: the view keeps its place, scale, style, subject, breaks, label,
annotations and the views from it; the annotation its picks and places.
The design file writes `"hidden": true` on them (left out when shown);
a MitCad from before reads no such field and refuses the file.

## Section hatching per body

**What a sheet draws by itself.** Each cut face of a section (and of its
details and broken views, also a section limited to its line) knows its
body. Every body cut in a hatched view of the sheet gets one pattern for
all the sheet's views: in the order the sheet shows the bodies, the first
of 45° at 2.5 mm, 135° at 2.5 mm, 45° at 4 mm, 135° at 4 mm, 45° at
1.5 mm, 135° at 1.5 mm (paper mm between the lines) that no body whose
cut faces come within 0.5 mm of its own on the sheet has. A body that
touches none keeps the plain 45° at 2.5 mm, so a drawing without touching
bodies is hatched as before. A view's **Hatching** switch (`hatch` of
`edit_drawing_view`) still turns all of its hatching off; a view without
hatching does not count for which bodies touch. `export_drawing` without
a stored drawing hatches its section the same way.

## Drawing center line ends, section letters and Drawing settings

**A section's letters.** A section view's two letters on its parent's
cutting line move each on its own: `edit_drawing_view`'s `letter_move:
{"end": 0|1, "by": [dx, dy]}` (0 the letter at the line's start, 1 at its
end; sheet mm; drags add up) and `letter_reset: 0|1` (Reset Label
Position). Each is stored in the section view as `letter_offsets: [[x, y],
[x, y]]`, its offset from where it stands behind its own arrow (left out
while both are zero), so it follows the line when the parent moves or its
scale changes; Look the Other Way (`flip`) swaps the two, so each stays
with its own arrow, which is then at the line's other end. The line, the
arrows and the other letter stay; the view's own caption (`label_offset`)
is separate. The undo steps are `Move a letter of view <id> of <drawing>`
and `Reset a letter of view <id> of <drawing>`. Anything but a section
view is refused ("only a section view has letters on a cutting line").
The `drawing` query lists each section view's `letter_offsets` and, on
the sheet drawn, its `letter_boxes` (each letter's box on the sheet, the
line's start's first) for a drag. Print and every export draw the same
composed sheet (`compose::section_letters`).

Code: `core/model/src/drawing/annotate_def.rs` (`CenterReach`,
`ViewAnnotation::reach`, `pattern`, `with_drawing_defaults`),
`core/model/src/drawing/def.rs` (`DrawingDefaults`,
`DrawingView::letter_offsets`), `core/model-drawing/src/annotate.rs`
(`center_mark_reaching`, `centerline_reaching`, `slot_arc_ends`,
`centerline_ends_reaching`), `core/model-drawing/src/compose.rs`
(`section_letters`, `SectionMark::letter_offsets`),
`core/model-api/src/drawing_annotations.rs` (`ReachEdit`,
`resolve_drawn`), `core/model-api/src/drawings.rs` (`edit_drawing`,
`edit_drawing_view`), `core/model-api/src/drawing_spacing.rs`. Tests:
`core/model-drawing/src/center_reach_tests.rs`,
`core/model-tests/drawing/src/center_reach_tests.rs` (mock kernel: one
end alone and linked, a cross's arms, refusals, pattern and color, undo,
redo, save and reopen, the SVG, a dimension and a click on the edited
lines, the drawing's settings),
`core/model-tests/drawing-views/src/section_letter_tests.rs` (each letter
alone, reset, the parent moved, flipped, saved and reopened, the letters'
gap, a half section's mark, new sections along their line). The panel:
[app/COMMANDS.md](../../../app/COMMANDS.md#drawing-center-line-ends-section-letters-and-drawing-settings-mitcad3466).

## Local sections of drawing views

`edit_drawing_view` takes:

- `add_local_section: {"boundary": [[x, y], …], "depth": d}`: the
  boundary's corners as sheet points (at least three, the last not
  repeated, its sides not crossing, enclosing an area), `depth` model mm
  above 0. Kept in the view's own coordinates, so it moves, scales and
  turns with the view (a turn on the sheet turns it), and follows the
  model.

- `local_sections: [ … ]`: all of them, in the same form (an empty list
  removes them).

- `local_section_depth: {"index": k, "depth": d}`: the `k`-th one's depth.

- `remove_local_section: k`: the `k`-th one taken out.

## Out-of-date views

- `edit_drawing_view` with `subject` `design` (Update from Model)
  records the component again as the 3D view shows it, without what was
  taken out on purpose: that stays out, and its warning setting stays.
  When that leaves nothing, it is refused: "view 1 leaves out everything
  the 3D view shows: check what it is to show in its Shows".

- `edit_drawing_view` with a list of bodies (its Shows): a whole
  component's view takes the placements cleared as taken out on purpose
  (an occurrence none of whose placements is left in the view, one of
  them cleared and the rest hidden, as the occurrence) and those checked
  as back in (one checked in an occurrence taken out whole brings back
  that one only). A view without a scope takes one now, its bodies
  reviewed: what is not in it is out on purpose (known, when the 3D view
  hides it), so nothing omitted is guessed. A view of chosen bodies stays
  one.

- `edit_drawing_view`'s `warn_out_of_date` (Warn When View Is Out of
  Date, a whole component's view only; others are refused): `false` keeps
  the view off the sheet's marks, its panel's warning and its tab's
  summary; the query still reports it.

### Drawing views oriented in their component, and linked drawing views > Orient In: a base view's frame

`add_drawing_view` and `edit_drawing_view` take `frame`:
`"component"` or `"assembly"`, a base view's only (another view's is its
base view's; "only a base view is oriented in a frame of its own").

Left out on `add_drawing_view`: `component` for a single occurrence,
`assembly` for the whole design or chosen bodies. `component` with
another subject is refused: "a view is oriented in its component only
when it shows one occurrence: choose the occurrence to show, or orient it
in the assembly". `edit_drawing_view` that changes `subject` away from a
single occurrence sets the frame back to `assembly`. A view saved without
the field (every view of a drawing before this change) opens as
`assembly`, as it was, and can be switched; the file keeps the field only
when it is `component`. Switching the frame of a base view maps its
section views' planes and its detail views' circle centres with it, so
that they still cut and enlarge the same place of the model.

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

### Drawing views oriented in their component, and linked drawing views > Linked drawing views

`edit_drawing_view` of a linked view takes `place`, `move`, `scale`
(`"parent"`: its own drawing's) and `hidden`; any other field is
refused ("view N is a view of a linked design's drawing: it is moved,
scaled, hidden or deleted here, and edited in its own drawing").
`delete_drawing_view` deletes it alone. Neither touches the linked design.

```json
{"query": "linked_drawing_views"}
{"cmd": "add_linked_drawing_view", "drawing": "D1", "source": "brace.mitcad", "source_drawing": "D1", "source_view": 2, "at": [150, 120], "scale": "1:2"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 4, "move": [20, 0]}
```

Code: `core/model/src/drawing/def.rs` (`LinkedView`),
`core/model/src/document/drawing_book.rs` (`linked_design_file`,
`SourceView`), `core/model-drawing/src/lib.rs` (`LinkedDrawn`, the
cache), `core/model-api/src/drawing_linked.rs`. Tests:
`core/model-tests/drawing/src/linked_view_tests.rs`.

## A local section's depth picked on a view across it

`edit_drawing_view` also takes `edit_local_section: {"index": k, …}`: the
`k`-th local section changed in place, what is left out kept:

- `boundary` with `shape`, or `sketch_at`, or `sketch` (as
  `add_local_section` takes them): its boundary drawn again; its depth
  value and its depth's pick kept. `shape` alone: the same corners run
  another way (not to or from `sketched`).

- `depth`: its depth value.

- `depth_from`: a new pick, as above; `null` gives the pick up (the
  depth value cuts again).

## Offset and angled sections, section lines drawn again, arrows moved

- **`edit_drawing_view`** on a section:
  - `line: [[x, y], [x, y]]` draws its line again straight (sheet points
    on the parent), `path` (with `cut`, the section's own kind or
    `offset` when left out) as one of more legs; an offset path is squared
    along its line as it ran. The same view keeps its id, letter, label,
    hatching, details and annotations (picks that are gone are broken as
    always); it keeps looking the way it looked (its new normal on its old
    normal's side), and its letters and arrows keep their offsets. Undo
    label "Edit the section line of view N of D".
  - `arrow_move: {"end": 0 | 1, "by": mm}` moves an arrow along its end
    leg on the sheet (away from the view positive), its letter following;
    not closer than the end of the cut (`-ARROW_REACH`). `arrow_reset: 0 |
    1` puts it back. Kept in the view's `arrow_offsets` (sheet mm, the
    line's start's first, left out when both are zero); nothing is
    projected again. Undo labels "Move an arrow of view N of D", "Reset an
    arrow of view N of D". Refused on other views ("only a section view
    has arrows on a cutting line").
  - `flip` on a section with a path keeps its corners, letters and arrows
    at their own ends (a straight one swaps them, as before).

## Cross-sections beside section views

- `edit_drawing_view` takes the same two fields and changes the view in
  place (one undo step): its letter, line, hatching and annotations stay.
  `"section_type": "view"` makes a revolved section removed again;
  `"placement": "revolved"` makes the section a cross-section. A removed
  section made revolved goes onto its line; a revolved one made removed
  goes beside its parent as a new section would; a revolved section whose
  line is drawn again (`line`, mitcad#3954) is centred on it again.
  Another kind of view refuses them (`view N has no section type`).

## Cross-sections along offset and angled lines, revolved ones narrow

A removed cross-section (mitcad#3892) may be cut along a line of more than
one leg (an offset or angled section, mitcad#3954): `add_drawing_view`
with `"section_type": "cross_section"` and a `path` makes one, and
`edit_drawing_view` with `"section_type": "cross_section"` makes a section
view along such a line one (one undo step). It draws each leg's cut faces
within the leg's stretch of the line, hatched as a section view's, and
their sides, nothing behind them: an offset section's legs each in its own
plane parallel to the first, seen along the section's normal; an angled
section's second leg turned about the bend into the first leg's plane, as
the section view along the same line turns it. Where the line moves from
one leg to the next (an offset section's jogs, an angled section's bend)
no line is drawn across the cut. A shape the section leaves whole
(`uncut`, mitcad#3135) gives its outlines in the legs' planes, not
hatched, and no line across its cut either where the line moves from one
leg to the next (mitcad#4032).

## Drawings in the design

**Projected once, inside the command** (mitcad#1997). A view added or
edited is projected at the scale it keeps inside its command:
`add_drawing_view`, `edit_drawing_view` (all but a move or a label's
move) and `edit_drawing_sheet` (when its projection method turns views)
work their sheet out before they keep it, so the `drawing` query after
them takes every view from the cache, and the work is the command's job
in the application (its progress after 400 ms, its Cancel). A base view's
scale that fits the sheet (`"fit"`, left out, or `"parent"` on a base
view) comes from the boxes of its bodies seen along it, not from a
projection: the view is projected once, at that scale (only a kernel
without bodies' boxes projects it first to measure it). In a job the
kernel's projection is given up on a Cancel (OCCT's hidden-line removal
looks at no progress, `core/ffi/src/kernel/abandon.rs`) and the command
is refused (`the computation was canceled`), the drawing as it was; the
kernel's time limit (300 s, `MITCAD_KERNEL_TIME_LIMIT`) gives a
projection up too, and the view is then not drawn (its `error`). For
tests the job's delay (`RecomputeMonitor::set_test_delay`; the
application's `MITCAD_TEST_RECOMPUTE_DELAY_MS=add_drawing_view=3000`)
holds each projection that long, ending early on a cancel.

**A drawing keeps what was put into it** (mitcad#1293, GitHub #144).
Visibility in the 3D view decides nothing a view draws: a view placed
with the whole component (`design`, the default) records the bodies
shown at that moment, each with its occurrence (none for the
component's own bodies), so that hiding or showing in the 3D view later
does not change it and a component added later does not appear in it;
more comes in only by editing the view (`edit_drawing_view` with
`subject`: the application's Shows list). `edit_drawing_view` with
`"subject": {"type": "design"}` records what the 3D view shows then
(the application's Update from Model; undo step `Update view 1 of
Drawing1` when nothing else changes); with nothing of the component
shown it is refused (`nothing of the design is shown in the 3D view: …`)
and the view keeps its subject. Its projected, section and detail views
follow, as they show their parent's subject. A recorded body or
occurrence that is deleted from the design leaves the view drawing the
rest with a warning naming it (`warnings` of the view, `the occurrence
O3 is gone`, `the body F9.b0 is gone`, and the sheet's `view 1: …`);
only a view with nothing of its subject left is not drawn (`error`).
A design file written before mitcad#1293 has no `subject` on such views
(the whole component, as the 3D view showed it): the first recompute
after it is read pins each of them to the bodies shown then, no undo
step and no change to save (a save writes the list), and the `recompute`
command's answer has one `info` notice per drawing pinned (`Drawing1 now
keeps what its views showed when the design was opened (2 bodies):
hiding, showing or adding components no longer changes them`;
`Document::take_drawing_notes`). The title block's material and mass are
those of the bodies the drawing's views show (its component's shown
bodies while it has no view). File › Export Drawing's layout records
its bodies where the 3D view shows them (wherever the design places
them when nowhere).

`edit_drawing_view` takes `place` (the anchor's new place) or `move`
(`[dx, dy]`, a drag), `scale` (`"parent"`: the parent's again; a base view, which has no
parent, takes the one that fits the sheet, as `"fit"` does), `style`,
`label` (`""`: the default), a base view's `direction` and `subject`, a
projected view's `side`, a section's `letter`, `hatch` and `flip`, a
detail's `center` and `radius` (on the sheet) and `letter`, `breaks` (all
of them, `[]` none) or `add_break`, and `aligned`. A view that moves
takes the views that come from it along. A projected or section view is
kept in line with its parent (`aligned`, true): one beside its parent
keeps its parent's y, one above or below its x (a section the axis its
view shares with the parent's; a view of a detail lines up with the
detail's centre); `"aligned": false` lets it go. A break:
`{"direction": "horizontal" | "vertical", "from": [x, y], "to": [x, y],
"gap": 6}`, two sheet points whose coordinates along the view's x
(horizontal) or y (vertical) bound the band taken out; the two sides
close up to `gap` millimetres of paper with a break line at each. A
break is its own view's: the views in line with it keep their length.

## Annotations on drawing views

**Views.** `add_drawing_view` and `edit_drawing_view` take
`center_marks` (on when a view is added: a centre mark on each circle
the view sees end on that turns half way round at least, a half hole's
too, concentric ones once, and a centreline on each round face it sees
from the side whose ends do, the spans of round faces on one line
joined into one centreline where they overlap, touch or lie so close
that their run-ons would meet, each drawn as `chain` lines piece by
piece, long dashes of one length no longer than the pen's and a dot
between each two, starting and ending on a long dash, mitcad#3526; inside a detail's circle, outside breaks
and behind a section's plane only; a view without hidden lines marks only
the circles and round faces it draws, not the holes the part hides, such
as a cross hole seen from the side through a bar, mitcad#1286) and
`retrieved_dimensions` (off: the
dimensions of the sketches that shape the bodies the view shows (those
of the features that made or name them, and of their components'
features that neither make nor name a body), seen square on, where the
view shows them (behind a section's plane, in a detail's circle, beside
breaks), written by #702's engine; the root's drawings; not on pictorial
views). A component's sketch dimensions are drawn where its occurrences
put them: once for each placement of its bodies the view shows, through
that occurrence's transform (mitcad#744; a sketch of the drawing's own
component that made a body of another component where it is), and the
square-on test and the section, detail and break filters take them
there; the sheet's `sketch_dimensions` place them the same way. A sketch
dimension a view retrieves is not drawn again by the sheet's
`sketch_dimensions`. A view's deletion takes its annotations along.

## Drawing defaults, sketches, patterns and turned views

**A view turned on the sheet.** `edit_drawing_view` takes `rotation`:
how far the view is turned on the sheet, degrees counter-clockwise
(normalised to -180 to 180), about the middle of its box, which stays
where it is (refused for a detail, which turns with its parent: `a
detail turns with its parent`). Its x axis turns the other way about
its direction to the eye (`DrawingSheet::axes`); a view from it takes
its parent's axes as turned, so a projected view looks from its side of
the turned view, and a projected view turned on its own no longer keeps
in line with its parent. An isometric view stays pictorial however it
is turned. The `drawing` query gives each view's `rotation`; files its
`rotation` (left out when 0). The view's group keeps its direction's id
(`view-front`).

## Cut sheets

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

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

## Curved outlines and extreme points on drawing views; labels moved

**A view's label moved.** A section's label (`SECTION A-A`), a detail's
(`DETAIL B (2:1)`) and any view's own `label` is drawn under the middle of
the view's box, moved by the view's `label_offset` (sheet mm), which
`edit_drawing_view` sets: `label_move` (a drag: added to it) or
`label_offset` (where it goes; `[0, 0]` puts it back under the view; undo
step `Move the label of view 2 of Drawing1` when nothing else changes).
The offset is from the label's own place, so it moves with the view. The
`drawing` query lists each view's `label_offset` (null when it was not
moved) and, on the sheet asked for, its `label_box` (on the sheet, where
the application starts a drag). Files: a view's `label_offset`, left out
when none.
