{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "thread_sizes",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/thread_sizes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/thread_sizes.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `thread_sizes` | `standard` (`iso_metric`, `unified`, `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper` or `custom`; all when left out) | `standards`, ISO metric first, then Unified, Whitworth (bolt sizes, then the pipe sizes `G 1/4`), NPT, tyre valve, forming screw and trapezoidal threads (`Tr8x1.5`, the preferred pitch first), ISO 7-1, and last `custom` (mitcad#893: `"custom": true`, no sizes and no classes; its size is given): `standard`, `title` (the thread type's name), `default` (true for ISO metric), `sizes` (smallest first: `size` as the table names it, `10`, `1/4`, `#10`; `major_diameter` mm; `designations`, the coarse pitch or UNC first, each one `thread` and `hole` accept), `classes_external`, `classes_internal`, `default_class_external` (6g, 2A, Medium, Standard, 7e), `default_class_internal` (6H, 2B, Medium, Standard, 7H); a taper pipe thread's size also `tap_drill` (mm: the minor diameter of the internal thread its effective length into it, NPT's L2 and ISO 7-1's gauge length, mitcad#733) |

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

- `thread`: `standard` (`iso_metric` default, `unified`, `whitworth`,
  `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper`,
  `custom`: a size of one's own, see [Custom and multi-start
  threads](#custom-and-multi-start-threads-modelled-trapezoidal-threads)), `designation` (`M10x1.5`, `M10` for the coarse
  pitch, `1/4-20 UNC`; Whitworth `1/4-20 BSW`, `1/4-26 BSF`, the parallel
  pipe threads `G 1/4`; NPT `1/4-18 NPT` (also `1/2 - 14 NPT`); the taper
  pipe threads of ISO 7-1 `R 1/2` on a shaft and `Rc 1/2` in a hole (the
  other side's fails: "Rc 1/2 is an internal thread; use R 1/2 for a
  shaft"), mitcad#733; the tyre valve threads of ISO
  4570 `5V1`, `8V1`, … on the 60-degree profile, mitcad#59; the forming
  screw threads of ISO 1478 `ST3.5x1.3`, the `ST` may be left out; the
  trapezoidal threads of ISO 2904 `Tr8x1.5`, a multi-start one by its lead
  and pitch `Tr10x4(P2)`, mitcad#449), `class` (`6g`
  external, `6H` internal; trapezoidal `7e`, `8e`, `8c`, `9c` external, `7H`,
  `8H`, `9H` internal; Whitworth `Close`, `Medium`, `Free`, `A`, `B`
  external, `Medium`, `Normal`, `A` internal (a pipe thread's `A` is on
  the internal threads of the stored designs); NPT, ISO 7-1 and tyre valve `Standard`;
  checked against the face: a class of the other side fails with the class
  to use, "class 6g is for external threads; use 6H for a hole"),
  `right_handed`. Sizes: `core/model/data/threads.json` (the
  `thread_sizes` query). An ISO metric size lists ISO 261's pitches, the
  coarse (or first) one first, and after them the fine pitches of lens
  mounts and filter threads on ISO 261's own diameters (mitcad#3869):
  `M42x1`, `M42x0.75`, `M48x0.75`, `M50x0.75`, `M52x0.75` and
  `M55x0.75`, and `M36x1` (mitcad#3908), on the same basic profile
  (DIN 13-4 and DIN 13-5 list these pitches over those diameters); a
  pitch the table does not list is a `custom` thread. An NPT size is listed at its pipe's outside
  diameter, an ISO 7-1 size at its gauge diameter.

## Turn Threading from the thread table and the picked face

- **`turn_thread`** gets `diameter_end` (optional, X2: the crest diameter
  at `z_end`; `diameter` is X1 at `z_start`) and `thread` (optional,
  `{"standard", "designation"}` as `thread_sizes` names them: the standard
  thread the values were filled from); both written only when set. X2 not
  X1 is a tapered thread: every pass follows the cone from the run-in (three
  leads before Z Start, on the cone too) to Z End, written as moves (G32 on
  the Fanuc turning dialect, G33 with the lead along the move on LinuxCNC;
  G76 cuts straight, so no cycle), and after each pass the tool comes away
  along X at Z End to the clearance beyond the larger end (inside the
  smaller one in a bore) and only then goes back along Z, never across the
  cone. A cone that changes its diameter by twice its length or more is
  refused (the lead is along Z).

| Query | Arguments | Result |
|---|---|---|
| `cam_thread_standard` | `standard` (as `thread_sizes`; `iso_metric` when left out), `designation`, `inside` (false), `length` (the length X2 is worked out over; a taper pipe thread's standard length when left out), `pitch` (the pitch the depth is for; the standard's when left out), `tool_angle` (the tool's included angle; the form's when left out), `tip_radius` (a partial-profile insert's); without `designation` (mitcad#3641), a thread typed without a standard: `pitch` needed ("Give the thread's pitch."), `tool_angle` 60 when left out | A standard thread's numbers as Threading's panel fills them: `designation`, `form` (`iso`, `whitworth`, `npt`, `trapezoidal`), `angle` (the form's), `pitch`, `diameter` (X1: the major diameter outside, the basic minor diameter inside, `d - P` for a trapezoidal nut; a taper pipe thread's at its small end outside and its opening inside), `diameter_end` (X2 over `length`), `length` (none for a straight thread given none), `taper` (the change of the diameter per mm along the axis: 0.0625, or 0), `full_depth` (a full-profile insert's at `pitch`), `depth` (the depth the generation takes when it is left out) or, when the generation would refuse it, `depth_problem` (why, in words: also a `tip_radius` below 0, the other numbers still given). Without `designation` only `full_depth` and `depth` or `depth_problem` at `pitch`, as the generation takes them without a standard (Threading's panel passes the tip the operation's depth takes). Refused in words: a size not in the table, a multi-start thread, `custom`, a `length` not above zero |
| `cam_turn_face` | `setup` (a lathe setup), `input` (`{"kind": "face", "body", "face", "occurrence"}`), `inside` (false), `sub_spindle` (false: the main spindle's work coordinates) | The face in the setup's work coordinates as the generation measures a threaded face for the values left out, and as the panel fills Z Start, Z End and X1 from it: `z_start` (towards the face), `z_end` (towards the chuck), `diameter` (the largest outside, the smallest in a bore). Refused in words: a setup not on a lathe, a body not in the design, a face not on the turned profile |

## Inch clearance holes over 1 in

Code: `core/model/data/hole_sizes.json` (`inch`: `sizes`, `thread_sizes`
and the rows over 1 in), `core/model/src/features/hole_sizes.rs`
(`InchSize` with optional `clearance`, `counterbore` and `countersink`,
`inch_thread_sizes`, `inch_name`), `core/model-api/src/hole_sizes.rs`
(`inch_json`), `app/commands/HoleSizes.cpp` (`holeSizeName`,
`loadScrewSize`, `savedScrewSize`). Tests:
`features::hole_sizes::tests::inch_sizes_have_their_clearance_holes_and_recesses`,
`features::hole_sizes::tests::a_clearance_size_is_metric_or_inch`
(`core.model`), `core/model-tests/features-holes/src/hole_size_tests.rs`
(`inch_sizes_over_one_inch_have_their_holes_and_recesses`,
`a_size_written_with_its_pitch_is_kept`), ctest `app.unit`
(`app/tests/hole_sizes.cpp`, `pitchWrittenTests`).

## Clearance holes and recesses by screw size

| Query | Fields | Result |
|---|---|---|
| `hole_sizes` | `size` (`M6`, case and spaces ignored; every size when left out), `major` (a thread's major diameter, mm), `thread` (a tapped hole's thread as `thread_sizes` names it, mitcad#980: `standard`, `iso_metric` when left out, `size` (`6`) and `designation` (`M6x1`, optional)) | `sizes` (smallest first): `size`, `diameter` (the thread's nominal d), `clearance` (`fine`, `normal`, `coarse`), `counterbore` (`diameter`, `depth`), `counterdrill` (`diameter`, `depth`, `angle` 90), `countersink` (`diameter`, `angle` 90; left out for M24), `iso_10642_head` and `iso_15065` (the two diameters the countersink is the larger of, where the standard has the size); `fits` (`fit`, `title`: `fine` Fine, `normal` Normal, `coarse` Coarse), `default_fit` (`normal`), `default_size` (`M6`), `standards` (the sections' titles: `clearance`, `counterbore`, `countersink_head`, `countersink`); with `major` also `tapped_countersink` (`diameter`, `angle` 90); with `thread` also `tapped_countersink` (from the size's major diameter unless `major` is given), `thread_size` (the screw size of an ISO metric size's nominal diameter, `6` is `M6`, as an entry of `sizes`: a tapped hole's counterbore and counterdrill; left out for a size the table lacks, `5.5`, and for the other standards; a Unified size's inch screw since mitcad#3034, see [Inch clearance holes](commands.md#inch-clearance-holes-mitcad3034)) and `thread_bore` (the designation's basic minor diameter D1, the tapped hole's bore; left out without a designation the standard has). For printed parts (mitcad#1518) each size also has `nut` (`across_flats`, `height`: ISO 4032's), `nut_pocket` (`across_flats`, `depth`: the nut with the clearance) and, in the insert series, `insert` (`diameter`, `depth`, `length`: the hole and the insert; `fits`: `fine`, `normal`, `coarse`, the hole of each Fit, mitcad#3865; an inch size's too, 1/4 and 3/8); the answer has `nut_clearance` (the clearance used: the field `nut_clearance`, mm, 0 or more, else 0.3) and `standards` also `nut` and `insert` (naming the insert's source). A size the table lacks is refused (`no clearance hole for the screw size M7: the metric sizes are M1.6, …; the inch sizes are #0, …`; the inch sizes and `family`: [Inch clearance holes](commands.md#inch-clearance-holes-mitcad3034)), and so are a `major` not greater than zero and a negative `nut_clearance` |
