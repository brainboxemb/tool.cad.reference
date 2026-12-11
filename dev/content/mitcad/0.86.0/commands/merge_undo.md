{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "merge_undo",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/merge_undo.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/merge_undo.json)

Commands \> Undo, revisions and the saved state

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/merge_undo.json)

## Native command JSON Schema

Merges the undo steps made since an undo depth into one step with this label. Result: undo\_depth. Its reference: model\_reference \{"command": "merge\_undo"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "merge_undo" ` | Yes |  |  |
| ` depth ` | ` integer ` | Yes | The undo depth before the steps (at most the current depth) | minimum: ` 0 ` |
| ` label ` | ` string ` | Yes | The merged step's label |  |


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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Undo, revisions and the saved state

| Command | Fields | Result |
|---|---|---|
| `merge_undo` | `depth`: the undo depth before the action, `label` | merges the undo steps after `depth` into one step named `label` (clears redo), and the sketch work steps they recorded into one per sketch ([The work steps of a sketch](commands-2.md#the-work-steps-of-a-sketch)); `undo_depth`. Refuses a `depth` past the last step |

### Commands > Undo, revisions and the saved state

- Every accepted command gives the state a new revision, also one that
  recomputes nothing (a rename, a named view); a rejected command, a
  command that changes nothing, a recompute and a preview keep it. Undo
  and redo take back the revision of the state they restore, so undoing
  to the saved state is unmodified again; `merge_undo` keeps the current
  revision. A new command after undo gets a new revision even when it
  makes the same definition. `update_links` gives a new revision when it
  takes new bodies (no undo step).

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through the commands that already exist, no command
of its own:

- `merge_undo` from the depth before the first file makes the whole
  import one undo step, `Import part.ipt` (one file) or `Import 3 files`;
  one undo takes every component out again.

## Drawing annotation colors

A drawing's dimension (`linear`, `angle`, `radius`, `diameter`,
`ordinate`), `hole_callout`, `center_mark`, `centerline` and
`center_pattern` take a color of their own: `edit_drawing_annotation`'s
`color`, one of `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`,
`gray`; `null` sets it back to Auto (the sheet's ink). It is stored as the
annotation's `color` (left out for Auto, so drawings written before open
as they were) and listed in the `drawing` query's annotation entries. A
color on another annotation, a text note, or a line, arc or text drawn on
the sheet is refused in words ("only a dimension, a hole callout, a center
mark or a centerline has a color of its own"). A color alone (or with
`hidden`) changes nothing else and is one undo step, `Color <kind> <id> of
<drawing>`, without working the view out, so a broken annotation takes
one too; several annotations are colored or reset as one step by running
one edit each and `merge_undo` (the Drawing panel's multiple selection).
The model's annotations a view brings in and the center marks and
centerlines a view draws by itself are always in Auto.

## Material targets

A Material pick on such a component is the bodies' `set_body_material`
commands as one undo step (the application's `merge_undo`); Undo brings
back every earlier assignment and binding. The component's default stays
as it was. A drawing of the component names the materials of the bodies
its views show in the MATERIAL field and `{material}` (`drawing`'s title
fields), so it follows the pick without retyping; a `Material` property
stays the field's override.

## Several features in one preview

A `preview` of `add_feature` takes `more` (GitHub mitcad/Mitcad#1338: the
application's Fillet and Chamfer on the edges of several bodies, a
feature for each body): further definitions added after `def` in the same
copy of the document, each as its own `add_feature` would add it (into
`component` when given, the active component otherwise), and computed
together, so that the report's `bodies` mark every body the batch changes
and `preview_body_shape` gives each of them. Nothing is committed; OK adds
them as `add_feature` commands of their own, merged into one undo step
(`merge_undo`).

## Construction points offset from a face and at coordinates

**`coordinates`** (Construct › Points from Coordinates): `x`, `y` and `z`
(mm; `definition.x`, `…y`, `…z`) from the origin of `frame` along its axes.
`frame` is `"origin"`, the component's own origin and axes, or a frame of a
plane datum: a Coordinate System, a joint origin, an origin or construction
plane, a planar face (its origin, its x and y axes, its normal as z). An
axis or anything else is refused. Each point is a feature of its own with
its own `frame` and values; the panel's OK adds its rows as one undo step
(`merge_undo`). Reorient Design turns the values of points in the
component's own frame with its axes, as a Move's X, Y and Z.

## The sketch's axes and origin as entities

Constraints and dimensions refer to the sketch's own x and y axes and its
origin through entities that stand for them (mitcad#500), made on demand
the first time something refers to them:

- **One of each.** An entity that is there is returned with `"new":
  false`, and nothing changes: no undo step. A new one is one undo step
  `Axis in Sketch1`, and the result has the editing commands' fields
  (`entities`, `status`, …) besides `entity` and `"new": true`. The app
  runs it inside the action that needs it and merges the steps
  (`merge_undo`), so undo takes the axis back with the constraint or
  dimension.

### Placement by picked geometry > Gear Pair

The same pair can be made with two `add_feature`s and `merge_undo`
([Undo, revisions and the saved state](commands.md#undo-revisions-and-the-saved-state)):
read `undo_depth`, add the first gear, add the second with `mesh_with`
naming the first, merge back to the depth.

## Comments

Several commands in one array are each their own step, as any array's;
MCP's `model_command` merges an array's steps into one (`merge_undo`), so
an agent's model change and its `address_comment` in one array undo and
redo together.

## 3D sketches: `spatial_sketch` and `sketch3d`

**The drawing tools** of the application (mitcad#1525, app/COMMANDS.md
"3D sketch drawing tools") send these commands as an API client would:
a Line's typed Offsets as `offsets` (a field not typed `null`, a typed 0
kept as a driving 0), Axis and Length as `axis`, `sense` and `length`,
Keep Axis as `axis` and `sense`, Keep Plane as `normal_axis` and
`normal_sense`, a snap's source as `start_source`, `end_source` or
`source`; what a curve's command does not take follows it in the same
undo step, merged with `merge_undo` (`Add Line in 3DSketch1`): an
attachment of a spline point or an arc's centre (`sketch3d.attach`), a
relation of a new point with the sketch's own curve (`point_on`,
`midpoint`), an offset typed for an arc's or a spline's point
(`sketch3d.add_dimension` of type `offset` from the point before it).
No command is only the tools'. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`the_drawing_tools_commands_make_one_step_each`: offsets with an
explicit zero, Axis and Length, a free end's two degrees of freedom, a
merged Point on Curve undone as one step, a spline point's offset, a
Center Point Arc with Keep Plane, radius and arc length) and CLI
`sketch3d_tools` (the same on the geometry kernel with a Midpoint snap of
a box edge that follows the box).

## The work steps of a sketch

- **One go.** `merge_undo` makes the steps recorded after its `depth` one
  step per sketch, as it makes their undo steps one: what sketch mode's
  tools and command panels run as several commands (a projected edge
  chain, a line and the constraints its snaps add, an axis or a body edge
  made for a pick, a trim dragged across several curves) is one step. It
  keeps the first one's id; its kind is the first that is not `project`,
  `axis` or `add_point` (what a tool makes for its inputs), else the
  first one's.
