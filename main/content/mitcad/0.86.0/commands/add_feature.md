{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_feature",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_feature.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_feature.json)

## Native command JSON Schema

Adds a feature at the timeline marker (or after/index) and recomputes. Result: uid, name, parameters created. Its reference: model\_reference \{"command": "add\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_feature" ` | Yes |  |  |
| ` def ` | ` object ` | Yes | A feature definition: its type and that type's fields. model\_reference \{"feature": "\<type\>"\} gives a type's fields and an example definition. |  |
| ` after ` | ` string ` | No | Inserted just after this feature instead of at the marker | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` fit_faces ` | ` boolean ` | No | A thread whose faces do not fit it gets them fitted in the same undo step | default: ` false ` |
| ` index ` | ` integer ` | No | Inserted at this timeline position (the number of features before it) instead of at the marker | minimum: ` 0 ` |
| ` name ` | ` string ` | No | The feature's name; default the type's next name (Extrude1) |  |
| ` pieces ` | ` array ` of (` object `) | No | With uid: what the feature remembers of the pieces of its splits, as the design file keeps it (an exported script's split pieces keep their ids) |  |
| ` shared ` | ` string ` | No | With fit\_faces: change a named parameter used elsewhere too (parameter) or give the dimension its own value (own) | enum: ` ["parameter", "own"] ` |
| ` uid ` | ` string ` | No | The feature's uid instead of the next one (an exported script keeps its features' uids); refused when a feature has it, not with fit\_faces | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` def `

- ` type ` — ` string ` (required in this object): The feature type; enum: ` ["sketch", "extrude", "fillet", "chamfer", "shell", "draft", "offset_face", "delete_face", "replace_face", "split_body", "split_face", "construction_plane", "construction_axis", "construction_point", "base", "revolve", "hole", "thread", "rectangular_pattern", "circular_pattern", "path_pattern", "mirror", "combine", "move", "align", "scale", "box", "cylinder", "sphere", "torus", "sweep", "loft", "pipe", "coil", "rib", "web", "component_from_bodies", "move_occurrence", "capture_position", "helix", "joint", "as_built_joint", "joint_origin", "rigid_group", "constraint_set", "placeholder", "pattern_at_points", "sheet_rules", "sheet_face", "sheet_flange", "sheet_bend", "sheet_fold", "sheet_corner_round", "sheet_corner_chamfer", "sheet_unfold", "sheet_refold", "sheet_cut", "remove_body", "sheet_corner_relief", "derive", "derived_part", "bound_length", "sheet_contour", "sheet_perforate", "sheet_convert", "motion_link", "emboss", "bounding_solid", "boundary_fill", "mesh_convert", "patch", "stitch", "thicken", "offset_surface", "ruled_surface", "extend_surface", "trim_surface", "untrim_surface", "unstitch", "reverse_normal", "blend_surface", "boundary_surface", "match_surface", "fair_surface", "plastic_rule", "boss", "lip", "groove", "snap_fit", "rest", "body_transfer", "gear", "move_face", "scale_pattern", "pulley", "printable_bearing", "dogbone", "mortise_tenon", "envelope", "intersection_curve", "spatial_sketch", "flex", "coordinate_system", "helix_curve", "form", "edge_frame", "fill_cavity", "press_pull", "finger_joint", "t_nut_slot", "flat_pack", "panelize", "mesh_decimate", "mesh_repair", "mesh_remove", "mesh_segment", "mesh_fit_surface", "cell_grid", "cone", "end_cap", "isoparametric_curve", "sheet_lofted_flange", "mesh_smooth", "mesh_combine", "mesh_offset", "mesh_align", "mesh_plane_cut", "wood_joint", "sheet_bead", "split_for_bed", "table_pattern", "shaft_spline", "midsurface", "weld", "kerf_cuts", "blend_curve", "sheet_contour_roll", "sheet_extend", "sheet_punch", "sheet_contour_flange", "sheet_corner_seam", "sheet_rip", "keep_pieces", "reference_faces", "reference_edges", "equation_curve", "router_edge", "curve_on_face", "offset_curve", "pocket_insert", "composite_curve", "print_regions"] `

### Structure: ` pieces `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_feature",
    "def": {
      "extent": {
        "distance": 20,
        "type": "distance"
      },
      "operation": "new_body",
      "profiles": [
        {
          "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
          "sketch": "F1"
        }
      ],
      "type": "extrude"
    },
    "name": "Base"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a feature at the timeline marker (or after/index) and recomputes. Result: uid, name, parameters created. Its reference: model_reference {\"command\": \"add_feature\"}.",
  "examples": [
    {
      "cmd": "add_feature",
      "def": {
        "extent": {
          "distance": 20,
          "type": "distance"
        },
        "operation": "new_body",
        "profiles": [
          {
            "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
            "sketch": "F1"
          }
        ],
        "type": "extrude"
      },
      "name": "Base"
    }
  ],
  "properties": {
    "after": {
      "description": "Inserted just after this feature instead of at the marker",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "add_feature"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "def": {
      "description": "A feature definition: its type and that type's fields. model_reference {\"feature\": \"<type>\"} gives a type's fields and an example definition.",
      "properties": {
        "type": {
          "description": "The feature type",
          "enum": [
            "sketch",
            "extrude",
            "fillet",
            "chamfer",
            "shell",
            "draft",
            "offset_face",
            "delete_face",
            "replace_face",
            "split_body",
            "split_face",
            "construction_plane",
            "construction_axis",
            "construction_point",
            "base",
            "revolve",
            "hole",
            "thread",
            "rectangular_pattern",
            "circular_pattern",
            "path_pattern",
            "mirror",
            "combine",
            "move",
            "align",
            "scale",
            "box",
            "cylinder",
            "sphere",
            "torus",
            "sweep",
            "loft",
            "pipe",
            "coil",
            "rib",
            "web",
            "component_from_bodies",
            "move_occurrence",
            "capture_position",
            "helix",
            "joint",
            "as_built_joint",
            "joint_origin",
            "rigid_group",
            "constraint_set",
            "placeholder",
            "pattern_at_points",
            "sheet_rules",
            "sheet_face",
            "sheet_flange",
            "sheet_bend",
            "sheet_fold",
            "sheet_corner_round",
            "sheet_corner_chamfer",
            "sheet_unfold",
            "sheet_refold",
            "sheet_cut",
            "remove_body",
            "sheet_corner_relief",
            "derive",
            "derived_part",
            "bound_length",
            "sheet_contour",
            "sheet_perforate",
            "sheet_convert",
            "motion_link",
            "emboss",
            "bounding_solid",
            "boundary_fill",
            "mesh_convert",
            "patch",
            "stitch",
            "thicken",
            "offset_surface",
            "ruled_surface",
            "extend_surface",
            "trim_surface",
            "untrim_surface",
            "unstitch",
            "reverse_normal",
            "blend_surface",
            "boundary_surface",
            "match_surface",
            "fair_surface",
            "plastic_rule",
            "boss",
            "lip",
            "groove",
            "snap_fit",
            "rest",
            "body_transfer",
            "gear",
            "move_face",
            "scale_pattern",
            "pulley",
            "printable_bearing",
            "dogbone",
            "mortise_tenon",
            "envelope",
            "intersection_curve",
            "spatial_sketch",
            "flex",
            "coordinate_system",
            "helix_curve",
            "form",
            "edge_frame",
            "fill_cavity",
            "press_pull",
            "finger_joint",
            "t_nut_slot",
            "flat_pack",
            "panelize",
            "mesh_decimate",
            "mesh_repair",
            "mesh_remove",
            "mesh_segment",
            "mesh_fit_surface",
            "cell_grid",
            "cone",
            "end_cap",
            "isoparametric_curve",
            "sheet_lofted_flange",
            "mesh_smooth",
            "mesh_combine",
            "mesh_offset",
            "mesh_align",
            "mesh_plane_cut",
            "wood_joint",
            "sheet_bead",
            "split_for_bed",
            "table_pattern",
            "shaft_spline",
            "midsurface",
            "weld",
            "kerf_cuts",
            "blend_curve",
            "sheet_contour_roll",
            "sheet_extend",
            "sheet_punch",
            "sheet_contour_flange",
            "sheet_corner_seam",
            "sheet_rip",
            "keep_pieces",
            "reference_faces",
            "reference_edges",
            "equation_curve",
            "router_edge",
            "curve_on_face",
            "offset_curve",
            "pocket_insert",
            "composite_curve",
            "print_regions"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object",
      "x-mitcad-reference": "model_reference {\"feature\": \"<type>\"}"
    },
    "fit_faces": {
      "default": false,
      "description": "A thread whose faces do not fit it gets them fitted in the same undo step",
      "type": "boolean"
    },
    "index": {
      "description": "Inserted at this timeline position (the number of features before it) instead of at the marker",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The feature's name; default the type's next name (Extrude1)",
      "type": "string"
    },
    "pieces": {
      "description": "With uid: what the feature remembers of the pieces of its splits, as the design file keeps it (an exported script's split pieces keep their ids)",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "shared": {
      "description": "With fit_faces: change a named parameter used elsewhere too (parameter) or give the dimension its own value (own)",
      "enum": [
        "parameter",
        "own"
      ],
      "type": "string"
    },
    "uid": {
      "description": "The feature's uid instead of the next one (an exported script keeps its features' uids); refused when a feature has it, not with fit_faces",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "def"
  ],
  "title": "add_feature",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `add_feature` | `def`, `name` (optional), `component` (optional: a component's uid or name; the active component when left out), `after` or `index` (optional: where in the timeline, see [Adding a feature in the middle of the timeline](commands-2.md#adding-a-feature-in-the-middle-of-the-timeline)); `fit_faces` and `shared` (a thread, at the marker: its faces fitted to it in the same undo step, [Fitting the face to the thread](#fitting-the-face-to-the-thread-mitcad1632)); `uid` (optional: the feature's uid instead of the next one, refused when a feature has it; counting goes on after the larger of the two, [Scripts from the timeline](#scripts-from-the-timeline-mitcad2245)); `pieces` (optional, with `uid`: what the feature remembers of the pieces of its splits, as the design file's `split_pieces`, mitcad#2268) | `uid`, `name`, `parameters` (created); with `fit_faces` `fitted` and `fit_left`; for a new-component operation placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](commands-2.md#design-policy)) |

## Values

- A driven dimension's `reference` in a sketch definition (`add_feature`,
  `edit_feature`: `{"type": "length", "line": "c1", "driven": true,
  "reference": "height"}`) names its reference parameter (mitcad#250): the
  sketch's own reference keeps it; a user parameter becomes the sketch's
  reference (its expression its value until the sketch measures it, the
  reference's comment when it had none), and the ordering rule above
  applies to its uses; anything else is left alone and the dimension gets
  the next free `d<n>`. The .f3d, .ipt and FreeCAD imports give a driven
  dimension the source file's parameter of it this way (a named FreeCAD
  reference constraint's, where the dimension measures the constraint's
  value), and add the sketch without these references when the model
  refuses one.

- **An angle of more than one turn where one turn is the most**
  (mitcad#714) warns: a move's or move face's rotation
  (`transform.angle`), a revolve's angles, a draft's, a chamfer's angle,
  an extrusion's tapers, a hole's taper, countersink and tip angles and a
  construction plane's angle. A JSON number there is radians, so
  `"angle": 90` meant as degrees turns by 5156.6°; the feature succeeds
  with the warning `Move1 angle: 90 is read as radians (5156.6°); write
  "90 deg" for degrees` (in its `warnings`, the timeline's `error`, and
  the `add_feature` or `edit_feature` result's `warnings`), or a failed
  feature's error ends with it. A value that is not a short number in
  radians (`"720 deg"`) says `Revolve1 angle: 720° is more than one turn`.
  Only a number as typed warns, with or without a sign and a unit (`90`,
  `-7`, `"450 deg"`, mitcad#1092): an angle computed from parameters or
  functions (`"d1"`, `"d660 + step"`, `"d1 + 30 deg"`), such as
  construction planes stepping round an axis, may pass a turn without a
  warning. Helices, coils, a sweep's twist and other slots that take several turns
  never warn (`parameters::one_turn_slot`, `recompute::turn_warnings`).

## Feature definitions

The `def` of `add_feature`, `edit_feature` and `preview`, and the `def`
the `feature` query returns. Design files store the same fields with
parameter names. Each type is a module `core/model/src/features/<type>.rs`.
Lengths in millimetres, angles in radians; every length, angle, quantity,
fraction and factor is a value ([Values](#values)).

Shared rules:

- What a feature's panel points out while it is open, but the user
  accepts with the result, is a remark (mitcad#1914): a fillet's or a
  chamfer's tangent chain that stops where other sharp edges meet, the
  edges that continue it left sharp ([fillet](#fillet), `tangent_chain`).
  A remark is no warning and does not count in the feature's `level` or
  `status`: once the feature is accepted nothing in the application marks
  it. Agents keep the fact: each remark is an `info` notice with its
  places, after the feature's other notices, in the `timeline` and
  `feature` queries, a preview's `notices` (without `target`) and the
  results of `add_feature` and `edit_feature`, and its message is listed
  in their `remarks` (the plain words). `design_review` does not count
  it. The command panel shows a preview's `remarks` in its message line
  as information, after its infos; the pointer over the message paints
  their places. Evaluators call `EvalContext::remark` (`warn_notes`
  takes the geometry's); `Kernel::remarks` gives the geometry's with their
  places (`geometry::Shape::remarks`, kept with the feature's result in
  the result store, not in a stored shape).

### Feature definitions > extrude

- `extent`, each with an optional `"taper"` (radians; positive widens the
  profile away from the start: the outside grows and holes shrink):
  - `{"type": "distance", "distance": d}`: one side; negative goes the
    other way;
  - `{"type": "to_object", "object": <object>, "offset": o}`: one side up
    to an object; a positive offset makes the extrusion longer. It goes
    toward the object (mitcad#2118): an object that lies wholly behind the
    start along the direction (after `flip`), and ahead of it the other
    way, is reached the other way, as a cut sketched on a plate's face
    (its normal out of the material) up to the plate's far face; the
    geometry's `extrude_feature` turns it (`turns_to_target`,
    `geometry/src/extrude.cpp`). A start on a plane not parallel to the
    sketch or on a curved face keeps its direction. An object reached
    neither way, in the start's own plane, fails the feature (`the target
    lies where the sweep starts, which leaves it no length`); a target
    plane parallel to the direction too (`the sweep runs parallel to the
    target plane`). Test: `geometry/tests/test_extrude_feature.cpp`
    (`test_to_an_object_behind_the_start`), `cli.extrude_cut_reported`;
  - `{"type": "through_all", "both_sides": false}`: past every
    participant body (all bodies when there are none), one way or both;
  - `{"type": "to_next"}`: one side up to the first face of the
    participant bodies (all bodies when there are none) that each part of
    the profile meets in the extrusion direction, without a pick
    ([Extrude To Next](#extrude-to-next); also a side of
    `two_sides`);
  - `{"type": "symmetric", "distance": d, "full_length": false}`: d each
    way, or d in total (`isFullLength` in .f3d designs);
  - `{"type": "two_sides", "side1": <side>, "side2": <side>}`: side one
    along the direction, side two against it, each `{"type": "distance",
    "distance": d}`, `{"type": "to_object", "object": …, "offset": o}`,
    `{"type": "through_all"}` or `{"type": "to_next"}` with its own
    `"taper"`. A side of distance 0 leaves one side.
    - `"signed": true` (mitcad#765; what the Extrude panel sends, and
      the Surface Extrude panel since mitcad#3614): the
      distances are signed. Side one ends `d1` along the direction and
      side two `d2` against it, so a negative distance ends on the other
      side's side and the solid lies between the two ends only: 50 and
      -30 make a solid from 30 to 50 along the direction that does not
      touch the start, -30 and 50 the same on side two's side. The ends
      must not meet or cross (`d1 + d2 > 0` for two distances, else `the
      two sides overlap: side 1 ends at 50 and side 2 at 50 along the
      extrusion direction …`). A negative distance beside a side up to an
      object or through all cuts that side off where it ends. The side
      that holds the solid keeps its taper, measured from the start as
      without the other side's end (the solid is the part of that side's
      tapered solid past the other end); the short side's taper shapes
      nothing. The cap where the short side ends is named as that side's
      far cap (`start` for side one, `end` for side two), as without the
      sign. Join, Cut and Intersect take the solid as it is. A face
      profile's extrusion (`profile_face`) takes signed distances alike.
    - Without `signed` (designs saved before mitcad#765, the features the
      imports add) the sign of a side's distance does not turn the side:
      each goes its own way by its size (a negative second distance beside
      a side through all reaches that far the other way, as the stored
      designs measure it). `add_feature`, `edit_feature` and their
      previews refuse a negative side distance there, given as a number, a
      parameter or an expression (mitcad#693: `side 2's distance is -5:
      without "signed": true each side of a two-sided extrusion goes its
      own way …`). An edit that keeps a side's negative distance as the
      feature has it passes. Features the imports add keep their negative
      distances, which evaluation takes by their size.
  - A negative taper that leans the sides in until they meet before the
    end of a distance (the profile closes) ends the solid where they
    meet, as the stored designs do: a convex profile of lines closes into
    a pyramid or a ridge, a circle into a cone, and the far end has no cap
    (the volume is the pyramid's or the cone's, not the prism's). A
    profile with holes is its outline's taper less its holes' (each
    leaning the other way, mitcad#235): a ring whose walls a taper leans
    into each other ends where they meet in a ridge, and a round or convex
    hole that a widening taper closes ends in its cone's apex or its
    pyramid's. A profile without
    holes with arcs among its lines that a taper closes is an error (`the
    taper closes the profile`).
  - A taper whose walls meet or vanish partway is resolved (mitcad#1851):
    the section at each height is the profile offset by the height times
    the taper's tangent, its corners mitred, its topology changing on the
    way. A slot or a gap that a widening taper closes fills from where its
    walls meet, a hole it shrinks closes, separate profiles that grow into
    each other merge; a narrow part that a narrowing taper eats away (a
    neck, the strips of a C) ends where its walls meet, the rest going on.
    Built as the prism with (widening) or without (narrowing) the wedge
    each wall sweeps and a pyramid at each corner whose offsets part; the
    leaned walls keep their `side(<curve>)` names. A profile whose walls
    neither meet nor vanish within the extrusion is tapered as before.
    Only a narrowing taper that closes the whole profile before the end
    fails: `the taper closes the whole profile before the end of the
    extrusion; make the angle or the distance smaller`, the heights in the
    error's detail and the profile's edges as its places. A widening
    taper's fuse that comes out with no solid or short of the far end is
    a failed boolean, not a closing (mitcad#3055): it is tried again with
    a small tolerance, else the taper fails as below.
  - A taper the geometry kernel cannot build fails in words (mitcad#1186,
    mitcad#1851): `the taper failed: leaning by … degrees changes the
    profile's shape … mm from the sketch plane, before the extrusion's end
    … mm from it, and the geometry kernel could not build that` where the
    profile offset in its plane (OCCT's offset of the near cap) meets or
    shrinks walls, else `the taper failed: the geometry kernel could not
    lean the profile's walls by … degrees over … mm`. The walls' names
    (`the walls F2:side(c1[…]) and F2:side(c19[…]), 2 mm apart in the
    profile, meet …`) and the kernel's own words go to the error's detail
    only, for agents; the profile's edges are its places. Every "…
    produced an invalid shape" error keeps the checker's findings
    (`BRepCheck_…`) in its detail only.
  - Profiles of hundreds of edges (mitcad#2881, GitHub mitcad/Mitcad#928):
    a widening taper whose walls meet goes through the resolution above,
    whose fuse merges the result's faces. On Linux that merge once ended
    the process (OCCT's library called the application's copy of a
    header function that throws; the port now links OCCT so that each
    library calls its own, [third_party/vcpkg-ports/README.md](../../../third_party/vcpkg-ports/README.md)).
    The Extrude builds valid solids or fails with the taper's error, and
    the application goes on. Test: `cli.taper_many_edges_reported`
    (`tools/cli/taper-many-edges-reported-test.py`, the reporter's two
    outlines of about 300 segments each under `MITCAD_MITCAD_REPORTED`,
    skipped without them): both at 10 mm and 1 degree, two valid solids;
    one outline and both at 100 mm, each previewed and added, valid
    solids no lower than the untapered prism or the taper's error in
    words; also with the AppImage's mitcad-cli (`tools/appimage-test.sh`).
  - A taper works on every curve of a profile (mitcad#1749): splines,
    ellipses and offset curves as well as lines and arcs. Where OCCT's
    draft cannot lean a wall (it leans planes, cylinders and cones only),
    the walls are ruled from the profile to its offset in the sketch plane
    by `d tan(taper)` at the far end (each curve's exact offset, OCCT's
    offset curve), each point of an edge to the point of its offset at the
    same curve parameter. At a sharp corner (a D of a spline and a line, a
    notch where a spline leaves a line) the offsets join as a draft's
    planes meet: where two offsets cross, both end there; where they part,
    each runs on along its end tangent to the mitre where the tangents
    meet, the walls fanning out from the corner to it. Each curve keeps
    one wall named `side(<curve>)`, the caps `start` and `end`, as without
    a taper; holes taper the other way, for every extent with a distance
    and for cuts. A taper that closes the profile before the end fails as
    above (`the taper closes the profile before the end of the extrusion`
    where the offset finds no single loop).

### Feature definitions > hole

- `thread` (a tapped hole): `standard` (`iso_metric` default, `unified`,
  `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper`, `custom`), `designation`, `class`, `right_handed` (default
  true), `modeled` (ISO metric, Unified, tyre valve, forming screw, trapezoidal, custom and NPT only), and `length`, `offset`
  from where the hole's wall starts: the hole's start, or the bottom of
  its counterbore, countersink or counterdrill (the whole wall when left
  out; the drill keeps its `extent`), a modelled thread's `fade`
  ([Thread depth and fade](#thread-depth-and-fade-mitcad3136)), and for a
  modelled thread `radial_clearance` and `flank_clearance`; a custom
  thread's `custom` size and a modelled thread's `starts` ([Custom and
  multi-start threads](#custom-and-multi-start-threads-modelled-trapezoidal-threads));
  as for the [thread](#thread) feature.
  A modelled thread's `ends` (mitcad#1307) as the thread feature's:
  `run_out` runs the grooves out into a countersink's or counterdrill's
  cone that opens away from the thread, `flat` stops them flat with a
  lip at the cone's root. An `add_feature` or `edit_feature` without it
  gives `run_out`, and the design file stores it with every modelled
  thread; a hole's modelled thread in a design file written before it
  existed is read as `flat`, so that the hole keeps its shape and the
  names at its thread's ends (saving writes `flat`). Ignored on a
  cosmetic thread.
  The bore is the size's basic minor diameter (a custom thread's D − 5H/4,
  a trapezoidal thread's D1 = d − P); `diameter` is then ignored.
  A taper pipe thread (`npt`, `iso_taper` `Rc …`; mitcad#733) with
  `"taper": true` keeps `diameter`, the tap drill (the `thread_sizes`
  query's `tap_drill`, the Hole panel's default), and tapers the bore from
  the hole's start: 1:16 on the diameter from its minor diameter at the
  opening, down to where it meets the drilled bore, cosmetic or modelled
  (see [thread](#thread)); `diameter` must then be greater than zero.
  Without `taper` (holes saved before) its bore is the size's minor
  diameter and nothing tapers, as it was, and NPT cannot be modelled.
  Patterns and mirrors of a tapering hole (or of one with a modelled
  thread) copy the hole feature, not only its tool.

### Feature definitions > thread

- `ends` (modelled only, mitcad#1300): `run_out` (the run-outs above)
  or `flat`, the ends as they were cut before: the grooves stop flat at
  every end that is not free (a cone or countersink that opens away from
  the thread too), and no run-out along a chamfer at an end inside the
  face. An `add_feature` or `edit_feature` of a modelled thread without
  it gives `run_out`, and the design file stores it with every modelled
  thread. A modelled thread in a design file written before it existed
  (no `ends`) is read as `flat`, so that a saved design keeps its shape
  and what refers to its threads' ends (a chamfer or fillet on an edge of
  an end, its pieces' names) keeps working; saving writes `flat`, and an
  edit of the thread without `ends` gives it the run-outs. An import sets
  it to what the source program does (mitcad#1302): the `.f3d` import
  `flat` (the file's threads end at their faces' ends and leave a cone's
  lip), the FreeCAD and `.solidcraft` imports `run_out` (their grooves
  run on through a countersink or cone at a face's end). Ignored on a
  cosmetic thread. Versions before mitcad#1300 do not read a design with
  `ends`.

#### Feature definitions > thread > Fitting the face to the thread

A face whose diameter is too far from the thread's (the first warning
above) is fitted by changing what sets its diameter to the thread's crest
diameter: the minor diameter on a hole, the major diameter on a shaft.
The thread's evaluation finds what sets it
(`core/model/src/features/thread/fit.rs`) and keeps it with the result
(`thread_fits`, also in the result store); `auto_fix` and `add_feature`
with `fit_faces` change it (`core/model/src/document/thread_fit.rs`).

- `add_feature` of a thread with `"fit_faces": true` (and `shared`) adds
  the thread and fits its faces in one undo step (`Add Thread1`); its
  result has `fitted` (as `auto_fix`'s) and `fit_left` (`face` and its
  `reason` or `choice`). The same in a preview (`fit_faces`, `shared`): it
  shows what moves with the face. A preview of a thread whose faces do
  not fit has `thread_fits`: each `face` (its name, for agents), `body`,
  `diameter`, `needed` (mm), `internal`, `fixable`, and `reason` (why
  not), `source` (the feature that sets it) or `choice` (`parameter`,
  `others`).

### Feature definitions > loft

- `tangent_edges` (mitcad#2162): what the loft does with a section's
  edges that meet tangentially (within the model's angular tolerance,
  1e-6 rad): `merge` joins each run of them into one smooth edge before
  the loft, so that the side between such runs is one face, `keep` (left
  out, also when saved) keeps every edge its own face, as a design saved
  before the choice built. A new loft from the panel or MCP takes `merge`
  (MCP fills it in where an `add_feature` of a loft leaves it out; an
  `edit_feature` keeps what its definition says). A joined edge is the
  run's edges by arc length, a polynomial curve within 1e-8 mm of them
  whose first derivative is the same on both sides of every former join:
  a two-section loft is straight between its sections, its cross tangent
  `(1 - v) C1' + v C2'`, so equal derivatives (not only one face) keep the
  side tangent-continuous (G1) across the former joins (a slot's line-arc
  joins). A section smooth all round becomes one closed edge; such
  sections start at corresponding points (each where the ray from its
  centre towards the neighbouring section's start meets it, the start of
  the first section with corners, else of the first section's first edge,
  fixed) and run the same way round, so that the face does not twist and
  is tangent-continuous across its seam too; when every section is one,
  they are lofted edge for edge as they are. Edges that meet at a corner
  keep their edges there (a rectangle to a circle: four side faces). It
  applies to every form of the loft: two sections, three or more (the
  Hermite surfaces), end conditions and rails (a `tangent` or `smooth`
  end follows the faces next to each of the joined edges), `closed`, a
  `centerline`, and a surface loft's sections of curves. Test:
  `geometry.loft_tangent_edges` (a circle R30 to a 160 x 40 slot 50 mm
  above it: one side face, its normals equal within 1e-6 rad across the
  slot's former joins and the seam, with two and three sections and with
  a tangent end; `keep`, four side faces), `cli.f3_loft_tangent_edges` (a
  fillet on the merged face's rim through the slot edited into a
  rectangle and back).

## Commands

A command that brings a warning to a feature that was there before it
says so in its result (mitcad#1729): `"warnings"` lists each warning such
a feature has now and did not have before the command, as
`"<feature's name>: <warning>"` in timeline order, the text the `feature`
query gives (with the names, for agents), and `"warning_messages"` says
the same in plain words. So `set_parameter`, `suppress_feature`,
`set_marker`, `undo` and the others tell, for example, that a driven
dimension split an extruded profile and the extrude kept its region as
the pieces (`"Extrude1: region r{…} found as r{…} + r{…} after a change in
Sketch1"`), without a look at the timeline; a warning that stays as it
was is not repeated, and one that goes brings nothing. In `add_feature`
and `edit_feature` they come after the feature's own warnings (which are
without its name; no `"warning_messages"` there); in a sketch command
after its own, in both lists. A feature the command added is left out
(`add_feature` gives its own, an import reports its items). A command
whose `"warnings"` say something else (an export's, a count) keeps them
as they are. In every case each is also a warning among the result's
`"notices"`, with the feature's uid as its `target` and its places.
Tests: `core.model.sketch-refs` (`profile_selection_tests.rs`), `cli.mcp`
(`mcp-test.py`, with `"timeline": "none"`).

#### Commands > Timeline and parameters > Feature names are not unique

Features may share a name: a sketch and the extrude made from it can both
be named `Holder` (`add_feature`, `sketch.create` and `rename_feature`
take a name in use; an empty name is refused). Default names
(`Extrude3`) still skip the names in use. The model's own references,
the timeline and the application go by uid; other names stay unique as
before (bodies, components, parameters, annotations, drawings).

#### Commands > Visibility and display > A sketch that stays shown when a feature uses it

A planar sketch is hidden by default while a feature uses it, and the
command that gives it its first consumer forgets its light bulb, so it
hides in that command's undo step (mitcad#7, see `set_feature_visible`).
The user's preference *Hide a sketch when a feature uses it* (Preferences ›
Sketch, GitHub mitcad/Mitcad#652) turns that off when set to None (for
construction features only with Non-construction features: see
[Sketches kept shown for construction features](#sketches-kept-shown-for-construction-features-mitcad3414)):

- With None, a command after which a planar sketch has its first consumer
  (`add_feature`, `edit_feature`, a reorder, a move into a component, any
  command that changes which features use it) sets its light bulb on
  (`visible: true`, `visible_set: true` in the `timeline` query) when the
  sketch was there and shown before the command, in the command's own undo
  step (`Add Extrude1`); undo takes it back with the feature. A sketch the
  command made, and one hidden before (by hand or as used already),
  follows the default and stays hidden. Light bulbs already set or hidden
  do not change when the preference changes, and the losing of the last
  consumer works as before: the light bulb is forgotten and the sketch is
  shown by default.

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` (mitcad#1856) evaluates it in that component, as
`add_feature` would add it there; the active one when left out. The
result:

```json
{"uid": "F5", "name": "Extrude3", "status": "ok", "error": null, "warnings": [],
 "bodies": [{"uid": "F2.b0", "name": "Body1", "changed": true}], "removed": [], "tool": true}
```

- `bodies`: all bodies at the marker after the command (`changed`: new or
  modified by it); `removed`: the bodies it removes; `warnings`: what a
  feature that succeeded built with caveats (the `status` stays `ok`).

- A pattern adds `elements`: every element's transform as 3 rows of 4 by
  element number, suppressed ones too, and `element_points`: where each
  element is, by the same numbers ([Where a pattern's elements
  are](#where-a-patterns-elements-are-mitcad3050)). A construction feature adds its
  `datum`. A sweep adds `sweep_path`, where its profile lies on its path
  ([sweep](#sweep), mitcad#795); a pipe too, with the number of its
  path's sharp corners ([pipe](#pipe), mitcad#1448).

- A `move` or `move_occurrence` whose motion is a `rotate`,
  `point_to_point` or `point_to_position` adds `motion` (mitcad#838): what
  the motion was worked out from, in the feature's component's
  coordinates: `{"type": "rotate", "origin": [x, y, z], "direction":
  [x, y, z]}` (the axis it turns right-handed about, a unit direction),
  `{"type": "point_to_point", "from": [...], "to": [...]}` or
  `{"type": "point_to_position", "point": [...]}`. The app's drag of the
  angle or the position moves the shown bodies by it without asking the
  model again, about the same axis as the result. Test:
  `f4_tests::move_previews_report_what_their_motion_turns_about`.
  A `move_face` reports it alike, from the same resolution of its
  `transform` (mitcad#854), and so does a preview that failed after its
  motion was worked out (a motion that moves nothing, faces that cannot
  follow it), so that the app's Rotate ring keeps turning about the
  model's axis. Test:
  `f4_tests::move_face_previews_report_the_axis_they_turn_about`.

- A command that places occurrences elsewhere (a joint, a
  `move_occurrence`; mitcad#55) adds `placements`: each occurrence whose
  placement in the design changes, `path` (uids from the root, `O1/O4`;
  an occurrence inside a moved one is listed too) and `transform` (4x4,
  in the design), so a preview can show the bodies where it puts them.

- `instances` (when there are any): the occurrence/body pairs the command
  makes, each `body`, `occurrence` (uids from the root, `O1/O4`; empty in
  the root), `transform` (4x4, in the design) and `visible` (false in a
  hidden occurrence or for a hidden body); a new body has one in each
  occurrence of its component, at that occurrence's placement.
  `removed_instances`: the pairs the command takes away (`body`,
  `occurrence`). Every other body keeps its pairs: a display shows it
  where and when the `instances` query shows it, with
  `preview_body_shape` for a changed one. A body neither shown nor in a
  visible new pair (a hidden body, one in a hidden occurrence, one an
  isolation leaves out) stays hidden, also when the command changes it,
  and no body is drawn without a pair's placement (mitcad#266; the app:
  `app/framework/PreviewBodies.hpp`).

- `preview_body_shape(uid)` returns a body as the command leaves it and
  `preview_tool_shape()` the extrusion before its boolean (a split's or
  trim's extended tool: [The extended tool of a split or
  trim](#the-extended-tool-of-a-split-or-trim-mitcad712)).

- `tool_instances` (with `tool`): where that tool is in the design. The
  tool is in its feature's component's coordinates, so there is one entry
  per occurrence of that component (one with an empty `occurrence` in the
  root): `occurrence` (uids from the root), `transform` (4x4, in the
  design) and `visible` (false in a hidden occurrence). A display draws
  the tool, and the app's provisional drag proxy of it, at these
  placements (mitcad#636).

- An `edit_feature` preview computes the feature in its own component
  (not the active one) under its own uid, and when the marker is before
  the feature (an editor rolls it back) the feature is still computed, the
  later ones staying rolled back (mitcad#309). With `through` (the marker
  the editor rolled back from, mitcad#1860) the features right after it
  that only place occurrences (joints, as-built joints, rigid groups,
  constraint sets, motion links, `move_occurrence` and `capture_position`;
  suppressed ones passed over) are computed too, up to `through`: an
  assembly's later joints and rigid groups hold in the preview as in the
  design, and `placements` lists the occurrences they place. The first
  other feature and those after it stay rolled back, so an edit's preview
  never recomputes later geometry.

- The next command or `clear_preview` drops the preview; committing the
  same command reuses its results.

## Sketch commands

Ids are given out by two counters per sketch (mitcad#1269): points,
curves and texts share one numbering (`p3`, `c4` and `t5` are three
different entities, and `"p4"` names nothing when 4 is the curve `c4`),
constraints, dimensions, patterns and offsets another (`k6`). Take the ids
from a command's result (`entities`, `made`, `constraints`, `dimensions`,
in the order they were made) or from the `sketch` query; never predict
the ids a command will make. In one `model_command` array, a later entry
takes an earlier entry's ids from its result by name, `{"ref":
"l1.end"}` ([References between the entries of a command
array](commands-2.md#references-between-the-entries-of-a-command-array-mitcad1897)). A
point id that names a curve is refused saying so. A sketch
definition (`add_feature`, `edit_feature`, a file) in which two of them
have the same number is refused naming both, `entity c1 has the id number
of p1: curves, points and texts share one numbering`; the first one keeps
the number (mitcad#1485).

## Components and occurrences

- **One timeline.** Every feature belongs to a component: the active one
  when it is added (or `component` of `add_feature`). A feature works on
  the bodies of its own component, in that component's coordinates: a
  body of another component fails the feature (`body F3.b0 (from
  Extrude2) belongs to Component1; …`), and a sketch or construction
  geometry of another component is refused when the feature is added.
  Sketch planes and projections, and a combine's tools, may name another
  component's geometry with where it was picked ([Geometry of other
  components](commands-2.md#geometry-of-other-components)).

### Joints > The component that holds the picks

A joint, an as-built joint, a rigid group or a constraint set moves,
joins or holds only the units of its own component. Made in a
sub-assembly, it cannot place that sub-assembly in its parent; made in
the parent (`add_feature`'s or `add_joint`'s `component`), the same joint
moves the sub-assembly's occurrence whole, its own joints and rigid
groups kept. The `joint_holder` query finds the lowest component that
holds every pick, so that the application can offer it (app/COMMANDS.md,
"The component that holds the picks"):

| Query | Fields | Result |
|---|---|---|
| `joint_holder` | `occurrences` (two or more: each pick's occurrence path from the root, uids or names; `""` for the root's own geometry), `component` (the one compared with it; the active one when left out) | `component` (the holder's uid) and `name`, `path` (the occurrence path from the root that places it, uids; `""` for the root), `active` and `active_name` (the component compared), `relation`, `picks` (per pick, in order: `path` from the holder, `top` the holder's top-level occurrence it lies in, null for the holder's own geometry, `occurrence` its name, `name` its component's name, the holder's for its own geometry), with `inside` also `whole` (a component name) and `whole_occurrence`; `error` when no joint joins the picks even there; `editable`, `linked`, `linked_name` and `flexible` (mitcad#4005, "The holder of a joint's picks in a linked design") |

- `relation`: `same` (the compared component is the holder), `inside`
  (it is placed under the pick of `whole_occurrence`: a joint made in it
  moves only its own parts, one made in the holder moves `whole` as a
  whole), `above` (it holds the holder: every pick lies in one of its
  top-level occurrences, which a joint made in it moves only whole) or
  `apart`.

- `error`, in words: every pick on one occurrence (`both picks are on
  Pin:1: a joint joins two different components`). A rigid group that
  joins both sides in the holder is not found here: the joint's recompute
  says so (`both sides move as one (a rigid group joins …)`).

- Refused: fewer than two picks, a path that does not lead from the root
  (`no occurrence Frame:1/X`).

```json
{"query": "joint_holder", "occurrences": ["Roller:1/Shaft:1", "Frame:1"]}
{"component": "C0", "name": "Root", "path": "", "active": "C1", "active_name": "Roller",
 "relation": "inside", "whole": "Roller", "whole_occurrence": "O1",
 "picks": [{"path": "O1/O2", "top": "O1", "occurrence": "Roller:1", "name": "Roller"},
           {"path": "O5", "top": "O5", "occurrence": "Frame:1", "name": "Frame"}]}
```

## Lofted Flange

A sheet-metal transition made directly as sheet between two sketch
profiles (ducts, hoods, hoppers), with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. Its rules are a
`sheet_rules` uid or the rules' definition inline, as a Face's. The
geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#lofted-flange-mitcad2512).

## Bead

`sheet_bead` (mitcad#2645) presses stiffening ribs into a flat face of a
sheet-metal body along lines and arcs of a sketch on that face, with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. The geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#bead-mitcad2645).

## Surface extrusions of 3D sketch curves out of the sketch plane

```json
{"cmd": "add_feature", "def": {"type": "extrude", "surface": true,
  "curves": {"sketch": "F1", "curves": ["c7"]}, "direction": [0, 0, 1],
  "extent": {"type": "distance", "distance": 3}, "operation": "new_body"}}
```

The distances run along the direction (`flip` and a second side as for
other surface extrusions of curves; no taper, no end at an object). When
one or more of the listed curves leave the sketch plane, all of them are
taken in space, and `"chain": true` adds the curves joined to them at the
3D sketch's joints (construction curves left out). Curves all in the
sketch plane are taken in the planar form as before ("Curves of 3D
sketches that grow walls and surfaces"). Without a `direction` a curve
out of the sketch plane still fails the feature, naming the sketch
(`3DSketch1's c7 does not lie in its sketch plane: …`), as do the other
features that grow from curves in their sketch's plane.

## A Combine that leaves the solid geometry unchanged

A `combine` that succeeds but leaves the solid geometry as it was says
so with a remark (information; see [Notices](commands-2.md#notices), mitcad#1914):
in a preview's `remarks` and its `info` notices, and in the result of
the `add_feature` or `edit_feature` that adds or edits it (`remarks`,
and an `info` notice with the combine's uid as its `target`). It is no
warning: the feature's `status` stays `ok`, its `level` null, and
neither `recompute` nor the timeline repeats it. The result and
`keep_tools` work as before.

- The application shows the remarks of an `add_feature` or
  `edit_feature` result in the message area as information when the
  command applies (`MainWindow::noteRemarks`; from a command panel again
  when it closes, in place of "Done."), and logs `Feature remark: …`.
  This holds for every feature's remarks (a Fillet's short tangent chain,
  a Cell Grid's summary).

## Wood joints between placed members

Both paths are left out (empty) for bodies of the feature's own
component, as before. The feature goes into a component that holds both
occurrences (the application puts it in the deepest one, the root for
members placed side by side there: `add_feature`'s `component`). It reads
each part in its component, moved into the feature's coordinates by the
placements on its path at the feature's point of the timeline, so the
joint is made where the design shows the members. What it makes of each
part (a grown end or tenon, a housing, groove, slot or mortise, the holes
of loose pieces, the pieces a cut splits off) is moved back into the
part's coordinates and stays in the part's component under the part's
ids; the members keep their components and placements, and nothing else
changes. Loose pieces (dowels, loose tenons, biscuits, splines, keys) are
bodies of the feature's component. An edit builds both members again,
and an undo takes the feature back in one step.

## Surface extrusions of a 3D sketch's reference curves

```json
{"cmd": "add_feature", "def": {"type": "helix_curve",
  "axis": {"origin": [5, 0, 0], "direction": [0, 0, 1]},
  "radius": 10, "pitch": 5, "revolutions": 4}}
{"cmd": "add_feature", "def": {"type": "spatial_sketch", "support": "xy",
  "points": [], "curves": [{"id": "c1", "type": "reference",
  "source": {"feature": "F1"}}], "constraints": []}}
{"cmd": "add_feature", "def": {"type": "extrude", "surface": true,
  "curves": {"sketch": "F2", "curves": ["c1"]}, "direction": [0, 0, 1],
  "extent": {"type": "distance", "distance": 2}, "operation": "new_body"}}
```

A helix stays a helix: the wall is the prism of the exact helix (its
curve built on its cylinder as every helix path is). Without a
`direction` a reference curve is still refused, as it is in every path:
it is no path piece (draw a curve on it).

## A Combine cut's clearance

The cut then uses temporary copies of the tools grown by the clearance on
every side (`Kernel::offset_solid`: each face moved along its normal out
of the material, the faces beside it extended along their own surfaces,
so the edges stay sharp; each solid of a tool on its own), each where the
tool is read (in its occurrence, moved into the combine's coordinates
first), so a 10 mm pin with a 0.15 mm clearance cuts a 10.3 mm cavity
whose end lies 0.15 mm past the pin's. The tools themselves are not
changed: with `keep_tools` they stay as they were, without it they are
removed as before. The cavity's faces keep the names of the tool faces
they come from, as without a clearance. Left out or 0, the tools cut as
they are, so definitions without it and edits that leave it out keep
their results. Refused in words: a `clearance` on a `join` or an
`intersect` (*a clearance applies only when the operation is Cut*), a
negative one (*the clearance must not be negative*, also when a
parameter change brings it in), and a tool without a solid (*a clearance
needs solid tool bodies: a surface body cannot be grown*); a tool the
kernel cannot grow fails the combine (*a tool body cannot be grown by
the clearance: …* with the kernel's reason), the target and the tools
as they were. Preview, `add_feature`, `edit_feature` and recompute work
alike. The Combine panel's **Clearance** writes it (app/COMMANDS.md,
*Combine*). Tests: `combine_clearance_tests`
(`core.model.features-solid`, the mock kernel) and
`core/tests/test_combine_clearance.cpp` (`core.combine_clearance.pin`,
`.zero`, `.two_tools`: the real kernel).

## Rigid Groups hold where they were made

A rigid group joins its members into one unit for the joints after it
(see [What recompute does](#what-recompute-does)). Made after the joints
that place its members, as a group made in a grown assembly usually is
(GitHub mitcad/Mitcad#929), it held nothing: a drive, a drag or an
animation of such a joint re-solved it at its own point of the timeline,
where the group was not yet in effect, so the joint moved its member and
left the others behind. Now the group records where its members are and
holds them there wherever it is in the timeline:

- **Recorded.** `add_rigid_group`, `add_feature`, `add_feature_at`,
  `edit_feature`, `edit_features` and their previews give a
  `rigid_group` without `relative` its members' placements at the
  marker: each member after the first in the first member's coordinates
  (`relative`, rows as an occurrence's transform). An edit that keeps
  the same members in the same order keeps the record the group has; a
  definition that gives `relative` keeps it (one per member after the
  first, rigid, or the feature fails). Imported groups are added the same
  way. A group saved without the record (by earlier versions) joins its
  members as before.

## Kerf Cuts

**The `kerf_cuts` query.** `{"query": "kerf_cuts", "uid": "F2"}`, or
`{"query": "kerf_cuts", "preview": true}` for the previewed `add_feature`
or `edit_feature` (`no Kerf Cuts feature is being previewed`): `uid`, `name`,
`status` and `error` (not with `preview`), and from the last evaluation,
also of one whose cut failed after the layout: `count`, `kerf_width` (at
the face), `included_angle_deg`, `per_side_deg`, `spacing` and
`wood_between` (null for one kerf), `centers` (from the end), `gap_at_target`
(how open each kerf still is at the target), `outside_radius`,
`inside_radius`, `angle_deg`, `arc_length`, `thickness`, `depth`,
`board_length` and `warnings`. The layout is not kept in the result store.

## Punch

`sheet_punch` (mitcad#3121) places a form of the built-in library at
points of one flat face of a sheet-metal body: a louver, a dimple, a
knockout, a lance or a flanged hole, one at each point, with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. The geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#punch-mitcad3121).

## A preview's answer from mitcad-cli run

`mitcad-cli run <script> --preview <command.json> <answer.json>` evaluates
the `add_feature` or `edit_feature` command in `<command.json>` after the
script as a command panel previews it ([preview](#preview)), nothing
committed, and writes the preview's answer to `<answer.json>`: its
`status`, `bodies`, a pattern's `elements` and `element_points` and the
rest. The preview is cleared before `--save` and the report, which stay
as they are. A test reads there what a panel shows from the preview, such
as where a pattern's dots are ([Where a pattern's elements
are](#where-a-patterns-elements-are-mitcad3050)), with the real kernel.

## Face options: thickness side and Bend Edges

A `sheet_face` ([Sheet rules and base Face](commands-2.md#sheet-rules-and-base-face))
takes two more optional fields:

```json
{"cmd":"add_feature","def":{"type":"sheet_face","rules":"F1","body":"F3.b0",
 "bend_edges":true,"profiles":[{"sketch":"F6","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

Bend Edges (`core/model/src/sheet/folded/join.rs`, `bend_face`): one
straight edge of the face's regions runs along a free straight edge of a
planar panel of the body (parallel to it, overlapping it, and on the edge's
end face or within the sheet's thickness of it). The face's regions become
panels of the sheet, as a new body's would (slots from the settled
`panel_slots`), on the side of the sketch plane `thickness_side` says, and a
bend joins them to that edge as Bend joins two placed sheets: the bend's
angle is the angle between the panel and the face (towards the face's side
of the edge), its radius and allowance the rules'; both keep their planes,
the panel is cut back to the bend's tangent line on it (the Face's generated
curve 13, unless the face already starts there) and the face to the bend's
tangent line on the face (generated curve 53). The bend is slot 0 of the
Face, its strip curves 40 to 43; the face's panels take the bend's front and
back surfaces. So a 90-degree face drawn upright on a panel's edge with its
material over the panel (`y = 0..2` at the edge `y = 0` of a `t = 2`, `r =
3` sheet) cuts the panel back by `r + t` and starts `r + t` above it; with
its material outside the edge, by `r`. Refused in words: no such edge (`the
face has no straight edge on or near a free straight edge of the sheet,
where Bend Edges would join it`), several, a face across the edge's line, a
face farther out than the bend reaches, and a panel or face shorter than the
bend's setback. Unfold, Refold, the Flat Pattern and later flanges treat the
bend as any other. A face edge shorter or longer than the sheet's edge, and
one bend per separate part of the face: "Face Bend Edges: partial-width
bends and several bends in one feature" (mitcad#3381) below.

## Two-sided rectangular patterns

- A two-sided pattern needs `direction2` (`a two-sided pattern needs a
  second direction`), has no `direction3` (`a two-sided pattern has no
  third direction`), and neither direction is `symmetric` (`the
  directions of a two-sided pattern cannot be symmetric`); `add_feature`
  and `edit_feature` refuse those.

## Rectangular patterns to an object

- Refused by `add_feature` and `edit_feature`: a pattern to an object
  whose direction has no `from` (`direction 1 has no face, edge or point
  to measure from`), no `to` (`direction 1 has no object to pattern to`)
  or a `distance` (`direction 1 patterns to an object and has no
  distance of its own`); a spacing or extent whose direction has no
  `distance` (`direction 1 has no distance`) or has `from`, `to` or
  `offset`; an object that is not a face, a plane, an edge or a point
  (an axis, a body, sketch curves); a `path_pattern` with `to_object`
  (`a pattern on a path is spaced or spread over an extent, not patterned
  to an object`).

## Contour Flange's options

The standalone contour flange (`sheet_contour`,
[Contour Flange](commands-2.md#contour-flange)) takes these fields beside
its `width`, `side`, `reverse` and `radius`:

- `new_component`: the sheet bodies go into a new component placed in the
  feature's own, as an Extrude's New Component; the rules and the sketch
  stay where they are. The bodies' sheet states go with them (their
  owner is the new component) and keep naming the rules, which a sheet
  feature reads wherever they are: a Flange, a Hem or another sheet
  feature on such a body is added in the new component (`add_feature`'s
  `component`; the app's Flange and Hem activate it on the pick), as any feature on that
  component's bodies; added in the feature's own component it fails, the
  body not being one of that component's (mitcad#3430).

## 3D Equation Curve

- **Refused at once** (`add_feature`, `edit_feature`): a formula or a range
  end that is empty (`the curve needs the formula z`, `the curve needs the
  end of its range`) or does not read (`the formula y does not read: …`),
  a tolerance out of range, a `frame` that is not a plane.

## Sketch profiles of another component

`source` is the occurrence path the region was picked at (one of the
sketch's component), `target` the one the feature's component is seen at;
an empty path (the root) is left out, as in other links. The sketch is
evaluated in its own component and its frame moved into the feature's
coordinates by `T = placement(target)⁻¹ · placement(source)` at the
feature's point of the timeline, so the feature follows the sketch's
edits and both occurrences' placements. The feature and its bodies stay
in the feature's component (the active one for `add_feature`), the sketch
in its own. Without `link` a profile is its own component's, as before,
and a sketch of another component is refused as before (`Sketch1 is in
Support; a feature of Avant cannot use it`). The `feature` query and the
design file keep the link as given; designs saved before read unchanged.

## A sketch shown again hides with its next consumer

With the preference *Hide a sketch when a feature uses it* set to All
features or Non-construction features
([Sketches kept shown for construction features](#sketches-kept-shown-for-construction-features-mitcad3414)),
a planar sketch that a feature uses and that its light bulb shows again
(`set_feature_visible`, the Browser's eye) hides again when a command gives
it another consumer that hides it (GitHub mitcad/Mitcad#1215): a feature
that did not use the sketch before the command and does after it, such as
an `add_feature` of an Extrude of another of its regions, or an
`edit_feature` that makes a feature use it (a profile, curves or points).
The command forgets the light bulb in its own undo step, so undo brings
back the feature and the shown sketch together and redo both.

## Assembly Pose

- `pose_by_move` `{def, component?}` (Pose Component): the occurrences a
  `move_occurrence` definition moves, posed where its preview puts them,
  without adding the Move. Its preview (`preview` with this command) is
  the Move's `add_feature` preview. Answer: `posed` (uids) and `names`.
  A definition that is not a `move_occurrence` is refused (`Pose Component
  moves components: pick a component, not a body`).

## Plane Along Path's path limits in its preview

The preview of a `construction_plane` of type `along_path` (`add_feature`
and `edit_feature`) reports, beside its `datum`, where its path begins and
ends as the plane reaches them, for the panel's markers at Distance 0 and
1 (GitHub mitcad/Mitcad#1194):

```json
"path_limits": {"start": [0, 0, 0], "end": [60, 40, 0], "length": 100, "closed": false}
```

- `start`, `end`: the path's points at the fractions 0 and 1 (with
  `physical`, at the lengths 0 and `length`), through the same path
  evaluation as the plane (`EvalContext::path_point`): the chain's order,
  `reversed`, the occurrences the path is linked from; in the datum's
  coordinates, as `datum.origin` is.

- `length`: the path's length in mm, as its fractions measure it
  (`resolve_path_length`, `core/model/src/features/geom_ref.rs`): the sum of
  a sketch chain's pieces, a 3D sketch's route or an Intersection Curve
  measured along it; for a path of body edges how far the fraction 2 lies
  past the fraction 1 along the end tangent, as the kernel's chain goes on
  straight past its end.

- `closed`: the two points one, within the join tolerance of where they
  lie (`join_tolerance_of`, mitcad#3563): a closed sketch chain, a circle, a
  closed route.

- `at` and `tangent` (mitcad#3895): where the previewed plane stands, for
  its Distance handle; see "Plane Along Path's Distance handle" at the end.

## Pocket Insert

`add_feature`, `edit_feature` and their previews take a `pocket_insert`
definition. The command seats the picked part occurrence with a rigid
joint, cuts its pocket into the target and opens a sideways insertion
slot. All three are computed as one timeline feature and undo step.

## Thicken hides its surfaces

A command that makes a `thicken` start to thicken a surface body (`add_feature` of a
Thicken, or an `edit_feature` that gives one a body of `bodies` it did not
thicken before) hides that body in the same undo step (GitHub
mitcad/Mitcad#1299), so that the view shows the solid made of it, as a
sketch hides when a feature first uses it: the body's `visible` becomes
false (the `bodies` query lists it with `"visible": false`). The body
stays in the design with its faces and their names; Undo shows it again,
and `set_body_visible` shows it. Which Thicken thickens which body is
compared before and after the command, so an edit that keeps them (another
thickness, the operation), a recompute and a reopen leave a body shown by
hand shown; another Thicken of the body hides it again. A body that is
hidden already, or whose visibility follows a condition (`visible_when`,
mitcad#800), keeps it. Only `bodies` are hidden: the `participants`, and
the bodies a join, cut or intersection without participants works on,
keep their visibility; deleting or suppressing the Thicken later leaves
the body's visibility as it is. The `.solidcraft` import shows a
thickened surface again unless the file names it among its hidden bodies.

## Delete face closed over by the faces around

Such a delete now has a remark (shown in the command panel while it is
open, an `info` notice in the results of `add_feature` and
`edit_feature`, nothing in the timeline's level): `The faces around lie on
the same surfaces as the deleted faces and close over them, so the body's
shape is unchanged: only the edges around the deleted faces are gone.`
(`mitcad_model::features::delete_face::CLOSED_OVER`). The evaluator asks
the kernel for points inside each deleted face (`Kernel::face_points`,
every face the name stands for) and their distances from the healed
body's faces (`Kernel::boundary_distances`): all within 1e-5 mm means
the faces around continue over the deleted ones. A deleted face that took
material with it (a rounding, a pocket's wall or floor) leaves its points
inside the material or outside it, and a kernel that cannot list or
measure the points says nothing. The geometry and the result are
unchanged; a delete the faces around cannot close still fails, the body
keeping its faces.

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

```json
{"cmd": "add_feature", "def": {"type": "fillet", "body": "F1.b0", "edges": ["E{F1:side1|F1:top}"], "radius": 2},
 "more": [{"type": "fillet", "body": "F2.b0", "edges": ["E{F2:side1|F2:top}"], "radius": 2}]}
```

## Plane Along Path's Distance handle

GitHub mitcad/Mitcad#1195. The `path_limits` of a `construction_plane` of
type `along_path` in its preview (`add_feature` and `edit_feature`, the
section "Plane Along Path's path limits in its preview") also say where
the previewed plane stands on its path, for the panel's Distance handle
that drags the plane along the path:

```json
"path_limits": {"start": [0, 0, 0], "end": [60, 40, 0], "length": 100, "closed": false,
                "at": 25, "tangent": [1, 0, 0]}
```

- `at`: how far along the path the plane stands, in mm from its start:
  the `distance` times `length`, or with `physical` the `distance` itself.
  The value the preview was made with, so that the handle starts from the
  place the preview shows (not from a value typed since).

- `tangent`: the path's unit tangent there, the way the distance grows
  (the plane's normal before `flip`; with `flip` the `datum`'s normal
  points against it). In the datum's coordinates, as `datum.origin` is.

## Setback distances per corner of a Fillet and a Chamfer

A `fillet` and a `chamfer` take `setbacks`: the corners where the
feature should stop its roundings or bevels at a distance of the
user's own, instead of the distance the geometry works out. Each entry
has exactly two fields, a vertex of the body and a distance in
millimetres:

- **The panel's distances.** The preview of an `add_feature` or
  `edit_feature` of such a fillet or chamfer reports
  `"setback_corners": [{"vertex": "V{…}", "distance": 4.5}, …]`: every
  corner the feature sets back on its body, with its worked-out distance.
  The list is the same whatever is listed, and it is also kept when the
  feature then fails, so a corner whose automatic setback cannot be built
  still shows a starting distance. Without such corners the key is left
  out.

## Print Regions

`print_regions` paints areas of a solid or mesh body for multicolour 3D
printing, or splits the body into closed pieces printed on their own
(GitHub mitcad/Mitcad#1116). A feature added with `add_feature`; it makes
new mesh bodies of the body and leaves it as it was, hidden in the same
undo step, as the mesh edits do
([Mesh tools for reverse engineering](commands-2.md#mesh-tools-for-reverse-engineering)).

```json
{"cmd": "add_feature", "def": {"type": "print_regions", "body": "F3.b0",
 "regions": [
   {"color": [0.86, 0.16, 0.16], "picks": [
     {"height": {"from": 3, "to": 7}},
     {"angle": {"seed": [5, 5, 10], "angle": 0.35}, "remove": true}]},
   {"color": [0.16, 0.36, 0.86], "picks": [
     {"lasso": {"normal": [0, 0, 1], "points": [[0, 0, 12], [5, 0, 12], [5, 10, 12]]}},
     {"brush": [[10, 5, 5], [10, 6, 5]]}]}],
 "radius": "2 mm", "split": false}}
```

## Chamfer's vertex form

A `chamfer` with `vertices` cuts corners off a body: each corner by the
triangle through the points at its distances along its three edges from
the vertex, the rest of those edges left straight and sharp. It is a form
of its own, next to the edge form ([chamfer](#chamfer)):

- Slots: `vertices[i].distance` and `vertices[i].distances[k].distance`
  take numbers, parameter names and expressions as other slots do. A
  value that is not a finite length greater than zero is refused at
  `add_feature` and `edit_feature` (and fails the feature when a
  parameter later makes it so); a vertex listed twice, a Three Distances
  corner with other than three distances or with an edge twice, and a
  name of a feature that does not come before the chamfer are refused.

## Moving features into components

A design often starts in the root: sketches, extrudes and fillets made
there, and components only later. The root then holds modelled bodies
and components (a hybrid assembly), and Create Components from Bodies
moves a body into a component without the features that made it.
`move_to_component` (mitcad#171, `document/move_features.rs`) moves the
features themselves into new components placed where they were, as if
they had been made there:

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems`, `destinations`, `keep_together` (the requested boolean) |
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

## Sheet rules and base Face

```json
{"cmd":"add_feature","def":{"type":"sheet_rules","thickness":1,
 "bend_radius":2,"allowance":{"type":"k_factor","k":0.4},
 "reference_side":"front","bend_relief":{"type":"round","width":1,"depth":3},
 "corner_relief":{"type":"rectangular","width":1,"depth":3}}}
```

```json
{"cmd":"add_feature","def":{"type":"sheet_face","rules":"F2",
 "profiles":[{"sketch":"F1","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

Lengths must be finite and exceed the modelling tolerance, `1e-7 mm`; K must be
finite in `[0,1]`. `bend_relief` takes `rectangular` or `round` and is used
where a flange, bend or fold ends inside the sheet. `corner_relief` also
takes `tear`. It supplies the Corner Relief feature when that has no
override, and a Flange cuts it by itself where its bend meets another bend at
a corner ([Corner relief at flange corners](#corner-relief-at-flange-corners-mitcad2342)).
The walls of a flange on several edges still meet by their miters and corner
gaps. Corner relief uses width for rectangular and round shapes. Its `depth`
field is retained for saved definitions. The optional
`flange_corner_relief` (true or false) turns the corner relief at flange
corners on or off. Rules saved without it, in designs made before
mitcad#2342, keep their flange corners as they were. `add_feature` and
`edit_feature` of `sheet_rules` set it to true unless the definition gives
`false`, so rules keep their old corners until they are edited. Base Face
does not create a bend or relief.
With `front`, material runs from sketch offset 0 to `+thickness`;
with `back`, it runs from `-thickness` to 0 along the sketch normal. Face creates
new bodies; it does not join existing solids.

```json
{"cmd":"add_feature","def":{"type":"sheet_face","rules":"F2","body":"F3.b0",
 "profiles":[{"sketch":"F4","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

## Folded sheet features

The five operations below use `add_feature` and `edit_feature`, ordinary
parameters, preview, Undo and persistence. They consume a valid native sheet;
an invalid or blocked upstream sheet is an error. Body references edit their
component definition, including all occurrences of that definition. Geometry,
semantic domains, ownership and body consumption publish atomically.

### Folded sheet features > A flange's profile sketch

`sheet_flange_profile` makes a flange's profile sketch from its
definition `def` (as `add_feature` takes it; its values may be
expressions), read against the sheet at the timeline marker (while a
Flange is edited the marker stands just before it): a hidden
`flange_wall` construction plane on the wall and a sketch on it
(`Plane1`, `Sketch2`),
both at the marker, before the flange, in one undo step `Add Sketch2 as a
flange's profile`. The sketch holds the wall the flange's length and width
give now: a rectangle over the part of the boundary the bend covers (an
overhang past the boundary's ends is left to the sketch), its two corners
on the bend line fixed there, its sides vertical, its far side horizontal
and its length along the wall a dimension (a flange without a wall starts
with 10 mm). For a `def` that has a `profile` already, the command makes
that profile's plane a `flange_wall` plane (a fixed plane of an earlier
design) with its stored frame where the definition's angle, radius and
position put the wall (`Move Plane1 onto the flange's wall`; nothing
when it is such a plane there already; a sketch that is not on a fixed or
`flange_wall` plane of its own is refused). Once the flange is in the
timeline, the plane follows the flange as it is there. It answers `{"sketch":"F5","plane":"F4","added":2}` (`added`:
the features it put before the flange, 0 when it moved the plane). The
flange then names the sketch: `"profile":"F5"`.

### Sheet-metal command UI and Flat Pattern DXF > A Face with rules of its own

```json
{"cmd":"add_feature","def":{"type":"sheet_face",
 "profiles":[{"sketch":"F1","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}],
 "rules":{"thickness":"2 mm","bend_radius":"1 mm","allowance":{"type":"k_factor","k":0.44},
          "reference_side":"front","bend_relief":{"type":"round","width":1,"depth":2},
          "corner_relief":{"type":"round","width":1,"depth":2}}}}
```

In `add_feature` and its `preview`, a `sheet_face` whose `rules` is a rules
definition (`type` `sheet_rules` may be left out) adds a `sheet_rules`
feature just before the Face and the Face using it: one undo step named after
the Face (`Add SheetFace1`), one recompute, the Face's `uid` and `name` and
the new `rules` uid in the answer. The preview evaluates both on a copy and
reports the Face. A saved Face always refers to its rules by uid; `edit_feature`
takes no inline rules (editing the rules is editing their feature, which every
Face using them follows).

## Design policy

**A new component beside a part** (mitcad#292). A new component that would
go under an owner whose policy has `components` false, from
`create_component` (New Component, also the browser's on a part) or from a
feature's new-component operation (`add_feature`, and `edit_feature` when
the edit makes the component), is placed instead in the nearest owner
above it that takes components: along the owner's first occurrence path
from the root, its parent, then that one's parent, up to the root. The
new occurrence's transform composes the owner's placement in that owner
(at the marker) with the one asked for, so nothing moves; a feature
itself stays in its own component, with the same geometry, and only its
component's parent changes. The reply names where it went: `placed_in`
(that owner), `instead_of` (the refusing owner) and `placement_warning`,
the text the application shows as a hint (`Bracket does not take
components (its policy): New Component made in Assembly instead`, or
`…: Extrude3's new component made in …`). It is one undo step, and the
active component follows the usual rule (the new component when
`create_component` activates it). When no owner above takes components,
the command is refused as before, with that reason. Commands run without
policy checks (importers) place it where asked. Under the general
defaults every owner takes components, so this happens only below an
owner set to `part` or with `components` turned off (mitcad#421).

## Extrude's automatic operation

Extrude previews can suggest an operation from where the tool lies
(mitcad#289, mitcad#575; the app: `app/COMMANDS.md`, *Extrude*). The
`preview` of an `add_feature` or `edit_feature` asks for it with
`"auto_operation": true` (optional, false by default). The application
asks it only for a new extrusion: while it follows the suggestion, and,
after the user chose the operation, with the preview of a direction flip,
whose failure then tries the suggested operation (mitcad#2216). An edited
one keeps its stored operation (mitcad#868), so it sends no
`auto_operation` with an `edit_feature`; the model still answers one that
does. A failed preview of `def` (a Join or Cut that reaches no body) still
carries the suggestion:

```json
{"cmd": "add_feature", "auto_operation": true,
 "def": {"type": "extrude", "profiles": [...], "extent": {"type": "distance", "distance": -5},
         "operation": "new_body"}}
```

An edit uses the same response field:

## Adding a feature in the middle of the timeline

`add_feature` with `"after": "F12"` (a feature's uid) or `"index": 3`
(the number of features before the new one) inserts the feature there
instead of at the marker (mitcad#403):

```json
{"cmd": "add_feature", "after": "F1", "def": {"type": "extrude",
 "profiles": [{"sketch": "F1", "region": "r{c1}"}],
 "extent": {"type": "distance", "distance": 5}, "operation": "new_body"}}
```

- One undo step (`Add Extrude2`) and one recompute: the features before
  the place come from the cache, the new one and those after it are
  evaluated.

- The marker stays after the feature it was after (it counts one more);
  features after it stay rolled back. The place must be at or before the
  marker: `index` past it, `after` a rolled-back feature are refused.

- The new feature may refer only to features before it, as
  `reorder_feature` requires; a refused insert (that, an unknown `after`,
  both `after` and `index`) leaves the document as it was. A feature that
  is added but fails is in the result's `failed_features` with `edited`.

- Not with a Face's inline rules (`sheet_face` with a `rules`
  definition); the preview takes neither field.

## Contour Flange, Convert to Sheet Metal and Perforate

Three sheet features of mitcad#461, with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. Contour Flange and
Convert to Sheet Metal take their rules as a Face does: a `sheet_rules`
uid, or the rules' definition inline (a `sheet_rules` feature is added just
before them in the same undo step). The geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#implementation-notes-mitcad461).

## Motion links

`add_feature` and `edit_feature` take the definition as it is (its
offset as given, zero without one).

## Boundary Fill

A `boundary_fill` feature (mitcad#457; `features/boundary_fill.rs`,
`Kernel::boundary_cells`, `geometry/src/boundary_fill.cpp`) makes solids
of the cells that tool bodies enclose, with `add_feature` and
`edit_feature`, preview, Undo and persistence; the application's
Boundary Fill command makes and edits it (mitcad#2149,
[app/COMMANDS.md](../../../app/COMMANDS.md), "Boundary Fill"):

```json
{"type": "boundary_fill", "tools": ["F2.b0", "F4.b0"], "cells": [[15, 15, 15], [5, 5, 5]],
 "operation": "new_body", "remove_tools": false}
{"type": "boundary_fill", "tools": ["F2.b0", "F4.b0", "F6.b0", "F8.b0"], "planes": ["F9", "xy"],
 "cells": [[10, 10, 15]], "operation": "new_body"}
```

- With solid tools only, the tools' faces divide space into cells; a
  cell is all of the space inside every tool that holds its point and
  outside every other tool (several solids where that space falls
  apart). `cells` gives a point inside each cell to fill, in the
  coordinates of the feature's component. Two points in one cell fill it
  once, with a warning. Such definitions mean what they meant before
  mitcad#2149: saved designs and `.solidcraft` imports do not change.

- Surface bodies and planes as tools (mitcad#2149): `tools` may hold
  surface bodies besides solids, untrimmed and overlapping, and `planes`
  plane references written as Split Body's plane tool is (origin planes
  `"xy"`, construction planes `"F9"`, planar faces `{"body", "face"}`
  as their whole plane, fixed planes `{"origin", "normal"}`; with planes
  `tools` may be left out, planes alone need four or more). With a plane
  or a surface body among the tools, a cell is the closed region around
  its point that the faces of all the tools and the planes bound
  together (`Kernel::boundary_regions`: the faces divided once by OCCT's
  `BOPAlgo_MakerVolume`, every part of space they close off all round a
  region, faces that close nothing off left out). A plane is cut to a
  square reaching past the box of the tools and the points (with planes
  alone, of the points where three planes cross); the pieces of the i-th
  plane are named `<feature>:plane<i>`. A point in a region the tools
  leave open fails in words, `the tools do not close off the region of a
  cell: it is open where the surfaces end; …`, its places the point and
  points along the tools' free edges where the region leaks out (found
  by dividing the faces again inside a box that closes the region off);
  a point on a face fails too. The preview's tool
  (`Evaluate::preview_tool`) is every closed region, which the panel
  draws see-through.

- `operation`: `new_body` (a body per cell, in the order of the points,
  `<feature>.b<i>`), `new_component` (the same in a new component), or
  `join`, `cut` and `intersect`: the cells together are one tool that
  works on `participants` as an extrusion's tool does (none: all bodies
  of the component, the tools that stay among them; a cut that splits a
  body makes bodies of the pieces, [Body ids of a split's
  pieces](commands.md#body-ids-of-a-splits-pieces)).

- `remove_tools` takes the tools out of the design before the operation;
  a removed tool cannot be a participant. Without it the tools stay as
  they are.

- Names: a cell's faces are pieces of the tools' faces and keep their
  names (`F2:top`, pieces of one face side by side merged again, others
  numbered `#k`), as a boolean keeps them; the fill gives no names of
  its own.

- Refused: no tools and no planes, a tool or a plane listed twice, a
  plane reference that is not a plane, fewer than four planes alone, no
  points, participants of a new body. Failures: a point inside no tool
  (`the point (50, 50, 50) is inside no tool body: no enclosed cell
  there`) or on a tool's boundary, a point in an open region, a mesh body
  as a tool, a join, cut or intersection that reaches no participant.

## Convert Mesh

A `mesh_convert` feature (mitcad#462; `features/mesh_convert.rs`, the
conversion adapted from SolidCraft in
`third_party/solidcraft/mesh_convert.rs`; the application's Convert Mesh
panel, and Insert Mesh's Convert to solid, mitcad#1082; its [Faceted
solid](#faceted-solid-mitcad1082) mode below takes any closed mesh)
rebuilds a mesh body of one profile extruded straight (a constant-section part from an STL or OBJ
file) as a solid of planar and cylindrical faces, with `add_feature` and
`edit_feature`, ordinary parameters, preview, Undo and persistence.

### Convert Mesh > Faceted solid

With `"mode": "faceted"` the feature takes any closed mesh (a printed
part's STL file, not only a straight-extruded profile) and makes a **new
solid body** of planar faces (`features/mesh_convert/faceted.rs`):

- **The mesh body** stays as it was. `add_feature` (also at a timeline
  position) hides it in the same undo step (`document/mesh_convert.rs`),
  and refuses a faceted conversion that fails with `ConvertMesh1: <the
  reason>`, so that nothing changes and the mesh body stays shown.
  Editing, suppressing or deleting the feature later leaves the mesh
  body's visibility as it is. A Show When condition on the mesh body
  (`visible_when`, mitcad#809) stays (mitcad#1157), but while a faceted
  conversion of the body is in the timeline (suppressed or not) it does
  not show the body, and the body's `warnings` (query `bodies`) say
  `show when: not followed while ConvertMesh1 replaces this mesh body`;
  once the feature is deleted, or edited to the analytic mode, the body
  follows the condition again.

## Patch, Stitch and Thicken

Three features of surface (sheet) bodies (mitcad#456), with `add_feature`
and `edit_feature`, ordinary parameters, preview, Undo and persistence:
a patch fills sketch regions or a closed loop of a body's edges with new
surface bodies, a stitch sews bodies' faces into one body, a thicken makes
surface bodies solid. Their inputs are any surface bodies: patches, a
loft's `surface`, a `delete_face` that leaves the gap open, imported
surfaces; mesh bodies are refused ([Mesh bodies in surface
operations](commands.md#mesh-bodies-in-surface-operations)). None changes the bodies
it reads but those a stitch sews or a thicken joins, cuts or intersects.
The definitions are `features/patch.rs`, `stitch.rs` and `thicken.rs`,
the kernel's inputs `crate::surfaces`, the OCCT side
`geometry/src/surfaces.cpp`.

## Surface modelling

Features that make and change surface (sheet) bodies (mitcad#455),
beside [Patch, Stitch and Thicken](#patch-stitch-and-thicken), with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. Their inputs are any surface bodies (and the faces of
solids where a family says so); mesh bodies are refused ([Mesh bodies in
surface operations](commands.md#mesh-bodies-in-surface-operations)). The kernel's
methods are grouped under "Surface modelling" in `Kernel`
(`core/model-base/src/kernel.rs`), the OCCT side is
`geometry/src/surface_*.cpp`. The application has them in the SURFACE tab
([app/COMMANDS.md](../../../app/COMMANDS.md), "Surface modeling").

## Gears

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`, `ratio` (its mate's teeth to its own), `mean_cone_distance`, `tooth_form` (`spherical_involute` for such teeth and a spiral bevel gear's), a spiral bevel gear's `spiral_angle` and `hand` (`left` or `right`), `outside_diameter` where its tips meet the back cone (mitcad#2607); cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; a worm's `module` (axial), `normal_module`, `axial_pitch` (also `circular_pitch`), `starts`, `lead`, `lead_angle`, `diameter_factor`, `thread_thickness` (axial, at the pitch circle), with its pair `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_face_width` (in `computed` when worked out), `centre_distance` and `ratio`; a worm wheel's `module` (transverse), `normal_module`, `lead_angle` and `helix_angle` (both the lead angle); a throated one's `throated`, `worm_starts`, `throat_diameter` (its tips in the middle plane), `outside_diameter` (at its faces), `root_diameter` (in the middle plane), `throat_radius` and `centre_distance` (its worm's), without `base_diameter`, `undercut` and `form_diameter` (mitcad#2607); a crown gear's `pitch_diameter`, `tooth_thickness`, `inside_diameter` and `outside_diameter` (the teeth's ends), `max_face_width` (the longest its pinion allows), `height` (its back to its tips), `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_axis_height` (the pinion's axis above its back), `ratio`, with its pair `mate_face_width` (in `computed` when worked out), without `transverse_module`; a lantern gear's `pins`, `pitch_diameter` (the pins' circle), `pin_diameter`, `inside_diameter` (inside the pins), `outside_diameter` (the discs'), `rim` (the discs' thickness), `length` (its pins and discs along the axis), `pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; a lantern gear's driver's `tooth_form`, `pitch_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `mate_teeth` (the pins), `mate_pitch_diameter`, `pin_diameter` (in `computed` when worked out), `contact_ratio` (in pitches), without `transverse_module` and `pressure_angle` (mitcad#2607); a hypocycloid disc's `lobes` (also `teeth`), `pins`, `pin_circle_diameter`, `pin_diameter`, `eccentricity`, `outside_diameter` (its tips'), `root_diameter` (its valleys'), `ratio` (its lobes), with output holes `output_holes`, `output_circle_diameter`, `output_pin_diameter` and `output_hole_diameter`, with its pair `centre_distance` (the eccentricity), `rim` (the ring's wall), `mate_outside_diameter` and `mate_inside_diameter` (the pin ring's), `pin_diameter`, `eccentricity`, `output_circle_diameter`, `output_pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle` (mitcad#2607); `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance` (a crown gear's mesh: `pitch_plane_distance`, the pinion's axis from the crown's pitch plane), `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |

## Pulleys

| Query | Fields | Result |
|---|---|---|
| `pulley_values` | `uid` (a pulley feature) or `def` (a definition as `add_feature` takes it, without `type`); `belt_lengths` (optional: catalogue belt lengths in mm) | `kind`, `tooth_width` (the toothed width), `length` (along the axis); `bore_diameter` (given, or a seated pulley's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `flange_diameter` and `hub_diameter` (given or worked out, with flanges and a hub) and `computed` (those worked out, so that a panel shows them as computed until one is typed); with a profile `profile`, `pitch`, `pitch_line_offset`, `min_teeth`; the toothed kinds' `teeth`, `pitch_diameter`, `outside_diameter`, `root_diameter`; an idler's `diameter` (and `outside_diameter`); `section_area` (the toothed or running section's, without bore and flanges); with `belt_with` `center_distance`, `mate` (the other pulley's uid), `belt_length` (the belt's pitch length), `wrap_angles` (on the smaller and the larger pulley), `belt_teeth` (belt_length / pitch, with a profile), `teeth_in_mesh` (whole teeth on the smaller toothed pulley), `catalogue_length` (the nearest of `belt_lengths`, only when given); `error` when the values make no pulley or no belt |

## Printable bearings

| Query | Fields | Result |
|---|---|---|
| `bearing_values` | `uid` (a bearing feature) or `def` (a definition as `add_feature` takes it, without `type`) | `element`, `designation`, `bore`, `outside_diameter`, `width`, `flange`, `element_diameter`, `element_count`, `max_elements`, `pitch_diameter`, `radial_clearance`, `axial_clearance`, `element_gap`, `chamfer`, `min_wall`, `flank_angle`, `min_gap` (the least normal gap between an element and a race), `inner_wall`, `outer_wall` (null for a body's own race), `element_wall` (an element's thinnest), `hold` (how far an element reaches past its ridge, lips or lands), `max_overhang`, `raceway_depth`; a dumbbell's `waist_diameter`; airsoft `cage` (`ring`, `width`, `pocket_diameter`) and `purchased` (`designation`, `quantity`); with `groove` `groove` (`diameter`, `race`: `outer` or `inner`); with `seat` `seat` (as the `seat_frame` query gives it), `shaft_diameter` (the shaft's or the hole's) and `fits` (the designations within `fit_clearance`, the nearest first); `component_name` with `new_component`; `error` when the values make no printable bearing (then only `element` beside it) |
| `bearing_sizes` | `fit` (`bore` for a shaft, `outside` for a hole) with `diameter` and `clearance` (0.5 mm), or neither; `series` (optional) | `sizes`: `designation`, `series`, `bore`, `outside_diameter`, `width`, `flange` (`diameter`, `thickness`, or null); with `fit` those within `clearance` of `diameter`, the nearest first |

## Printed fit parameters

An explicit feature-field expression referencing one of these names
creates the missing user parameter with its default, unit and a comment
describing the fit and the printer quality that affects it. Creation and
`add_feature` or `edit_feature` share one undo step: undo removes both,
redo restores both, and a rejected command leaves neither behind.
Previews use a private definition-state copy; canceling a panel adds no
parameters. An applied feature with a geometry error keeps the parameters
its definition uses, like other applied features.

### Placement by picked geometry > Gear Pair

| Command | Fields | Result |
|---|---|---|
| `add_gear_pair` | `first`, `second` (gear definitions as `add_feature`'s `def` takes them, without `type`, usually each with its `at` and a candidate's fields; the first may sit on a shaft of another component's occurrence by its `seat` with the `link`), optional `component`, `names` (`[first, second]`) | `uids`, `names`: both gears added in one undo step (`Add Gear Pair`), computed once, or, when either is refused, neither, the undo and redo steps staying as they were (mitcad#758); the second gets `mesh_with: {"gear": <the first>}`, which turns it to engage (it must not have a `mesh_with` of its own, and since a gear on a `seat` is not placed by a mesh too, it is placed by `at` on geometry of its own component); optional `mesh_angle` (mitcad#2607: a crown gear's pinion, without `at`, placed by the mesh in that direction from the crown, `mesh_with.angle`; refused when the first is not a crown gear) |

The same pair can be made with two `add_feature`s and `merge_undo`
([Undo, revisions and the saved state](commands.md#undo-revisions-and-the-saved-state)):
read `undo_depth`, add the first gear, add the second with `mesh_with`
naming the first, merge back to the depth.

## Envelope

An `envelope` feature (mitcad#1271; `features/envelope.rs`,
`features/envelope/wrap.rs`) makes a new body, a light outer skin of
bodies, with `add_feature` and `edit_feature`, preview, Undo and
persistence:

```json
{"type": "envelope", "occurrence": "O1", "detail": 20}
{"type": "envelope", "bodies": ["F2.b0", "F4.b0"]}
{"type": "envelope"}
```

- **Source.** `occurrence` (an occurrence path from the feature's
  component, `"O1/O4"`; left out: the feature's own component) names the
  component whose bodies it wraps, with the bodies of the occurrences
  placed in it (and in those), each where its occurrences put it, at the
  feature's point of the timeline; a linked component's too. `bodies`
  (of that component) wraps only those. Hidden bodies and occurrences
  count: the source is what the timeline holds.

- **`detail`** (mm, more than 0; left out: 1 % of the diagonal of the
  source's box, at least 5 mm): gaps, holes and features narrower than
  it are closed over; openings wider than it stay open; enclosed cavities
  fill.

- **How.** The bodies are tessellated by the kernel within a quarter of
  the detail size (`Kernel::triangle_mesh`) and wrapped in plain Rust on
  a grid of cells half the detail size: the cells the triangles pass
  through are marked (a face on a cell boundary marks the cells inside
  it), grown by one cell, the outside flood-filled from the grid's
  border, the rest made solid and shrunk back by one cell (a
  morphological closing), then made well-composed (cells that touch only
  at an edge or a corner joined), and the cells' surface is taken in runs
  of flat faces. Convert Mesh's faceted solid (`faceted_solid`) merges it
  into planar faces, and the kernel builds them as a solid
  (`Kernel::boundary_body`): faces `<feature>:import(<n>)`, square to the
  component's axes, outside the source by at most about one cell. No
  kernel method of its own. The body is `<feature>.b0`, a solid of each
  piece further apart than the detail size.

- **The new body** is named after the feature (`Envelope1`) unless that
  name is taken, takes the appearance of the first source body that has
  one when the feature is added (the listed bodies in order, else the
  component's own bodies before its occurrences'), and is marked
  `"envelope": true` in the `bodies` query. The feature's information
  (`infos`) tells the detail size, the faces and the grid
  (`detail size 20 mm: 10 faces wrapped on 27 × 27 × 27 cells of 10 mm`).

- **Follows its source**: built again on every recompute from the
  bodies and placements it read; the bodies are only read.

- **Refused:** a body listed twice, a detail size of 0 or less. **Fails:**
  no bodies to wrap (`there are no bodies to wrap`), an occurrence path
  that does not exist, a detail size so small for the source that the
  grid would have more than 16 777 216 cells (the message names the
  smallest size that fits) or the surface more than 500 000 triangles.

## 3D sketches: `spatial_sketch` and `sketch3d`

**The definition** (`add_feature`, `edit_feature`, the design file) is
written flat, ids with each item; the stored positions, normals and radii
are where the last solve left them and where the next one starts:

```json
{"type": "spatial_sketch", "support": "xy",
 "points": [{"id": "p1", "at": [0, 0, 0]}, {"id": "p2", "at": [40, 0, 0]}],
 "curves": [{"id": "c3", "type": "line", "start": "p1", "end": "p2"}],
 "constraints": [{"id": "k1", "type": "attach", "point": "p1", "source": "origin"},
                 {"id": "k2", "type": "align", "line": "c3", "axis": "x", "sense": "positive"}],
 "dimensions": [{"id": "k3", "type": "length", "line": "c3", "value": "d1"}]}
```

### 3D sketches: `spatial_sketch` and `sketch3d` > Curves of 3D sketches that grow walls and surfaces

What grows from curves in their sketch's plane takes a 3D sketch's curves
in its sketch plane, in the planar form, as its profiles are taken
("Profile regions of 3D sketches" above): a rib's or web's `curves`, thin
walls along curves (`thin.curves` of an extrusion), and the `curves` a
surface extrusion, revolution or sweep sweeps:

```json
{"cmd": "add_feature", "def": {"type": "rib",
  "curves": {"sketch": "F1", "curves": ["c3", "c5"]}, "thickness": 2,
  "extent": {"type": "depth", "depth": 10}}}
```

The curves are those of the sketch plane's planar form (`|z|` at most 1e-6
mm), with the ids the 3D sketch has; the feature grows in and along the
sketch plane as from a 2D sketch on the same plane (the rib's thickness
across it, a web's and a surface extrusion's along its normal), and follows
the 3D sketch's edits. Chain selection (`"chain": true`) adds the curves
joined end to end to the picked ones in the sketch plane (construction
curves left out), as in a 2D sketch. The `sketch3d` query's `plane_curves`
lists the curves that lie in the sketch plane now.

### Flex > The `flex` feature

- `links`, `datum_links`: the occurrence links of bodies and of
  construction features or sketches of other components that nodes are
  attached to, as a construction plane's (a body's or a feature's uid
  to `{"source", "target"}` paths). A caller need not write them: a
  node's `on` or `port` may say where the geometry was picked, with
  `occurrence` (the occurrence path to its component) and `context`
  (optional: the path the item's component is seen at), as
  `sketch.project` takes them ([Geometry of other
  components](commands-2.md#geometry-of-other-components)); `add_feature`,
  `edit_feature`, their previews and the node commands turn those into
  the links, and the stored reference is the plain one. A link no node
  uses any more is dropped by the `flex.*` commands.

### Flex > Commands

The item is made with `add_feature` and a `flex` definition, and may be
changed whole with `edit_feature`; both have their preview
([Preview](commands.md#preview)), which the `flex` query reads with `"preview":
true` for the route under the pointer. For pointer moves and node
drags the previewed definition carries `"route_only": true`: the nodes
are placed and the route is worked out (by the same router, with what
it keeps between calls), and no solid is built, so the preview has no
body and costs the route alone. That route is a quicker, rougher one:
its points at the coarser steps only, with fewer of the passes that bend
it within its limits (the item, and its preview without `route_only`,
take the full route). The `flex` query's `preview` then gives
the nodes, the polyline, the frames, the length and the problems with
their places. `route_only` is refused in a command that is not a
preview. The `flex.*` commands change one
thing each, as one undo step (`Edit Flex1`), and answer with the item as
it is now: `flex` (its uid), `node` (the node made or changed), `nodes`
(the ids in order), `length` and `warnings`.

### Flex > Queries

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid`; `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`); `frames` (default false) | below |
| `flex_items` | | every Flex item before the timeline marker, in timeline order: `{"uid", "name", "item" (its name), "type" (its origin's id, when it has one), "body", "length", "length_parameter" (the name of the parameter that holds it), "mass" (grams, when the item has a mass per length), "warnings" (how many)}`; the rows of a cut list. The `parts_list` query's row of an item's body has the item's name as its `designation`, and `flex` (the item's uid), `length` and `flex_type` (its origin's id) beside it; the body's computed properties have its `Length` |
| `end_ports` | `feature` (optional: only that Pipe's or Flex item's), `body` (optional: only the ports of that body, the one under the pointer; only its faces are looked at), `occurrence` and `context` (optional: where the ports' component was picked, as a node's `on`), `component` (optional, with `occurrence`: the component of the item that will use the ports; the active one when left out) | [End ports](#end-ports) |
| `flex_types` | `text` (optional: only the types whose name or id holds every word), `project` (optional: the project's folder, for the project's types) | [Flex types](#flex-types) |

## The work steps of a sketch

- **Without steps.** A design saved before the steps were recorded, an
  import (`.f3d`, FreeCAD, `.ipt`, …), and a sketch added whole with
  `add_feature`, have none; an `.svg` or `.dxf` inserted with
  `sketch.import_svg` or `sketch.import_dxf` is one step. The `sketch`
  query lists each point, curve, constraint and dimension no step holds
  as a step of its own, without `id` and `kind` (a text no step holds is
  not listed). Nothing is migrated: such a sketch's later edits record
  their own steps beside its items.

## Form: subdivision surfaces from a control cage: `form` and `form.*`

**The definition** (`add_feature`, `edit_feature`, the design file):

```json
{"type": "form", "operation": "new_body",
 "cage": {"vertices": [{"id": 1, "at": [-10, -10, -10]}, {"id": 2, "at": [-10, 10, -10]}],
          "faces": [{"id": 1, "vertices": [1, 2, 3, 4]}],
          "creases": [{"edge": [1, 2]}, {"edge": [2, 3], "sharpness": 2}],
          "corners": [5],
          "symmetry": {"origin": [0, 0, 0], "normal": [1, 0, 0]}}}
```

- `vertices`: each with an `id` (from 1, each once) and its position `at`
  in millimetres in the component's coordinates.

- `faces`: each with an `id` and its `vertices` in order,
  counter-clockwise seen from outside; three or more, each once. Every
  edge (two vertices that follow each other in a face) is in one face or
  two, which run along it opposite ways; every vertex is in a face.

- `creases`: an edge by its two vertices, sharp for good without a
  `sharpness`, or sharp for that many subdivision steps (a fraction blends
  the last), which rounds it a little; `corners`: vertices that stay
  where they are.

- `symmetry` (optional): the cage stores the half on the side `normal`
  points to, its cut on the plane (vertices within 1e-6 mm of it); the
  other half is its mirror image. In the commands and queries the mirrored
  vertices and faces have the negative ids of those they mirror; a vertex
  on the plane is its own image.

- `next_vertex`, `next_face` (in the cage, written once an edit gave or
  took out an id): the ids the next new vertex and face get at least, so
  that an id that went is never given again and a later feature's
  reference to a face that is gone finds no new one. `form.set_cage`
  keeps the earlier cage's.

- `operation`: `new_body` (the default, then left out of the file),
  `join`, `cut`, `intersect` or `new_component`, with `participants` as a
  primitive's; an open cage makes a surface body and is a new body only.

## References between the entries of a command array

A plate w × h (60 × 40) with its bottom left corner at the origin, a top
side that sags 10 mm inwards (a clockwise arc of radius 50), fully
constrained, extruded by t, in one array; changing w or h afterwards
moves the corners they drive ([Point coordinates as
expressions](#point-coordinates-as-expressions-mitcad1897)):

```json
[{"cmd": "add_parameter", "name": "w", "value": 60},
 {"cmd": "add_parameter", "name": "h", "value": 40},
 {"cmd": "add_parameter", "name": "t", "value": 5},
 {"cmd": "sketch.create", "as": "sk"},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l1",
  "start": ["0", "0"], "end": ["w", 0]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l2",
  "start": {"ref": "l1.end"}, "end": ["w", "h"]},
 {"cmd": "sketch.arc", "sketch": {"ref": "sk.uid"}, "as": "a1", "mode": "three_point",
  "start": {"ref": "l2.end"}, "through": [30, 30], "end": [0, "h"]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l3",
  "start": {"ref": "a1.end"}, "end": {"ref": "l1.start"}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "horizontal", "line": {"ref": "l1.made.0"}}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "vertical", "line": {"ref": "l3.made.0"}}},
 {"cmd": "sketch.add_dimension", "sketch": {"ref": "sk.uid"},
  "dimension": {"type": "radius", "curve": {"ref": "a1.made.0"}}},
 {"cmd": "add_feature", "as": "body",
  "def": {"type": "extrude", "profiles": [{"sketch": {"ref": "sk.uid"}, "point": [30, 10]}],
          "extent": {"type": "distance", "distance": "t"}, "operation": "new_body"}}]
```

The arc's `end` is written before `l3` exists, so `l3` starts at
`{"ref": "a1.end"}`, the point at (0, h), although the arc is stored from
there to (w, h); `l3` closes the outline on `{"ref": "l1.start"}`. The
dimension's result has `"status": {"dof": 0, …}`.

## New content under hidden parents is shown

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library),
`import_file` and `paste_new`, shows those occurrences again as part of
its own undo step, so that what it added can be seen (GitHub
mitcad/Mitcad#430: a part inserted from the web into a component under
a hidden parent stayed invisible with no word why).

- The reply's `shown_parents` lists them: `occurrence` (uid), `name`
  (`Fairlead:1`) and `path` (the names from the root,
  `Fairlead:1/Post:1`). The application says it in the status bar
  ("Fairlead:1 was hidden; shown so the new component can be seen."; a
  new body for `add_feature`) and logs `Hidden parents shown: Fairlead:1
  (by insert_component)`.

## Sheet process profiles

```json
{"cmd":"add_feature","def":{"type":"sheet_rules","process":"board","flute":"C",
 "thickness":4,"bend_radius":0.5,
 "allowance":{"type":"crease_table","rows":[
   {"thickness":4,"flute":"C","direction":"across","deduction":3.2},
   {"thickness":4,"flute":"C","direction":"along","side":"inner","allowance":5.1}]},
 "kerf":0.1,"reference_side":"front",
 "bend_relief":{"type":"round","width":1,"depth":2},
 "corner_relief":{"type":"round","width":1,"depth":2}}}
```

`process` is `metal`, `board` or `laser_sheet`; left out, the rules'
component's material gives it: the material's own `sheet_process`
(`create_material` and `edit_material` take it, null takes it away), else
its class's (metal for Metal, laser sheet for Wood and General Plastic),
else metal. Board is never guessed from a class: a board material says so
by its `sheet_process`.
`kerf` (mm, at least 0, default 0) is the width the cutting beam takes
away: Cut sheets compensate for it, and a kerf bend's slits take it as
their width. `flute` names the board's flute for the crease table.

### Sheet process profiles > Finger Joint

```json
{"cmd":"add_feature","def":{"type":"finger_joint","bodies":["F1.b0","F2.b0"],
 "finger_width":12,"clearance":0.1}}
```

Laser-sheet plates that meet at an edge get alternating fingers along it
(`core/model/src/features/finger_joint.rs`). Plates whose faces lie along
the component's axes are planned exactly from their boxes, as below; plates
at any other angle from their slabs (each plate's largest planar face, its
axes and its thickness behind it): where two plates' solids overlap, the
overlap is divided along the line their planes meet on (the cross product
of their normals), each segment's slab, wider by the clearance as below,
kept to the overlap and cut from the plate that does not own it, a third
plate's overlap at a joint's end kept by the first of the three. Plates at
an angle that only touch, one's end on the other's face, are joined where
the end meets the face: the end plate's slab carried on past its end runs
into the other plate there, and the end plate grows its fingers into it as
for touching plates below. Plates that neither overlap nor touch are
refused in words ("the plates do not meet: …"). Two plates meet where their boxes
overlap (a corner prism: each plate drawn to the outside of the joint) or
touch (one plate's end against the other's face). The joint's region is
the overlap, or for touching plates the end's footprint taken through the
other plate's thickness, and runs along its longest side. Its length is
divided into fingers of `finger_width` (default 2.5 times the joint's
thickness): the odd count nearest to the length over the width (the larger
on a tie), or `count` when given. The first plate in `bodies` (the second
with `flip`) takes the fingers at both ends of an odd count; `end_margin`
(default 0) keeps that much at each end whole for it. Each plate's fingers
keep their size and the other plate's slots are wider by `clearance`
(default 0.1 mm) on each side along the joint, so every finger has the
clearance on both sides. Touching plates: the end's plate grows its
fingers into the other plate, which loses them with the clearance. With
more than two bodies every pair that meets is joined; where three plates
meet (a box's corner) the part of the joint inside the third stays with
the plate listed first of the three. Both bodies keep their ids. Refused
in words: fewer than two plates, "the two plates do not meet: …", a count
that is not a whole number from 1 to 1000, "the fingers (… mm) are too
narrow for the clearance of … mm on each side", a plate its slots cut
apart. Slots are `finger_width`, `count`, `clearance` and `end_margin`
(the count unitless). Volumes with OCCT: `cli.sheet_laser_joints`.

### Sheet process profiles > T-Nut Slot

```json
{"cmd":"add_feature","def":{"type":"t_nut_slot","body":"F7.b0","face":"F7:side1",
 "mating_body":"F8.b0","screw_diameter":3,"slot_length":12,"nut_width":5.5,
 "nut_thickness":2.4,"nut_distance":6}}
```

The screw-and-nut joint of laser sheet, beside Mortise and Tenon's tab and
slot (`features/t_nut_slot.rs`): a slot `screw_diameter` plus the
`clearance` (default 0.1 mm) on each side wide and `slot_length` deep from
the planar end face, a pocket `nut_width` plus the clearance on each side
across it and `nut_thickness` plus the clearance on each side deep, its
near side `nut_distance` from the face, both through the plate's thickness;
in `mating_body` (optional) the screw's hole, a cylinder of the slot's
width along the face's normal through that plate. The face's axes are
Mortise and Tenon's (x along its longest straight edge). `count` slots
(default 1) lie in the middles of equal shares of the face's length.
Refused in words: a face that is not planar, "the nut must be wider than
the screw", "the nut's pocket reaches past the slot's end: make the slot
longer", slots that do not fit along the face.

## Panelize

A feature that splits planar faces of a body off as panels of one
thickness (mitcad#2005, GitHub mitcad/Mitcad#423), for cabinetry, with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. The definition is `core/model/src/features/panelize.rs`, what
the document adds (materials, components, names)
`core/model/src/document/panelize.rs`. It has no kernel family of its own:
each slab is the geometry kernel's extrusion of a body face
(`Kernel::extrude_face`) and booleans.

## Mesh tools for reverse engineering

The mesh edits are features in the timeline, as [Convert
Mesh](commands-2.md#convert-mesh)'s Faceted solid is: each makes **new bodies** of the
mesh body and leaves it as it was, and `add_feature` (also at a timeline
position) hides the mesh body in the same undo step and refuses a feature
that fails with its reason, so that nothing changes
(`document/mesh_convert.rs`; a Show When condition on the mesh body stays
and is not followed while the edit is in the timeline, as for Convert
Mesh). A body that is no mesh body is refused in words ("Decimate works on
mesh bodies (triangles from an STL, OBJ or 3MF file); the body picked is
not one"; the body's uid only in the error's detail for agents). What a
feature did is its information (the `infos` of the feature query), in
words. A new mesh body's one face is `<feature>:import(<n>)`.

## Assembly cuts

- **Where the cut lies on the part** is kept with the scope:
  `cut_scope.frames`, one `{"component", "occurrence", "transform"}` per
  included occurrence it machines, the transform from the cut's
  coordinates (its component's at the context occurrence) into the
  machined component's. `add_feature` and `edit_feature` fill in the
  frames missing from where the occurrences are at the cut's place in the
  timeline (an edit: where its last evaluation saw them) and drop those of
  occurrences no longer included. The removed material then stays where
  it is on the part whatever moves the part afterwards: joints and Drive
  Joint, drags, motion studies. A scope without frames (written by hand)
  machines where the occurrences are at the cut.
