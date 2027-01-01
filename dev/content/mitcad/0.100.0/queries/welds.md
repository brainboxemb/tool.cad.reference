{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "welds",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/welds.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/welds.json)

Queries \> welds

## Native reference text

### welds

Lists the design's [weld](#weld) features in timeline order with their
totals (the welds that are built).

```json
{"query": "welds"}
```

```json
{"count": 1, "length": 200.0, "volume": 2500.0, "mass": 0.019625,
 "welds": [{"uid": "F3", "name": "Weld1", "kind": "fillet", "side": "arrow", "bead": "solid",
            "process": "135", "size": 5.0, "leg2": 5.0, "penetration": 0.0, "corner": 90.0,
            "body": "F2.b0", "other": "F1.b0",
            "parts": ["Body2", "Body1"], "status": "ok", "joints": 2,
            "edges": ["E{F2:side0|F2:side1}", "E{F2:side1|F2:side2}"], "welds": 2, "spots": 0,
            "all_around": false, "length": 200.0, "section": 12.5, "volume": 2500.0,
            "material": "Steel", "mass": 0.019625}]}
```

A row's `status` is `ok`, `error` (with the `error` a person reads),
`suppressed` or `rolled_back`; a weld not built has no joints, length,
volume or mass. `length` is the welds' total length along their joint
edges (mm, spots 0), `section` the bead's section (mm², a spot's nugget's
round section), `volume` the filler metal's (mm³: a solid bead's as the
kernel measures it, a cosmetic one's its section along its length and round
its corners; spot and stake welds lay none), `mass` the filler's (kg) of
the density of the first part's material (steel when it has none),
`all_around` whether the joint edges close a loop, with no gap along them. A
fillet that leaves places of its joint out
([below](#fillet-welds-leaving-a-flat-out)) has them as `gaps`,
each its `length` along the edge (mm) and its middle `at`; they are in no
length, volume or mass. A fillet's row has its
second leg `leg2` and its `penetration` (also where the definition leaves
them out), its `root_gap` where it has one, its `bevel_height` and
`gap_height` where the definition has them and, when built, the `corner` it lies in (degrees between the
parts' faces); a groove's its bevel angles `bevel1` and `bevel2`, their sum
`angle` (degrees), its root gaps `root_gap1` and `root_gap2` on the two
sides of the joint and their sum `root_gap` (mm) and its `cap_overlap` where
the definition has it. Either has `gap_depth`, `contour` and `contour_height`
where the definition has them, and `fill_gap` when it is `false`. An intermittent weld has
its `weld_length`
and `pitch`, a spot weld's its `pitch`.

`parts_list` and `build_cut_list` take `"welds": true`: their answers then
carry the same rows as `welds` beside their own (the Bill of Materials' and
the cut list's exports list the welds after their tables).


### Feature definitions > weld

- `edges`: the joint edges to weld, names on the first part; left out:
  found on the parts as they are at the weld's point of the timeline (per
  kind, below), so that the weld follows the parts when they change or
  move. An edge may be named by a whole face that lies in pieces (a round
  end crossed by the other part's closing line); the weld and the
  [`welds`](#welds) query have it by the part's own name for it, between the
  piece and the other face.

A straight weld is its section extruded along its joint edge, a round one
(a round tube's end) the section revolved about the circle's axis, one
along any other curve (a spline, an ellipse) the section swept along the
edge. The parts keep their ids and are not modified, but by a solid groove
weld's preparation and a solid fillet weld's `penetration`. A fillet wrapped
round a corner of the joint is wrapped there with its part outside the first
part. The weld's result keeps its joint edges, its welds
along them and their totals in its inputs (`feature_inputs` lists the
welds' runs as polylines in `edges`), which the [`welds`](#welds) query,
the lists and drawings read; welds are not kept in the result store (their
runs are made again on opening).

#### Feature definitions > weld > Gap, bevel height and contour of a weld

The section and the volume of the [`welds`](#welds) query have the filled gap
and the contour in them. A cosmetic bead changes no part here either.

## Groove welds along seams and gaps

A `groove` [weld](#weld) needs no contact: it also joins two
faces that look at each other across a gap, the *lips* of a seam. They are
of two parts set apart by their root gap, or of one part named as both
`body` and `other`, such as a tube rolled of sheet:

- The [`welds`](#welds) row of a part's own seam has the part once in
  `parts`; its `root_gap` is the definition's, 0 for one that takes the gap
  as it is.

## Fillet welds leaving a flat out

Along a curved joint edge the corner between the parts may open until their
faces lie nearly flat to each other: a branch pipe set so far to the side
that it touches the main pipe's side leaves no corner where they touch. A
[fillet weld](#weld) stops before such a place and goes on where it fits
again:

- **What is said.** The weld is built with a warning ("the weld is not
  complete: it leaves out the places where the parts' faces lie too flat to
  each other for a fillet weld of this size"), in its preview too. The
  notice's `places` are a box about each gap, or the edge where a whole edge
  is left out. The [`welds`](#welds) row has its `gaps`, and the weld is not
  all around, nor is its symbol on a drawing, whose arrow points at the
  welded part of the edge.

### Component libraries > The parts list

| Query | Fields | Result |
|---|---|---|
| `parts_list` | `properties` (a list of keys `Key` or `Set/Key`, [Properties](parameters.md#properties)); `view` (`list`, the default: every component; `structured`: as the assembly nests them; `parts`: the parts the design is made of; another is refused: `there is no view tree; ...`); `kind` (kinds, any case, `Sheet metal` read as `Sheet part`: only rows of these; every kind when empty or left out; a kind that is none is refused: `there is no kind Gadget; the kinds are Sheet part, ...`); `bom_structure` (structures, any case: only rows of these; every one when empty or left out; one that is none is refused: `there is no BOM Structure Ghost; the structures are Normal, ...`); `group_identical` (default false; true: equal measured parts combined); `welds` (true: the `welds` query's rows beside); `order` (true: each row's `order_parts`, [Order lists](#order-lists)); `equal_parts` (true: each row's `equal_parts`, below) | `rows`, one per component other than the root in the order they were made, each with `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `license_name` (the licence as the lists name it; both null for a component under the MitCad Part Library Licence, which asks nothing of the design), `authors`, `url`, `supplier`, `part_number`, `supplier_url`, `supplier_parts` and `supplier_parts_text`, `kind`, `bom_structure`, `owner` with `edit` (or `owners`), a component with options its `options` (as `library_parts`' gives them), a gear drive's parts `gear_drive`, and with `properties` each row's `properties` (the text of each key's value or null) and, while the digit group separator is on, `properties_plain`; then the purchased rows; `group_identical` as read; with `view` `structured` or `parts` the view's rows and `view`, `totals`; a filtered answer `kinds` and `bom_structures`; with `welds`, `welds` |

- **Welds.** With `welds` the answer carries the rows of the `welds` query
  beside its own ([The `welds` query](solid-features.md#welds)).

### BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields; a frame's with `frame` | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `axis`, `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge`, `lines` or `parallel`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians), `snaps` (on a side: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap`, `grid`, `inline` or `flush_face` (with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them; where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `closing` ([Frames of members](#frames-of-members)), `points` ([Members by two points](#members-by-two-points)), `spacing` ([Spacing sets](#spacing-sets)), `lines` ([Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`), and a slot connector's `flip`, `flipped`, `flips`, `slot`, `slots`, `slot_frame`, `leans` and `frames` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); wood fasteners' `size` ([Wood fasteners](#wood-fasteners)); joinery's `cuts` ([Joinery](#joinery)). A frame: [BUILD: timber frames](#build-timber-frames), *Preview*. All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset; or null), `flip`, `rotate`, `tilt` (radians, 0 square), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it; a part that slides with no `from` recorded, a bearing on a shaft: from end A; a part on a plane or a face: its offset along the normal; else null), `from_ends` (a part whose `from` is set: `{a, b}`, where the axis of the part it is on meets its end A and its end B, in the design, `b` null when that has no length; else null), `ground` (true for a part on a plane or a face), `slides` (true for a part that slides on another by its joint, a carriage on its rail), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null when its joint has none; else null); and by what the part is: `along` ([Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `kind`, `grade`, `set`, `spacing`, `cuts` and `board` ([Lists](#lists)), `seating` ([Wood fasteners](#wood-fasteners)), `frame`, `member`, `framing` and `frame_component` ([BUILD: timber frames](#build-timber-frames)), `frame_name` and `frame_kind` ([A frame along sketch lines](#a-frame-along-sketch-lines)), `end_cap`, `end_caps`, `cut_back` and `slotted` ([End caps](#end-caps)), `trims` ([Ends trimmed to a face](#ends-trimmed-to-a-face)), `grain` ([Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` ([A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)), `section` (`{sketch, region}` for a profile whose section is a sketch's region, else null, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section)) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there), `connection` (what connects them, or null) and `alike` ([Connections](#connections)), `wood` (two timber members, [Lists](#lists)); *How junctions are found* below |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* |
| `build_cut_list` | `kerf` (optional, default 3 mm), `allowance`, `prices` and `welds` ([The cut list](#the-cut-list)) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null; a hole's `place` and `own`, [Connections](#connections)), `codes` (how the ends are ordered with their holes, [Connections](#connections)), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size, or a part of a source with text options ([Text options of a placed part](#text-options-of-a-placed-part)), `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `sheets` and `sheet_totals` (the panels), `plates` (end caps' plates), and with timber, profiled boards, `allowance`, `prices` or `welds` the fields of [The cut list](#the-cut-list). `other`: the parts list's rows of everything not in `rows`, `sheets` or `plates`. `left_out`: each profile or panel it cannot list, empty when it lists them all, `{component, reason}`, the reason in words ([The source of a Build part](#the-source-of-a-build-part)) |
| `build_host` | | the BUILD host (*Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > The cut list

- **Welds** (`"welds": true`): the answer carries the design's weld rows
  as `welds` beside its own ([solid-features.md](solid-features.md),
  *The `welds` query*).

## Piping

The answer: `component`, `occurrence`, `name`, `joint`, `bound_length` (a
pipe with `to`), `set` (a list of `{"role", "component", "occurrence",
"name"}`, the roles `flange`, `gasket`, `washer`, `bolt`, `nut`), `welds`, `next`
(`{"occurrence", "frame"}`, the free end a line goes on from: the one
across from the joined end, a tee's run) and `warnings` (what of a flange
set no library has, a seam that cannot be made, walls that differ, another
component than the one given). One undo step.

- `build_piping_cells`: `cells`, the placed piping components in the order of
  the timeline, each with the features that the timeline shows as its one
  cell: `occurrence`, `path` (from the root), `component`, `name`, `head` (the
  feature the cell stands at: the joint, or the component's first feature),
  `joint`, `bound_length` (null without), `welds` (with a component placed
  before it), `component_features` (what the library component came with; of
  a component placed several times in its earliest cell only) and `fasteners`
  (`{"component", "name", "occurrences", "features"}` of the bolts, washers
  and nuts in its holes). The matching flange and the gasket have cells of
  their own. Nothing is stored for it.

## All welds of a frame

The answer: `welds` (`uid`, `kind`, `components`, `size`, `length`),
`count`, `group`, `welded` and `bolted` (how many pairs were left alone),
`left_out` (`components`, `names`, `reason`) and `warnings`. Nothing to
weld is refused in words. The query `build_frame_welds` with `input` (the
same fields) tells the same without changing the design, each weld with
its `lines` (points in the design's coordinates), and a refusal as
`problem`.
