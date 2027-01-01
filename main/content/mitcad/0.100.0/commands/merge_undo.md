{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "merge_undo",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/merge_undo.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/merge_undo.json)

Commands \> Undo, revisions and the saved state

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/merge_undo.json)

## Native command JSON Schema

Merges the undo steps made since an undo depth into one step with this label. Result: undo\_depth. Its reference: model\_reference \{"command": "merge\_undo"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "merge_undo" ` | Yes |  |  |
| ` depth ` | ` integer ` | Yes | The undo depth before the steps (at most the current depth) | minimum: ` 0 ` |
| ` label ` | ` string ` | Yes | The merged step's label |  |
| ` sketch_steps ` | ` boolean ` | No | True makes the sketch work steps the merged commands recorded one step per sketch (one tool's commands); false leaves them as recorded (a whole sketch edit of several tools) | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "merge_undo",
    "depth": 2,
    "label": "Draw the outline"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Merges the undo steps made since an undo depth into one step with this label. Result: undo_depth. Its reference: model_reference {\"command\": \"merge_undo\"}.",
  "examples": [
    {
      "cmd": "merge_undo",
      "depth": 2,
      "label": "Draw the outline"
    }
  ],
  "properties": {
    "cmd": {
      "const": "merge_undo"
    },
    "depth": {
      "description": "The undo depth before the steps (at most the current depth)",
      "minimum": 0,
      "type": "integer"
    },
    "label": {
      "description": "The merged step's label",
      "type": "string"
    },
    "sketch_steps": {
      "default": true,
      "description": "True makes the sketch work steps the merged commands recorded one step per sketch (one tool's commands); false leaves them as recorded (a whole sketch edit of several tools)",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "depth",
    "label"
  ],
  "title": "merge_undo",
  "type": "object",
  "x-mitcad-restrictions": [
    "The live server makes each model_command call one undo step already.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Undo, revisions and the saved state

| Command | Fields | Result |
|---|---|---|
| `merge_undo` | `depth` (the undo depth before the action, at most the current depth), `label`; optional `sketch_steps` (default true) | `undo_depth`. The undo steps after `depth` become one step named `label`, and the redo steps are dropped; with no step after `depth` nothing changes. The state and its revision stay, unless the merge drops a parameter that a deletion among the steps left (below). Unless `sketch_steps` is false, the sketch work steps the merged commands recorded become one per sketch ([The work steps of a sketch](sketch-geometry.md#the-work-steps-of-a-sketch)); `false` leaves them as recorded (a whole sketch edit of several tools, at Finish Sketch or Cancel Sketch, keeps a work step per tool). A `depth` past the last step is refused: `undo depth 5 is past the last step (3)` |

### Commands > Timeline and parameters

- `delete_feature` refuses while other features refer to the feature
  (`Extrude1 is used by Fillet1; …`); with `"dependents": true` they go
  too (the `dependents` query lists them). A cut whose `cut_scope` only
  excludes the feature's component or body does not refer to it:
  the delete goes ahead, the cut stays, and an exclusion of
  a body the feature made is dropped with an `info` notice.
  A joint that goes as a dependent (one on a face, an edge, a frame or a
  joint origin of what goes) leaves what it placed where it is,
  as `build_remove` and `delete_occurrence` do:
  its sides keep their pose, a move of them on the
  timeline taken into account (`Document::held_placements`), and so does
  every component that other joints, rigid groups, constraints and motion
  links join to them ([What stays when a joint
  goes](assemblies.md#occurrences-and-placements-in-commands)); only the
  joints to what goes are removed, and undo brings back the features,
  the joints and the occurrences' own placements. A free part of a
  flexible occurrence such a joint placed stays as that occurrence's own
  placement of it ([Flexible
  subassemblies](assemblies.md#flexible-subassemblies)). A joint deleted by
  itself (its own `uid`) lets what it placed go back where it was
  placed.
  The parameters the deleted features owned go with them, also when they
  use each other's in expressions, whichever way; one that something left
  uses (a feature, another parameter's expression) becomes a user
  parameter with its expression and value. The same holds for features
  that `delete_occurrence`, `build_remove` or several commands joined by
  `merge_undo` delete ([Merging steps](documents.md#undo-revisions-and-the-saved-state)).
  Tests: `core/model-tests/assembly/src/deleted_together_params_6722_tests.rs`.

### Preview > Several features in one preview

A `preview` of `add_feature` takes `more` (the
application's Fillet and Chamfer on the edges of several bodies, a
feature for each body): further definitions added after `def` in the same
copy of the document, each as its own `add_feature` would add it (into
`component` when given, the active component otherwise), and computed
together, so that the report's `bodies` mark every body the batch changes
and `preview_body_shape` gives each of them. Nothing is committed; OK adds
them as `add_feature` commands of their own, merged into one undo step
(`merge_undo`).

### Commands > Undo, revisions and the saved state

**Merging steps.** One user action is often several commands (a rectangle
snapped to the origin is `sketch.add_point`, `sketch.rectangle` and a
`coincident` constraint; a drag a `sketch.drag` per mouse move). The
caller reads `undo_depth` (`document` query) before the action, runs its
commands and merges them with `merge_undo`, or undoes back to that depth
to take the action back. The library files the merged steps wrote go
with the merged step. MCP's live server makes each `model_command` call
one undo step by itself. Features that several of the merged steps deleted
(the selected features deleted together, a command each) went together:
the own parameter of one that a step left as a user parameter only because
a feature deleted by a later step used it goes at the merge, and the state
gets a new revision then.

- Every accepted command gives the state a new revision, also one that
  recomputes nothing (a rename, a named view); a rejected command, a
  command that changes nothing, a recompute and a preview keep it. Undo
  and redo take back the revision of the state they restore, so undoing
  to the saved state is unmodified again; `merge_undo` keeps the current
  revision, unless it drops such a parameter. A new command after undo
  gets a new revision even when it makes the same definition.
  `update_links` gives a new revision when it takes new bodies (no undo
  step).

- Classes ([Classes of commands and queries](core.md#classes-of-commands-and-queries)):
  `undo`, `redo` and `merge_undo` are model commands; `undo` or `redo` is
  file IO when the state it restores has a sketch text whose font file
  is not stored in the design (computing it reads the font). `mark_saved`
  is file IO; `begin_command`, `restore_command` and `discard_command`
  are internal (the application's own).

### Sketch-wide behaviour > Sketch axes and origin as entities

Constraints and dimensions refer to the sketch's own x and y axes and its
origin through entities that stand for them, made on demand the first
time something refers to them (`sketch.axis`):

- **One of each.** An entity that is there is returned with `"new":
  false`, and nothing changes: no undo step. A new one is one undo step
  `Axis in Sketch1`, and the result has the editing commands' fields
  (`entities`, `status`, …) besides `entity` and `"new": true`. The app
  runs it inside the action that needs it and merges the steps
  (`merge_undo`), so undo takes the axis back with the constraint or
  dimension.

### Sketch-wide behaviour > The work steps of a sketch

- **One go.** `merge_undo` makes the steps recorded after its `depth` one
  step per sketch, as it makes their undo steps one: what sketch mode's
  tools and command panels run as several commands (a projected edge
  chain, a line and the constraints its snaps add, an axis or a body edge
  made for a pick, a trim dragged across several curves) is one step. It
  keeps the first one's id; its kind is the first that is not `project`,
  `axis` or `add_point` (what a tool makes for its inputs), else the
  first one's. That is for one tool's commands: a whole sketch edit of
  several tools, which Finish Sketch and Cancel Sketch make one undo
  step, is merged with `sketch_steps: false` and keeps each tool's step
  as recorded (a Rectangle, an Offset and a Rectangular Pattern stay
  three steps when the sketch is edited again). Steps merged in a saved
  design stay merged.

### Sketch commands > Where a repeated sketch was made

A component placed several times has one set of sketches, which the
application draws at one of its occurrences: where the sketch was made
(app/COMMANDS.md "A finished sketch stays where it was made"). A sketch
whose plane or projections use another component's geometry finds that
occurrence through its links (the timeline's `geometry_links`). For a
sketch without links (on an origin plane, on its own component's face)
the model keeps it, as display state saved with the design:

- An undo step `Place Sketch4` that recomputes nothing, unless nothing
  changes. The application sends it at Finish Sketch before the edit's
  steps are merged (`merge_undo`), so it is part of the edit's one step.

#### 3D sketch commands > Drawing in a 3D sketch > The application's drawing tools

The drawing tools of the application (app/COMMANDS.md "3D sketch drawing
tools") send these commands as an API client would: a Line's typed Offsets
as `offsets` (a field not typed `null`, a typed 0 kept as a driving 0),
Axis and Length as `axis`, `sense` and `length`, Keep Axis as `axis` and
`sense`, Keep Plane as `normal_axis` and `normal_sense`, a snap's source as
`start_source`, `end_source` or `source`; what a curve's command does not
take follows it in the same undo step, merged with `merge_undo` (`Add Line
in 3DSketch1`): an attachment of a spline point or an arc's centre
(`sketch3d.attach`), a relation of a new point with the sketch's own curve
(`point_on`, `midpoint`), an offset typed for an arc's or a spline's point
(`sketch3d.add_dimension` of type `offset` from the point before it). No
command is only the tools'. The 3D Sketch Palette's Text Height is a plain
field that evaluates what is typed once. Tests:
`core/model-tests/api/src/sketch3d_tests.rs`
(`the_drawing_tools_commands_make_one_step_each`: offsets with an explicit
zero, Axis and Length, a free end's two degrees of freedom, a merged Point
on Curve undone as one step, a spline point's offset, a Center Point Arc
with Keep Plane, radius and arc length) and CLI `sketch3d_tools` (the same
on the geometry kernel with a Midpoint snap of a box edge that follows the
box).

#### Feature definitions > construction_plane, construction_axis, construction_point > Points offset from a face and at coordinates

**`coordinates`** (Construct › Points from Coordinates): `x`, `y` and `z`
(mm; `definition.x`, `…y`, `…z`) from the origin of `frame` along its axes.
`frame` is `"origin"`, the component's own origin and axes, or a frame of a
plane datum: a Coordinate System, a joint origin, an origin or construction
plane, a planar face (its origin, its x and y axes, its normal as z). An
axis or anything else is refused. Each point is a feature of its own with
its own `frame` and values; the panel's OK adds its rows as one undo step
(`merge_undo`). Reorient Design turns the values of points in the
component's own frame with its axes, as a Move's X, Y and Z.

### Placement by picked geometry > Gear Pair

The same pair can be made with two `add_feature`s and `merge_undo`
([Undo, revisions and the saved state](documents.md#undo-revisions-and-the-saved-state)):
read `undo_depth`, add the first gear, add the second with `mesh_with`
naming the first, merge back to the depth.

### Annotations on drawing views > Colours, letters and hidden annotations

**Text colour.** What takes a colour and writes a text
(`AnnotationType::takes_text_color`: all but a centre mark, a centreline,
a centre pattern and an edge extension, which are refused one in words:
`a center mark, a centerline or an edge extension writes no text: …`; a
text, a finish symbol and a table on the sheet take one) has its texts'
colour apart from its lines: `edit_drawing_annotation`'s `text_color`,
`auto` (the sheet's ink) or one of the colours above; `null` sets it back
to Same as Color, its texts in its `color`. Stored as `text_color`, left
out for Same as Color, so files saved before read and write the same.
`color` then paints the lines, extension lines, leaders, arrows and a
table's grid, and the texts too while `text_color` is left out: `"color":
"red", "text_color": "auto"` is a dimension or a note with red lines and
arrows and a black text; a table's `text_color` is its cells' texts'.
A colour or a text colour alone (or with `hidden`)
changes nothing else and is one undo step, `Color <kind> <id> of
<drawing>` (a text on the sheet `Color note <id> of <drawing>`, a custom
table `Color table <id> of <drawing>`), without working the view out, so
a broken annotation takes one too; several annotations are coloured or
reset as one step by running one edit each and `merge_undo` (the Drawing
panel's multiple selection, `Set the color of …` and `Set the text color
of the selected annotations of <drawing>`).
The model's annotations a view brings in and the centre marks and
centrelines a view draws by itself are always in Auto. The annotation's
group on the sheet carries it: the `drawing` query's group has `color`
(`#rrggbb`) when it has one and `text_color` (`#rrggbb`, `#000000` for
Auto) when its texts' ink differs from it, the drag preview's group too,
and the query
(with its geometry) lists the palette as `annotation_colors`: `[{"color":
"red", "rgb": "#ff0000", "index": 1}, …]` in the panel's order, `rgb` the
true colour of the standard colour `index` (1 to 6, gray 8). Every writer
starts from that group (`mitcad_model_drawing::sheet::Group::color` for
its lines and arrows, `Group::text_color` for its texts, set by
`Group::paint`): the
SVG writes its lines' `stroke` and its arrows' `fill` in the colour and
its texts' `fill` in the text colour (Auto writes black lines and texts
without a `fill`); the
PDF sets the stroke and fill colour (`RG`, `rg`) before the group and
black again after it, and a text of another ink in a state of its own
(`q … rg … Q`); the DXF puts its lines and arrow outlines on
layers of their own, `<category>_<COLOR>_<pen's layer>`, and its texts on
`<category>_<TEXT COLOR>_TEXT` (on `TEXT` when the text colour is Auto),
with the category from the group's class
(`DIMENSION`, `HOLE_CALLOUT`, `CENTER_MARK` for centre marks, centrelines
and centre patterns; `NOTE` for a leader note and a text, `DATUM`,
`FEATURE_CONTROL_FRAME`, `SURFACE_FINISH`, `WELD_SYMBOL`,
`EDGE_BREAK_SYMBOL`, `BALLOON`, `EDGE_EXTENSION`, `HOLE_TABLE`,
`PARTS_LIST`, `BEND_TABLE`, `CUSTOM_TABLE`), e.g. `DIMENSION_RED_THIN`,
`CENTER_MARK_BLUE_SECTION_LINE`, `HOLE_CALLOUT_GREEN_TEXT`, each layer of
the colour's index and the pen's line type and line weight, the entities
by layer; the DWG writes that drawing, its entities' colours by layer. An
annotation in Auto stays on the pens' layers and `TEXT`. Code:
`AnnotationColor`, `TextColor`, `ViewAnnotation::color`,
`ViewAnnotation::text_color`, `SheetNote::color` (`annotate_def.rs`),
`paint`, `lay_out`, `lay_out_note` (`annotate.rs`), `svg.rs`, `pdf.rs`,
`dxf.rs` (`annotation_layer`), `group_json`, `annotation_colors_json`
(`drawings.rs`), `color_rows` (`drawing_annotations.rs`). Tests:
`core/model-drawing/src/annotation_color_tests.rs` (the groups and the
four writers, the DWG read back, the new kinds and the text colour),
`core/model-tests/drawing/src/annotation_color_tests.rs` (two dimensions
in two colours, a multiple selection set and reset in one step, save and
reopen, a model and a view change, the exported files read back; a
leader note, a text, the symbols, a balloon and each table kind coloured
and set back, red lines with a black text in every writer). The
panel: [app/COMMANDS.md](../../../../app/COMMANDS-3.md#drawing-annotation-colors-mitcad3188).

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through existing commands, with no command of its
own:

- `merge_undo` from the undo depth at the start of the first file makes
  the whole import one undo step, `Import part.ipt` (one file) or `Import
  3 files`; one undo takes every component out again.

### Materials > Material targets

A Material pick on such a component is the bodies' `set_body_material`
commands as one undo step (the application's `merge_undo`); Undo brings
back every earlier assignment and binding. The component's default stays
as it was. A drawing of the component names the materials of the bodies
its views show in the MATERIAL field and `{material}` (`drawing`'s title
fields), so it follows the pick without retyping; a `Material` property
stays the field's override.

## Comments

**Arrays.** Several commands in one array are each their own step, as any
array's; MCP's `model_command` merges an array's steps into one
(`merge_undo`), so an agent's model change and its `address_comment` in
one array undo and redo together.

## 2D drafting: Quick Select and Image Adjust

The Drawing workspace offers Quick Select and Image Adjust as dialogs
too (app/COMMANDS.md "2D drafting: Quick Select and Image
Adjust"); they run the same commands as the command line's `qselect`,
`imageadjust` and `pdfadjust`:

- **Image Adjust** changes the selected images or PDF underlays with
  `drafting_adjust_image` while its values change (the view shows them at
  once), then merges those steps into one with `merge_undo`; Cancel takes
  them back with `undo` (`keep_redo` false).
