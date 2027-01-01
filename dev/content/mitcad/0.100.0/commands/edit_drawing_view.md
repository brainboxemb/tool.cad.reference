{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_view.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_view.json)

## Native command JSON Schema

Changes a view; what is given changes. On a cut sheet a part is moved and turned only (place, move, rotation); a view of a linked design's drawing is moved, scaled and hidden only (place, move, scale, hidden). Its reference: model\_reference \{"command": "edit\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` add_break ` | ` object ` | No | A break: two sheet points whose coordinates along direction bound the band taken out |  |
| ` add_local_section ` | ` object ` | No | A local section of a base, projected or auxiliary view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched |  |
| ` aligned ` | ` boolean ` | No | Kept in line with its parent |  |
| ` arrow_move ` | ` object ` | No | A section's arrow moved along its end leg by \`by\` (sheet mm, away from the view positive), its letter following; the cut stays. End 0 the one at the line's start, 1 at its end; an arrow comes no nearer than the cut's end. An auxiliary view's viewing arrow is end 0, moved along its line of sight (away from its edge positive) |  |
| ` arrow_reset ` | ` integer ` | No | A section's arrow put back to its place: 0 the one at the line's start, 1 at its end | enum: ` [0, 1] ` |
| ` bend_notes ` | ` boolean ` | No | A Flat Pattern view's bend notes (direction, angle and inside radius beside each bend line) on or off |  |
| ` bounded ` | ` boolean ` | No | A section limited to its line, or of the whole plane (one with its line on a parent) |  |
| ` breaks ` | ` array ` of (` object `) | No | The breaks, all of them (an empty list removes them) |  |
| ` camera ` | ` object ` | No | A base view seen as the 3D view's camera sees it: toward the eye and up in the design's coordinates, turned into the view's frame (instead of direction) |  |
| ` center ` | ` array ` of (` number `) | No | A detail's circle: its center: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center_marks ` | ` boolean ` | No | Center marks and center lines worked out from the model |  |
| ` cut ` | ` string ` | No | What path makes (the section's own kind when left out, else offset) | enum: ` ["offset", "angled"] ` |
| ` depth ` | ` number ` \| ` object ` \| ` null ` | No | A section view's depth, only what lies within it behind the cut being shown: model mm above 0; \{"leg": k, "to": \[x, y\]\}, as far behind the plane of its cutting line's leg k (0 the first) as this sheet point on the parent lies; null shows everything behind the cut again |  |
| ` direction ` | ` string \| object ` | No | A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso\_top\_left, iso\_bottom\_right, iso\_bottom\_left), \{"toward\_eye": \[x, y, z\], "x\_axis": \[x, y, z\]\} or \{"toward\_eye", "up"\} (a camera's); the front when left out |  |
| ` edit_break ` | ` object ` | No | One of its own breaks (by its index in breaks) edited in place: from and to in view mm along its direction (model mm from the component's origin), gap in paper mm; what is left out stays; an overlapping band is refused |  |
| ` edit_local_section ` | ` object ` | No | A local section changed in place, by its index among the view's: its boundary drawn again (boundary with shape, sketch\_at or sketch; its depth and pick kept), only its boundary's shape, its depth value, or its depth pick (null: back to the depth value) |  |
| ` explode ` | ` string ` | No | A base view's explode view by name; "" shows the design assembled; another one shows every step done |  |
| ` explode_step ` | ` integer ` | No | One step of its explode view alone, by its number in assembly instructions (1 is the first thing put in place: the explode view's last step); 0 shows every step done | minimum: ` 0 ` |
| ` flip ` | ` boolean ` | No | A section seen the other way; an auxiliary view looking from the other side of its edge | default: ` false ` |
| ` flipped ` | ` boolean ` | No | A Flat Pattern view's Flip: its blank seen from the other side of the body's Seen From (bend directions, notes and bend tables follow), or false to follow the body's Seen From again |  |
| ` frame ` | ` string ` | No | What a base view is oriented in: component (the shown occurrence's own origin and axes, so it keeps its orientation when the occurrence moves or turns; only for an occurrence subject or a flat\_pattern with its occurrence) or assembly (the drawing's component's); the default is component for those and assembly otherwise. Its direction's axes are this frame's | enum: ` ["component", "assembly"] ` |
| ` hatch ` | ` boolean ` | No | A section's cut faces hatched |  |
| ` hidden ` | ` boolean ` | No | Hidden on the sheet (kept with its annotations and links, not drawn, exported or printed), or shown again |  |
| ` hidden_placements ` | ` array ` of (` object `) | No | The bodies and components this view alone hides, all of them (an empty list shows them all again); each must be in the view |  |
| ` hide_placements ` | ` array ` of (` object `) | No | Bodies and components hidden in the view, or in the views in\_views says; they stay in its Bill of Materials |  |
| ` in_views ` | ` string ` | No | The views hide\_placements and show\_placements change: this view alone, every view of the drawing that draws what is named (on all its sheets), or all of them but this one; one undo step | default: ` "this" `; enum: ` ["this", "all", "others"] ` |
| ` inherit_breaks ` | ` boolean ` | No | Inherit Break of a projected view in line with its parent: on, its own breaks across the shared axis give way to the parent's; off, the parent's bands it took stay as its own |  |
| ` label ` | ` string ` | No | Its label; "" for the default |  |
| ` label_move ` | ` array ` of (` number `) | No | Its label moved by this on the sheet (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` label_offset ` | ` array ` of (` number `) | No | Where its label goes from under the middle of its box, sheet mm; \[0, 0\] puts it back: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` letter ` | ` string ` | No | A section's, a detail's or an auxiliary view's letter |  |
| ` letter_move ` | ` object ` | No | A section's letter on its parent's cutting line moved on the sheet by \`by\` (mm): end 0 the one at the line's start, 1 at its end; the other letter stays; a detail's one letter beside its circle and an auxiliary view's behind its viewing arrow are end 0 |  |
| ` letter_reset ` | ` integer ` | No | A section's letter put back behind its arrow: 0 the one at the line's start, 1 at its end; a detail's letter 0, back beside its circle | enum: ` [0, 1] ` |
| ` line ` | ` array ` of (` array ` of (` number `)) | No | A section's cutting line drawn again on its parent: two sheet points \[\[x, y\], \[x, y\]\]; the section is then straight and keeps looking the way it looked | minItems: ` 2 `; maxItems: ` 2 ` |
| ` local_section_depth ` | ` object ` | No | A local section's new depth (model mm), by its index among the view's; a depth pick it had is dropped |  |
| ` local_sections ` | ` array ` of (` object `) | No | A base, projected or auxiliary view's local sections, all of them (an empty list removes them) |  |
| ` model_annotations ` | ` boolean ` | No | The model's annotations it sees square on |  |
| ` move ` | ` array ` of (` number `) | No | Moved by this (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` path ` | ` array ` of (` array ` of (` number `)) | No | A section's cutting line of more than one leg on its parent, in place of line: its corners, sheet points \[\[x, y\], \[x, y\], ...\]; an offset section's are squared into legs along the line and jogs across it, an angled section's are its start, its bends (one or more, a degree at least at each) and its end | minItems: ` 3 ` |
| ` place ` | ` array ` of (` number `) | No | Its anchor's new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` placement ` | ` string ` | No | A cross-section removed (a view of its own beside its parent) or revolved onto its line on the parent (one with its line on a parent; makes it a cross-section when section\_type is left out) | enum: ` ["removed", "revolved"] ` |
| ` radius ` | ` number ` | No | A detail's circle: its radius on the sheet, mm |  |
| ` remove_local_section ` | ` integer ` | No | A local section taken out, by its index among the view's | minimum: ` 0 ` |
| ` retrieved_dimensions ` | ` boolean ` | No | The sketch dimensions it sees square on |  |
| ` rotation ` | ` number ` | No | How far it is turned on the sheet, degrees counter-clockwise; a model space view by quarter turns only, its 2D drafting and frame with it |  |
| ` scale ` | ` string \| number ` | No | "1:2", "2:1", an architectural scale ("3/4\\" = 1'", "5/8\\" = 1'", "1 1/2\\" = 1'-0\\""; its label and the title block then write it so) or a positive number; "parent" for its parent's; "sheet" for the sheet's, the first base view's, which it then follows (not for that view itself; a linked design's view takes neither it nor "fit"); "fit" for one that fits the sheet (a base view's) |  |
| ` section_type ` | ` string ` | No | A section view or a cross-section (only what lies in the plane); a section view is removed | enum: ` ["view", "cross_section"] ` |
| ` show_placements ` | ` array ` of (` object `) | No | Hidden bodies and components shown again, a component with what is hidden within it |  |
| ` show_zone ` | ` boolean ` | No | Show Zone in Label, of a section or a detail view (others are refused): its label also names the sheet and the zone of its line's middle or its circle's center on its parent view, DETAIL A (4:1) (SHEET 1 A2), while the frame of its parent's sheet has zones |  |
| ` side ` | ` string ` | No | A projected view's side of its parent | enum: ` ["right", "left", "above", "below", "above_right", "above_left", "below_right", "below_left"] ` |
| ` style ` | ` object ` | No | How the view is drawn |  |
| ` subject ` | ` object ` | No | What a base view shows: \{"type": "design"\} (the bodies shown now), \{"type": "occurrence", "occurrence": "O1/O4"\} or \{"type": "bodies", "bodies": \[\{"body": "F2.b0", "occurrence": "O1"\}\]\} or a sheet-metal body's Flat Pattern \{"type": "flat\_pattern", "body": "F3.b0", "occurrence": "O1", "bend\_notes": false, "flipped": true\} (its developed blank seen square on with its bend lines; occurrence, bend\_notes and flipped optional; flipped shows the other side of the body's Seen From) or a model space viewport \{"type": "model\_space", "window": \{"min": \[0, 0\], "max": \[4000, 3000\]\}, "scale": 0.02, "frozen\_layers": \["1A"\]\} (a window of the drawing's 2D model space, model mm, drawn at scale without the layers of those handles; give the view no scale of its own; "hide\_frame": true hides its frame, Show Frame off) or the bodies a display state shows \{"type": "display\_state", "name": "Review"\} (worked out each time the view is drawn, without applying the state; it follows the state's renames) |  |
| ` thread_symbols ` | ` boolean ` | No | Thread Symbols: its threads drawn by the drawing convention (on) or as their edges show them (off); the view's own, kept through style and orientation changes |  |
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

### Structure: ` depth `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` 0 `
- ` anyOf 2 ` — ` object `
    - ` leg ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` to ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
- ` anyOf 3 ` — ` null `

### Structure: ` edit_break `

- ` from ` — ` number `
- ` gap ` — ` number `: minimum: ` 0 `
- ` index ` — ` integer ` (required in this object): minimum: ` 0 `
- ` to ` — ` number `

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

### Structure: ` hidden_placements `

- ` Array item ` — ` object `
    - ` body ` — ` string `: The body (F2.b0)
    - ` occurrence ` — ` string `: The occurrence path that places the body (O1/O4); alone, the component there with everything it places, bodies added later too

### Structure: ` hide_placements `

- ` Array item ` — ` object `
    - ` body ` — ` string `: The body (F2.b0)
    - ` occurrence ` — ` string `: The occurrence path that places the body (O1/O4); alone, the component there with everything it places, bodies added later too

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

- ` Array item ` — ` object `: A local section of a base, projected or auxiliary view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched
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

### Structure: ` show_placements `

- ` Array item ` — ` object `
    - ` body ` — ` string `: The body (F2.b0)
    - ` occurrence ` — ` string `: The occurrence path that places the body (O1/O4); alone, the component there with everything it places, bodies added later too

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
    "cmd": "edit_drawing_view",
    "drawing": "D1",
    "hide_placements": [
      {
        "occurrence": "O2"
      }
    ],
    "in_views": "others",
    "view": 2
  },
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
      "hide_placements": [
        {
          "occurrence": "O2"
        }
      ],
      "in_views": "others",
      "view": 2
    },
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
      "description": "A local section of a base, projected or auxiliary view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched",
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
      "description": "A section's arrow moved along its end leg by `by` (sheet mm, away from the view positive), its letter following; the cut stays. End 0 the one at the line's start, 1 at its end; an arrow comes no nearer than the cut's end. An auxiliary view's viewing arrow is end 0, moved along its line of sight (away from its edge positive)",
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
      "description": "A detail's circle: its center: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center_marks": {
      "description": "Center marks and center lines worked out from the model",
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
    "depth": {
      "anyOf": [
        {
          "exclusiveMinimum": 0,
          "type": "number"
        },
        {
          "additionalProperties": false,
          "properties": {
            "leg": {
              "minimum": 0,
              "type": "integer"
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
            "leg",
            "to"
          ],
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "description": "A section view's depth, only what lies within it behind the cut being shown: model mm above 0; {\"leg\": k, \"to\": [x, y]}, as far behind the plane of its cutting line's leg k (0 the first) as this sheet point on the parent lies; null shows everything behind the cut again"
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
    "edit_break": {
      "additionalProperties": false,
      "description": "One of its own breaks (by its index in breaks) edited in place: from and to in view mm along its direction (model mm from the component's origin), gap in paper mm; what is left out stays; an overlapping band is refused",
      "properties": {
        "from": {
          "type": "number"
        },
        "gap": {
          "minimum": 0,
          "type": "number"
        },
        "index": {
          "minimum": 0,
          "type": "integer"
        },
        "to": {
          "type": "number"
        }
      },
      "required": [
        "index"
      ],
      "type": "object"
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
      "description": "A base view's explode view by name; \"\" shows the design assembled; another one shows every step done",
      "type": "string"
    },
    "explode_step": {
      "description": "One step of its explode view alone, by its number in assembly instructions (1 is the first thing put in place: the explode view's last step); 0 shows every step done",
      "minimum": 0,
      "type": "integer"
    },
    "flip": {
      "default": false,
      "description": "A section seen the other way; an auxiliary view looking from the other side of its edge",
      "type": "boolean"
    },
    "flipped": {
      "description": "A Flat Pattern view's Flip: its blank seen from the other side of the body's Seen From (bend directions, notes and bend tables follow), or false to follow the body's Seen From again",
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
      "description": "A section's cut faces hatched",
      "type": "boolean"
    },
    "hidden": {
      "description": "Hidden on the sheet (kept with its annotations and links, not drawn, exported or printed), or shown again",
      "type": "boolean"
    },
    "hidden_placements": {
      "description": "The bodies and components this view alone hides, all of them (an empty list shows them all again); each must be in the view",
      "items": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "The body (F2.b0)",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path that places the body (O1/O4); alone, the component there with everything it places, bodies added later too",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "hide_placements": {
      "description": "Bodies and components hidden in the view, or in the views in_views says; they stay in its Bill of Materials",
      "items": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "The body (F2.b0)",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path that places the body (O1/O4); alone, the component there with everything it places, bodies added later too",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "in_views": {
      "default": "this",
      "description": "The views hide_placements and show_placements change: this view alone, every view of the drawing that draws what is named (on all its sheets), or all of them but this one; one undo step",
      "enum": [
        "this",
        "all",
        "others"
      ],
      "type": "string"
    },
    "inherit_breaks": {
      "description": "Inherit Break of a projected view in line with its parent: on, its own breaks across the shared axis give way to the parent's; off, the parent's bands it took stay as its own",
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
      "description": "A section's, a detail's or an auxiliary view's letter",
      "type": "string"
    },
    "letter_move": {
      "description": "A section's letter on its parent's cutting line moved on the sheet by `by` (mm): end 0 the one at the line's start, 1 at its end; the other letter stays; a detail's one letter beside its circle and an auxiliary view's behind its viewing arrow are end 0",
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
      "description": "A section's letter put back behind its arrow: 0 the one at the line's start, 1 at its end; a detail's letter 0, back beside its circle",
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
      "description": "A base, projected or auxiliary view's local sections, all of them (an empty list removes them)",
      "items": {
        "additionalProperties": false,
        "description": "A local section of a base, projected or auxiliary view (an in-place cut): what lies inside the closed boundary and less than depth behind the front of what the view shows goes, the cut faces within the boundary hatched",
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
      "description": "How far it is turned on the sheet, degrees counter-clockwise; a model space view by quarter turns only, its 2D drafting and frame with it",
      "type": "number"
    },
    "scale": {
      "description": "\"1:2\", \"2:1\", an architectural scale (\"3/4\\\" = 1'\", \"5/8\\\" = 1'\", \"1 1/2\\\" = 1'-0\\\"\"; its label and the title block then write it so) or a positive number; \"parent\" for its parent's; \"sheet\" for the sheet's, the first base view's, which it then follows (not for that view itself; a linked design's view takes neither it nor \"fit\"); \"fit\" for one that fits the sheet (a base view's)",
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
    "show_placements": {
      "description": "Hidden bodies and components shown again, a component with what is hidden within it",
      "items": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "The body (F2.b0)",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path that places the body (O1/O4); alone, the component there with everything it places, bodies added later too",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "show_zone": {
      "description": "Show Zone in Label, of a section or a detail view (others are refused): its label also names the sheet and the zone of its line's middle or its circle's center on its parent view, DETAIL A (4:1) (SHEET 1 A2), while the frame of its parent's sheet has zones",
      "type": "boolean"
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
      "description": "Thread Symbols: its threads drawn by the drawing convention (on) or as their edges show them (off); the view's own, kept through style and orientation changes",
      "type": "boolean"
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
| `edit_drawing_view` | `drawing`, `view`, and what changes ([Views](#views)): `place` or `move`, `scale`, `style`, `label`, `label_offset`, `label_move`, `rotation`, `aligned`, `hidden`; a base view's `direction`, `camera`, `frame`, `subject`, `explode` and `warn_out_of_date`; a projected view's `side` and `inherit_breaks`; `letter`, `letter_move`, `letter_reset`; a section's `hatch`, `flip`, `bounded`, `depth` ([Section Depth](#section-depth)), `section_type`, `placement`, `line`, `path`, `cut`, `arrow_move` and `arrow_reset` ([Section views](#section-views)); a detail's `center` and `radius`; `breaks`, `add_break`, `edit_break` ([Breaks](#breaks)); `local_sections`, `add_local_section`, `edit_local_section`, `local_section_depth`, `remove_local_section` ([Local sections](#local-sections)); a Flat Pattern view's `bend_notes` and `flipped` ([Flat Pattern views](#flat-pattern-views)); `center_marks`, `retrieved_dimensions`, `model_annotations`, `thread_symbols`; `hide_placements`, `show_placements`, `in_views`, `hidden_placements` ([Bodies and components hidden in a view](#bodies-and-components-hidden-in-a-view)). A cut sheet's part takes `place`, `move` and `rotation` only, a linked drawing view `place`, `move`, `scale` and `hidden` only | `drawing`; undo step `Move view 3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1` (other steps are named where their fields are described) |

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

### Drawing settings > Labels and letters of views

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
and `Reset a letter of view <id> of <drawing>`. A detail's one letter and
an auxiliary view's are `end` 0 ([Snap to Grid](#snap-to-grid),
[Auxiliary views](#auxiliary-views)); any other view is refused (`only a
section, a detail or an auxiliary view has a letter to move`), and `end` 1
on a detail or an auxiliary view (`a detail has one letter, the first`). A
file is refused whose view keeps letter offsets and is not a section, a
detail or an auxiliary view (`only a section view has letters on a cutting
line`), or whose detail or auxiliary view has a second offset (`a detail
has one letter`, `an auxiliary view has one letter`). The `drawing` query
lists each section view's `letter_offsets` and, on the sheet drawn, its
`letter_boxes` (each letter's box on the sheet, the line's start's first)
for a drag. Print and every export draw the same composed sheet
(`compose::section_letters`).

Code: `DrawingDefaults::label_height` and `DrawingView::letter_offsets`
in `core/model/src/drawing/def.rs`; `PlacedView::label_group`,
`section_letters`, `section_letters_at`, `section_letter_box`,
`SectionMark::letter_offsets` and `detail_circle` in
`core/model-drawing/src/compose.rs`; `edit_drawing` and
`edit_drawing_view` in `core/model-api/src/drawings.rs`;
`core/model-api/src/drawing_spacing.rs`. Tests:
`core/model-tests/drawing-views/src/label_height_tests.rs` (5 mm while
unset; 3.5 mm for a section's label and letters and a detail's label and
letter, saved, undone and redone; a 12 mm label 16 mm under its view and
its letters moved behind their arrows; dragged labels keeping their
offsets; heights out of range refused),
`core/model-tests/drawing-views/src/section_letter_tests.rs` (each letter
alone, reset, the parent moved, flipped, saved and reopened, the letters'
gap, a half section's mark, new sections along their line). The panel:
[app/COMMANDS.md](../../../../app/COMMANDS-3.md#drawing-center-line-ends-section-letters-and-drawing-settings-mitcad3466-github-1169).

## Views

- `show_zone` (Show Zone in Label, `edit_drawing_view` only) of a section or
  a detail view: its label also names a sheet and a zone ([A sheet's
  zones](#a-sheets-zones)).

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

**Editing a view.** `edit_drawing_view` takes `place` (the anchor's new
place) or `move` (`[dx, dy]`, a drag), `scale` (`"parent"`: the parent's
again; a base view, which has no parent, takes the one that fits the
sheet, as `"fit"` does; `"sheet"`: the sheet's), `style`, `label` (`""`: the default), a base
view's `direction`, `subject`, `frame`, `camera` and `explode`, a
projected view's `side`, a section's `letter`, `hatch` and `flip`, a
detail's `center` and `radius` (on the sheet) and `letter`, `breaks`
(all of them, `[]` none), `add_break` and `edit_break`, `inherit_breaks`,
`rotation`, `aligned`, `hidden`, `thread_symbols`, a section's or a
detail's `show_zone`, a Flat Pattern view's
`flipped` and `bend_notes`, and `warn_out_of_date`. A view that moves
takes the views that come from it on its sheet along. Undo step `Move view
3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1`.

### Views > Base views

**A drawing keeps what was put into it.** Visibility in the 3D view
decides nothing a view draws: a view placed with the whole component
(`design`, the default) records the bodies shown at that moment, each
with its occurrence (none for the component's own bodies), so hiding or
showing in the 3D view later does not change it and a component added
later does not appear in it; more comes in only by editing the view
(`edit_drawing_view` with `subject`: the application's Shows list).
`edit_drawing_view` with `"subject": {"type": "design"}` records what
the 3D view shows then (the application's Update from Model; undo step
`Update view 1 of Drawing1` when nothing else changes), without what was
taken out of the view on purpose ([Out-of-date views](#out-of-date-views)).
With nothing of the component shown, placing or updating such a view is
refused (`nothing of the design is shown in the 3D view: show what the
view is to draw, or choose its bodies`; a component's name in place of
"the design"), and when what is shown is all taken out on purpose an
update is refused (`view 1 leaves out everything the 3D view shows: check
what it is to show in its Shows`); the view keeps its subject. Its
projected, section and detail views follow, as they show their parent's
subject.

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

### Views > Linked drawing views

`edit_drawing_view` of a linked view takes `place`, `move`, `scale`
(`"parent"`: its own drawing's) and `hidden`; any other field is refused
("view N is a view of a linked design's drawing: it is moved, scaled,
hidden or deleted here, and edited in its own drawing").
`delete_drawing_view` deletes it alone. Neither touches the linked
design.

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

### Views > Breaks

A break: `{"direction": "horizontal" | "vertical", "from": [x, y], "to":
[x, y], "gap": 6}`, two sheet points whose coordinates along the view's x
(horizontal) or y (vertical) bound the band taken out; the two sides
close up to `gap` millimetres of paper with a break line at each. A break
is its own view's: the views in line with it keep their length.
`edit_drawing_view` takes `breaks` (all of them, `[]` none) and
`add_break`; overlapping breaks are refused.

**A break's sides by number.** `edit_drawing_view` takes `edit_break`:
`{"index": n, "from": mm, "to": mm, "gap": mm}`, the view's own break at
that index (in `breaks`) with what is given changed: `from` and `to` in
view millimetres along its direction (the model's millimetres from the
component's origin as the view sees it, the same numbers in views in
line with each other), `gap` paper millimetres. Refused: an index it does
not have (*the view has no such break*), `from` not before `to` (*a
break's start lies before its end*), a negative gap, and, by the
drawing's check, a band that overlaps another (*its breaks overlap*).

- `edit_drawing_view` takes `inherit_breaks`: `true` drops the view's own
  breaks across the shared axis (the parent's take their place); `false`
  keeps the parent's bands it took as its own, so that the view looks as
  it did until they are edited or removed. An `add_break` or `breaks`
  across the shared axis of a view that inherits turns it off the same
  way (the parent's bands it took kept as its own, unless `breaks` gives
  them all again), so that the Break tool works on it as on any view;
  asked together with `inherit_breaks: true`, it is refused (*a view with
  Inherit Break on takes its breaks across this direction from its
  parent, not breaks of its own*). A view without the field in the design
  file has it off and keeps its full length. It does nothing while the
  view is out of line (`aligned: false`, turned on its own); its own
  breaks then are all it has.

### Views > Views turned on the sheet

`edit_drawing_view` takes `rotation`: how far the view is turned on the
sheet, degrees counter-clockwise (normalised to -180 to 180), about the
middle of its box, which stays where it is. Refused for a detail, which
turns with its parent (`a detail turns with its parent: turn its
parent`; a design file with a turned detail: `a detail turns with its
parent`). Its x axis turns the other way about its direction to the eye
(`DrawingSheet::axes`); a view from it takes its parent's axes as
turned, so a projected view looks from its side of the turned view, and
a projected view turned on its own is not kept in line with its parent.
An isometric view stays pictorial however it is turned. A model space view
turns by quarter turns only, about its frame's middle, with the 2D
drafting it shows and its frame
([the model space on a sheet](drafting.md#2d-drafting-the-model-space-on-a-sheet)).
The `drawing`
query gives each view's `rotation`; files its `rotation` (left out when
0). The view's group keeps its direction's id (`view-front`).

### Views > Out-of-date views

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
  that one only). A view without a scope takes one then, its bodies
  reviewed: what is not in it is out on purpose (known, when the 3D view
  hides it), so nothing omitted is guessed. A view of chosen bodies stays
  one.

- `edit_drawing_view`'s `warn_out_of_date` (Warn When View Is Out of
  Date, a whole component's view only; others are refused: `only a base
  view placed with the whole design or component warns when it is out of
  date: update it from the model first`): `false` keeps the view off the
  sheet's marks, its panel's warning and its tab's summary; the query
  still reports it.

### Views > Hidden views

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
The design file writes `"hidden": true` on them (left out when shown); a
MitCad version without the field refuses such a file.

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

- **Its bend lines** are drawn on the blank as thin lines: an up bend
  (its inside on the side the pattern is seen from) long dash dotted
  (`chain`), a down bend long dash double dotted (`phantom`), each piece
  of a bend's centre line (a bend cut across has one each side); a kerf
  bend, whose slits stand for its line, has none (as the cut sheet draws
  it). Each carries its note beside its middle, along it and read from
  the left or from below: the direction, the angle without its sign and
  the inside radius in the sheet's unit, the bend table's values (`UP 90°
  R3`). `edit_drawing_view` with `"bend_notes": false` (or `true`) turns
  the notes off (or on); on a view that is no Flat Pattern view it is
  refused (`only a Flat Pattern view has bend notes`).

### Flat Pattern views > Flip: the other side of the blank

A Flat Pattern view may show its blank seen from the other side of the
body's Seen From: `"flipped": true` in its subject, given when it is
placed or set with `edit_drawing_view`.

```json
{"cmd": "add_drawing_view", "drawing": "D1", "type": "base",
 "subject": {"type": "flat_pattern", "body": "F3.b0", "flipped": true},
 "at": [300, 150], "scale": "1:1"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "flipped": false}
```

- Off unless set; the design file writes it only when it is on, so a
  view without it follows the body's Seen From. `flipped` false follows
  it again. `edit_drawing_view` with `flipped` on any other view is
  refused in words ("only a Flat Pattern view can be flipped"). (The
  section's `flip`, which turns a section round, is another field.)

### Flat Pattern views > What a view keeps follows its blank

**The other side.** A Flat Pattern view turns to the other side of its
blank when its Flip changes (`edit_drawing_view` `flipped`) and when the
Seen From of the body it shows changes (`set_flat_pattern`
`reference_side`). It then looks along the reversed eye with its x axis
reversed, and every point of the blank lies at its mirror image in the
view's coordinates (about the view's origin, which stays at the view's
place). What the view keeps in its coordinates follows, so that it stays
on the same features:

- each detail view of it keeps enlarging what it enlarged: its circle's
  centre (in the view's coordinates) is mirrored; the detail's own place
  on the sheet stays;

- its breaks (and its details') take out the mirrored band;

- each annotation of the view and of its details keeps its picks (model
  topology of the developed blank and bend lines, found again on the
  other side with the same names and values) and its places are
  mirrored: where a leader's pick was clicked (`at`); a note's, a datum
  label's, a feature control frame's, a surface finish symbol's, a
  balloon's, a weld symbol's, an edge break symbol's and a hole callout's
  text (or circle, or reference line) moves to the mirrored place by its
  arrow; a dimension's line and text go to the mirrored places on the
  features (its text on the same side of its line), a horizontal or
  vertical dimension measuring along the mirrored direction (an ordinate
  with `turn` 180, so that it gives the same value); a surface finish
  symbol's rotation is mirrored and it stands on the other side of its
  pick's own direction; a center mark's ends moved by hand swap left and
  right. A dimension's line or text at its default place stays at its
  default place; tables stay where they are on the sheet;

- what is drawn in the view and in the views from it, and their local
  sections, are mirrored with the projection: a line's ends and a hatch's
  place are mirrored; an arc lies about its mirrored centre and runs
  counter-clockwise from where its end went to where its start went (its
  references of the centre, the start and the end with them); a text's
  letters still read from left to right: its letters' box lies about the
  mirrored middle of its box (its first line starting where that puts
  it); a local section's corners and sides are mirrored, each side still
  starting where the one before it ends, a sketched one staying linked to
  the lines and arcs it runs along; its depth stays: it cuts as deep from
  the side the view looks from.

### Section views > The cutting line

**Editing a section's line and arrows.** `edit_drawing_view` on a section
takes:

- `line: [[x, y], [x, y]]`: its line drawn again straight (sheet points on
  the parent); `path` (with `cut`, the section's own kind, or `offset` when
  left out): drawn again with more legs; an offset path is squared along
  its line as it runs. The view keeps its id, letter, label, hatching,
  details and annotations (picks that are gone are broken); it keeps
  looking the way it looked (its new normal on its old normal's side), and
  its letters and arrows keep their offsets. Undo step `Edit the section
  line of view N of D`.

- `arrow_move: {"end": 0 | 1, "by": mm}`: an arrow moved along its end leg
  on the sheet (away from the view positive), its letter following; never
  closer than the end of the cut (`-ARROW_REACH`). `arrow_reset: 0 | 1`
  puts it back. Kept in the view's `arrow_offsets` (sheet mm, the line's
  start's first; left out when both are zero); nothing is projected again.
  Undo steps `Move an arrow of view N of D`, `Reset an arrow of view N of
  D`. Refused on other views (`only a section view has arrows on a cutting
  line`); an auxiliary view's viewing arrow takes the same fields with end
  0 ([Views](#views)).

- `flip`: a section with a path keeps its corners, letters and arrows at
  their own ends; a straight one swaps them.

### Section views > A section limited to its line

`edit_drawing_view` takes `bounded` (true or false) for a section that has
its line on a parent (`view 3 has no line on a parent view to limit its
section to` otherwise); any other view refuses it (`view 1 has no section
line`). The `drawing` query gives a section's `bounded`. A section without
a parent (an export's) cannot be limited.

### Section views > Cross-sections

- `edit_drawing_view` takes the same two fields and changes the view in
  place (one undo step): its letter, line, hatching and annotations stay.
  `"section_type": "view"` makes a revolved section removed again;
  `"placement": "revolved"` makes the section a cross-section. A removed
  section made revolved goes onto its line; a revolved one made removed
  goes beside its parent as a new section would; a revolved section whose
  line is drawn again (`line`) is centred on it again. Another kind of
  view refuses them (`view N has no section type`).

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

### Local sections > Adding and editing local sections

`edit_drawing_view` takes:

- `add_local_section: {"boundary": [[x, y], …], "depth": d}`: the
  boundary's corners as sheet points (at least three, the last not
  repeated, its sides not crossing, enclosing an area), `depth` model mm
  above 0. Kept in the view's own coordinates, so it moves, scales and
  turns with the view (a turn on the sheet turns it), and follows the
  model. Its other fields: `shape`, `sketch_at` or `sketch`
  ([Boundaries](#boundaries)) and `depth_from` ([A local section's picked
  depth](#a-local-sections-picked-depth)).

- `local_sections: [ … ]`: all of them, in the same form (an empty list
  removes them).

- `local_section_depth: {"index": k, "depth": d}`: the `k`-th one's depth;
  a depth pick it had is given up.

- `remove_local_section: k`: the `k`-th one taken out.

- `edit_local_section: {"index": k, …}`: the `k`-th local section changed
  in place, what is left out kept:
  - `boundary` with `shape`, or `sketch_at`, or `sketch` (as
    `add_local_section` takes them): its boundary drawn again; its depth
    value and its depth's pick kept. `shape` alone: the same corners run
    another way (not to or from `sketched`).
  - `depth`: its depth value.
  - `depth_from`: a new pick; `null` gives the pick up (the depth value
    cuts again).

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

### Shaded drawing views > Shaded views without their edges

```json
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1,
 "style": {"shaded": true, "tangent_edges": false, "edges": false}}
```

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

### Picks on drawing views > Where a Break's clicks snap

Without `break` the query answers as for any click. A break added
(`add_break` or `breaks` of `edit_drawing_view`) without a `gap` whose two
sides are those of a band of its parent's (within 1e-6 mm) takes that
band's gap, so the two views keep the same length ([Breaks](#breaks)).

### Snap to Grid > What `drawing_snap` snaps

The commands place exactly where they are told; the `drawing_snap` query
([Dimension spacing](drawing-annotations.md#dimension-spacing)) says where
a placing click or a drag snaps. While the drawing's `snap_grid` is on and
the query is not `free`:

- `edit_drawing_view` with its `move`: the view's place to the nearest
  point of the sheet's grid; a view aligned with its parent only along
  its parent (its other coordinate as dragged: the command keeps it in
  line); a linked drawing view's place too. Answer: `{"move", "snapped",
  "grid"}`; while Snap to Grid is off or `free`, the move as given with
  `"snapped": false`. A view that is not there is refused.

Several selected items dragged together are moved by one snap, the one of
the item the drag starts on: the application asks `drawing_snap` for that
view's or annotation's `move` and gives the answer's `move` to every
`edit_drawing_view` and `edit_drawing_annotation` of the selection (an
annotation whose view moves with the selection keeps its place on its
view's grid and is not asked).

### Snap to Grid > Labels and letters moved

A section's label (`SECTION A-A`), a detail's (`DETAIL B (2:1)`) and any
view's own `label` is drawn under the middle of the view's box, moved by
the view's `label_offset` (sheet mm), which `edit_drawing_view` sets:
`label_move` (a drag: added to it) or `label_offset` (where it goes; `[0,
0]` puts it back under the view; undo step `Move the label of view 2 of
Drawing1` when nothing else changes). The offset is from the label's own
place, so it moves with the view. The `drawing` query lists each view's
`label_offset` (null when it was not moved) and, on the sheet asked for,
its `label_box` (on the sheet, where the application starts a drag) and
`label_at`: the label's anchor (the middle of its text's baseline, moved
by its `label_offset`). Files: a view's `label_offset`, left out when
none.

A detail's letter beside its circle on its parent is moved on its own as
a section's: `edit_drawing_view` takes `letter_move` with `end` 0 and
`letter_reset` 0 on a detail view (undo `Move a letter of view 3 of
Drawing1`, `Reset a letter of view 3 of Drawing1`); kept in its
`letter_offsets`' first (the second stays zero), from its place up and
right of the circle, so that it follows the circle when the circle or the
parent moves; saved with the drawing. Its `letter_boxes` has one box.
Refused in words: end 1 (`a detail has one letter, the first`), a view
without a letter to move (`only a section, a detail or an auxiliary view
has a letter to move`); a file with a detail's second offset not zero: `a
detail has one letter`. The `drawing` query's views on the sheet asked for
give `letter_at`: a section's two letters' anchors (the line's start's
first, as `letter_boxes`) or a detail's one letter's (`[[x, y]]`, the
start of its text's baseline). A drag snaps by asking `drawing_snap` the
`point` for the anchor plus the drag and sending the difference as
`label_move` or `letter_move`'s `by`.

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

## A point sliding along a line

The application asks it for a section's line on the sheet's grid, near no
point of its parent: an end turned onto a multiple of 45 degrees from the
corner before it (`slide` the line's direction), an offset section's end
along its leg and a leg's middle across the leg; a point of the line that is
not turned asks without `slide`. `add_drawing_view` and `edit_drawing_view`
take the section's `line` or `path` exactly as given.

## Bodies and components hidden in a view

`edit_drawing_view` takes, beside its other fields:

| Field | |
|---|---|
| `hide_placements` | what to hide: a list of `{"body": "F2.b0", "occurrence": "O1"}` (a body where that occurrence path places it; a body of the drawing's own component without `occurrence`) and `{"occurrence": "O2"}` (all the occurrence places) |
| `show_placements` | what to show again, named the same way; an occurrence with what is hidden within it |
| `in_views` | the views these two change: `"this"` (the view named; as when left out), `"all"` (every view of the drawing, on all its sheets, that has what is named) or `"others"` (all of them but the view named) |
| `hidden_placements` | instead of the three: all the view hides (`[]` shows everything again: Show All) |

```json
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "hide_placements": [{"occurrence": "O2"}], "in_views": "others"}
→ {"drawing": "D1", "view": 2, "hidden_placements": [], "changed_views": [1, 3]}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1, "show_placements": [{"occurrence": "O2"}]}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 3, "hidden_placements": []}
```

The answer has the list of the view named (`hidden_placements`) and the
views changed (`changed_views`). The command is one undo step: `Hide a
component in view 2 of Drawing1`, `Hide a body in all views of Drawing1`,
`Hide a component in all views but view 2 of Drawing1`, `Show a component in
view 2 of Drawing1`, `Show all bodies and components in view 2 of Drawing1`;
nothing changed, no step. An occurrence hidden takes the place of what the
view hid within it.

## A sheet's zones

**The zone in a label.** `edit_drawing_view` takes `show_zone` (bool, off for
a new view) of a section or a detail view; another view is refused. Its label
then ends with the sheet's number and the zone its mark is in on its parent
view, a detail by its circle's center, a section by the middle of its line as
drawn: `DETAIL A (4:1) (SHEET 1 A2)`. A label of its own (`label`) gets it
too. It is worked out whenever the sheet is drawn, so it follows the parent,
the circle and the line; a mark outside the frame is in the nearest zone. The
label stays as it is without zones on the sheet and while the parent is
hidden, as is a linked drawing view's. The `drawing` query lists each view's
`show_zone` and, on the sheet drawn, its `zone` (`"A2"`, null when its label
names none); its `label` is without the zone.

```json
{"cmd": "edit_drawing_title_block", "drawing": "D1", "zones": true,
 "title_block": {"width": 180, "height": 36}}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 3, "show_zone": true}
```

Code: `ZoneGrid` in `core/model/src/drawing/zones.rs`,
`SheetTemplate::zones_shown`, `DrawingView::show_zone`,
`DrawingSheet::zone_grid`, `DrawingSheet::zone_at`,
`DrawingSheet::label_in_zone`; `zones` in
`core/model-drawing/src/template.rs`, `section_middle` in
`core/model-drawing/src/compose.rs`; `label_zones` in
`core/model-api/src/drawing_view_zones.rs`. Tests:
`core/model-tests/drawing/src/zones_6959_tests.rs`,
`core/model-tests/drawing/src/zone_apart_7114_tests.rs`. The application:
[app/command-notes/drawing-zones.md](../../../../app/command-notes/drawing-zones.md).

## The scale that fits the sheet

**A base view** (`add_drawing_view`, `edit_drawing_view`): the largest at
which the box of what it draws takes at most two fifths of the sheet's area
for views each way; when none does, the largest at which it fits in that
area. The box is of the bodies the view shows, without those it alone hides,
at their places in its explode view and in the frame it is oriented in. A
body without a size (empty, or unbounded) counts for nothing. A view that
draws nothing keeps the scale it has. The lines of an unbounded body that
have no end are not drawn, in any view.

```json
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1, "scale": "fit"}
→ {"drawing": "D1", "view": 1, "warnings": ["at 1:1 the views do not fit on the sheet"]}
```

Code: `view_scale`, `layout` and `without_unbounded` in
`core/model-drawing/src/compose.rs`;
`box_fitting_scale` in `core/model-api/src/drawings.rs`. Tests:
`core/model-tests/drawing/src/fit_scale_6948_tests.rs`.

## Section Depth

| `depth` | Set by | What it does |
|---|---|---|
| model millimetres | `add_drawing_view` (`section`) | the new section view shows what lies within it behind the cut |
| model millimetres | `edit_drawing_view` | sets it; one undo step, `Edit view 3 of Drawing1` |
| `{"leg": k, "to": [x, y]}` | `edit_drawing_view` | as far as the sheet point on the parent lies behind the plane of the cutting line's leg `k` (0 the first, and a straight line's only one): the depth line dragged |
| `null` | `edit_drawing_view` | removes it |

```json
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "depth": 20}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "depth": {"leg": 0, "to": [231.5, 150]}}
```

Refused: a depth not above 0 (`a section's depth is more than zero`, also of
a point on the cut or in front of it), one for a cross-section (`a
cross-section shows nothing behind its plane: only a section view has a
depth`), for a view that is no section (`view 1 has no section depth`), and
a leg the line does not have. A section view with a depth made a
cross-section keeps it unused, and shows it again as a section view.

## Views at the sheet's scale

The sheet's scale is its first base view's (on a sheet without one, its
first view's that is not a linked drawing's): what the title block's
`{scale}` gives (`DrawingSheet::title_scale_view`). A view can follow it:

```json
{"cmd": "add_drawing_view", "drawing": "D1", "sheet": 0, "type": "base", "direction": "top", "at": [300, 200], "scale": "sheet"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 2, "scale": "sheet"}
```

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

## Assembly instructions

A step none of whose parts' lines its picture shows, because they are behind
what is in place, is in the result's `warnings` with its number and name.
`edit_drawing_view` with another `direction` turns the step's view.

## Annotations on drawing views

**Following the model.** Whenever the sheet is drawn each pick is found
again by its name (`Kernel::edge_geometry`, `Kernel::face_geometry`), so
the annotation follows the model; one that is gone (its body no longer
shown by the view, its edge or face not in the body, a face that is not
round) makes the annotation **broken**: it is not drawn or exported, the
`drawing` query says why and gives it a small box beside its view, and
the sheet's warnings say `annotation 2 on view 3: the face F4:side(c1) of
Body1 is gone`. Paths and names of picks follow the design: an
occurrence moved to another parent takes the picks' paths along, a
component's copy maps its drawings' picks (bodies, occurrences, the
features in edge and face names), and a component's drawing refuses a
move of an occurrence out of it. A view's deletion takes its annotations
along. A view turned in its own plane (`edit_drawing_view`'s `rotation`)
turns its annotations with it (where a leader was clicked, a leader's or
a circle's text from its point; a horizontal or vertical dimension keeps
measuring along the same direction of the model: a quarter turn makes a
horizontal one vertical or the other way, another angle keeps its
`turn`, degrees, in the file; setting a dimension's `along` drops its
`turn`); a view that looks another way keeps its annotations on their
picks, broken where the view no longer sees them ([Drawing defaults,
sketches, patterns and turned
views](drawing-views.md#drawing-settings)).

### Drawing annotations' commands and queries > `drawing_snap`

| Query | Fields | Result |
|---|---|---|
| `drawing_snap` | `command`: an `add_drawing_annotation` with its `at`, an `edit_drawing_annotation` with its `move`, an `add_drawing_view` with its `at` or an `edit_drawing_view` with its `move` or its `arrow_move` ([Snap to Grid for views and arrows](#snap-to-grid-for-views-and-arrows)); or `point`: `{"drawing", "at": [x, y], "view"?: id, "along"?: "x" \| "y", "slide"?: [dx, dy]}` ([A point sliding along a line](drawing-views.md#a-point-sliding-along-a-line)); `free` (false): placed as given, only the result's description | `at` (a new one) or `move` (a drag): the snapped place, or the one given; `snapped`; what that place gives (below) |

#### Drawing annotations' commands and queries > `drawing_snap` > Snap to Grid

While the drawing's `snap_grid` is on ([Snap to Grid on a drawing's
sheets](drawing-views.md#snap-to-grid):
the step `grid`; the sheet's grid through the sheet's lower left corner,
a view's through its `place`) and the query is not `free`:

- `edit_drawing_view` with its `move`: the view's place to the nearest
  point of the sheet's grid; a view aligned with its parent only along its
  parent (its other coordinate as dragged: the command keeps it in line);
  a linked drawing view's place too. Answer: `{"move", "snapped",
  "grid"}`; a view that is not there is refused.

While Snap to Grid is off or the query is `free`, the place as given with
`"snapped": false` (the spacing snap of dimensions and the leader's 45
degree snap still apply while Snap to Grid is off). Several selected items
dragged together are moved by one snap, the one of the item the drag
starts on: the application asks for that view's or annotation's `move`
and gives the answer's `move` to every `edit_drawing_view` and
`edit_drawing_annotation` of the selection (an annotation whose view moves
with the selection keeps its place on its view's grid and is not asked).
Tests: `core/model-tests/drawing-views/src/grid_snap_tests.rs` (a view
dragged lands its place on a 5 mm point, free and off as dragged; a
projected view snaps along its parent only and stays in line; a
dimension's line and text, and a note's text, land on the view's grid and
stay on it when the view is dragged onto the sheet's grid; a text on the
sheet snaps to the sheet's grid), the unit tests of `grid.rs`,
`tools/ui-drawing-snap-grid-test.sh`.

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

- **A viewing arrow's drag**: an `edit_drawing_view` with its
  `arrow_move` (`{"end", "by"}`: a section's arrow, or an auxiliary
  view's viewing arrow, moved along its leg). While Snap to Grid is on
  and it is not `free`, `by` becomes the nearest whole number of grid
  steps (a drag of less than half a step moves it by 0). Answer:
  `{"arrow_move": {"end", "by"}, "snapped", "grid"}`; while Snap to Grid
  is off or `free`, `by` as given and `"snapped": false`. A view the
  drawing does not have is refused (*… has no view N*), as is a `by` that
  is not a number. `move` takes precedence when both are given.

### Cut sheets > Cut sheet parts

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

### Display States > Display States in renders and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

- **Deleting** a state is not refused: the named views drop it (they
  keep their cameras), while the render shots and drawing views keep its
  name and show the design's display. The `delete_display_state` answer
  lists them (`shots`, `drawing_views`) with a warning, each drawing view
  says in its `warnings` that its display state is gone, and
  `mitcad-cli render --shot` warns on stderr. Saving a state of that name
  again, or choosing another state or none (`edit_render_shot` with
  `display_state` null, `edit_drawing_view` with another `subject`), ends
  it. A shot whose state is gone still takes other edits (its camera).

## 2D drafting: the model space on a sheet

**Turned** (`edit_drawing_view` with `rotation`, *Rotate 90° Left* and
*Rotate 90° Right*): the view turns about its place, and with it the
drafting it shows, its frame (as wide as it was high), its annotations
and its drawing sketches, on the sheet, in print and in PDF, SVG, DXF and
DWG files; `drafting_viewport_snap`, `drafting_viewport_curve` and linked
leaders and offsets find the drafting where it is drawn. It turns by
quarter turns only, as its frame stays upright; another angle is refused
in words. A turned view of a file saved before its frame turned with it
gets its frame turned when the file is opened.
