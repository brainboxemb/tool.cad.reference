{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "thread_sizes",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/thread_sizes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/thread_sizes.json)

Queries

## Upstream example (not replay-verified)

```json
{
  "query": "thread_sizes",
  "standard": "iso_metric"
}
```

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `thread_sizes` | `standard` (`iso_metric`, `unified`, `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper`, `iso_parallel` or `custom`; all when left out) | `standards`, ISO metric first, then Unified, Whitworth (bolt sizes, then the pipe sizes `G 1/4`), NPT, tyre valve, forming screw and trapezoidal threads (`Tr8x1.5`, the preferred pitch first), ISO 7-1's taper threads (`R`, `Rc`) and its parallel internal ones (`Rp`, `"internal_only": true`: for holes only), and last `custom` (`"custom": true`, no sizes and no classes; its size is given): `standard`, `title` (the thread type's name), `default` (true for ISO metric), `sizes` (smallest first: `size` as the table names it, `10`, `1/4`, `#10`; `major_diameter` mm; `designations`, the coarse pitch or UNC first, each one `thread` and `hole` accept; `"pitch_required": true` where the standard has no coarse pitch, so that the size alone, `M65`, is no designation), `classes_external`, `classes_internal`, `default_class_external` (6g, 2A, Medium, Standard, 7e), `default_class_internal` (6H, 2B, Medium, Standard, 7H); a taper pipe thread's size also `tap_drill` (mm: the minor diameter of the internal thread its effective length into it, NPT's L2 and ISO 7-1's gauge length); a size whose designations name the side (ISO 7-1's taper threads) also `designations_external` (a shaft's: `R 1/4`) and `designations_internal` (a hole's: `Rc 1/4`) |

### Feature definitions > hole

- `thread` (a tapped hole): `standard` (`iso_metric` default, `unified`,
  `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`,
  `iso_taper`, `iso_parallel`, `custom`), `designation`, `class`, `right_handed` (default
  true), `modeled` (ISO metric, Unified, tyre valve, forming screw,
  trapezoidal, custom and NPT only), and `length`, `offset` from where the
  hole's wall starts: the hole's start, or the bottom of its counterbore,
  countersink or counterdrill (the whole wall when left out; the drill
  keeps its `extent`; [Thread depth and fade](#thread-depth-and-fade)), a
  modelled thread's `fade` and an `undercut` ([Thread undercuts from
  public tables](#thread-undercuts-from-public-tables)), and for a
  modelled thread `radial_clearance` and `flank_clearance`; a custom
  thread's `custom` size and a modelled thread's `starts` ([Custom and
  multi-start threads](#custom-and-multi-start-threads-modelled-trapezoidal-threads));
  as for the [thread](#thread) feature.
  - A modelled thread's `ends` as the thread feature's: `run_out` runs the
    grooves out into a countersink's or counterdrill's cone that opens
    away from the thread, `flat` stops them flat with a lip at the cone's
    root. An `add_feature` or `edit_feature` without it gives `run_out`,
    and the design file stores it with every modelled thread; a hole's
    modelled thread stored without `ends` in a design file is read as
    `flat`, so that the hole keeps its shape and the names at its thread's
    ends (saving writes `flat`). Ignored on a cosmetic thread.
  - The bore is the size's basic minor diameter (a custom thread's basis's,
    D − 5H/4 on the ISO metric basis; a trapezoidal thread's D1 = d − P);
    `diameter` is then ignored.
  - A taper pipe thread (`npt`, `iso_taper` `Rc …`) with `"taper": true`
    keeps `diameter`, the tap drill (the `thread_sizes` query's
    `tap_drill`, the Hole panel's default), and tapers the bore from the
    hole's start: 1:16 on the diameter from its minor diameter at the
    opening, down to where it meets the drilled bore, cosmetic or modelled
    (see [thread](#thread)); `diameter` must then be greater than zero.
    Without `taper` its bore is the size's minor diameter, nothing tapers,
    and NPT cannot be modelled.
  - Patterns and mirrors of a tapering hole (or of one with a modelled
    thread) copy the hole feature, not only its tool.

### Feature definitions > thread

- `thread`: `standard` (`iso_metric` default, `unified`, `whitworth`,
  `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper`,
  `iso_parallel`, `custom`: a size of one's own, see [Custom and multi-start
  threads](#custom-and-multi-start-threads-modelled-trapezoidal-threads)),
  `designation` (`M10x1.5`, `M10` for the coarse pitch, `1/4-20 UNC`;
  Whitworth `1/4-20 BSW`, `1/4-26 BSF`, the parallel pipe threads
  `G 1/4`; NPT `1/4-18 NPT` (also `1/2 - 14 NPT`); the taper pipe threads
  of ISO 7-1 `R 1/2` on a shaft and `Rc 1/2` in a hole (the other side's
  fails: "Rc 1/2 is an internal thread; use R 1/2 for a shaft"); ISO 7-1's
  parallel internal pipe threads (`iso_parallel`) `Rp 1/2`, in a hole only
  ([Parallel internal pipe threads Rp](#parallel-internal-pipe-threads-rp));
  the tyre
  valve threads of ISO 4570 `5V1`, `8V1`, … on the 60-degree profile; the
  forming screw threads of ISO 1478 `ST3.5x1.3`, the `ST` may be left
  out; the trapezoidal threads of ISO 2904 `Tr8x1.5`, a multi-start one by
  its lead and pitch `Tr10x4(P2)`), `class` (`6g` external, `6H`
  internal; trapezoidal `7e`, `8e`, `8c`, `9c` external, `7H`, `8H`, `9H`
  internal; Whitworth `Close`, `Medium`, `Free`, `A`, `B` external,
  `Medium`, `Normal`, `A` internal (a pipe thread's `A` is on the internal
  threads of the stored designs); NPT, ISO 7-1 and tyre valve `Standard`;
  checked against the face: a class of the other side fails with the
  class to use, "class 6g is for external threads; use 6H for a hole"),
  `right_handed`. Sizes: `core/model-leaves/data/threads.json` (the
  `thread_sizes` query), and sizes of one's own in thread libraries
  ([Thread libraries of one's own](#thread-libraries-of-ones-own)). An ISO
  metric size lists ISO 261's pitches, the coarse (or first) one first,
  and after them the fine pitches of lens mounts and filter threads on
  ISO 261's own diameters: `M42x1`, `M42x0.75`, `M48x0.75`, `M50x0.75`,
  `M52x0.75`, `M55x0.75` and `M36x1`, on the same basic profile (DIN 13-4
  and DIN 13-5 list these pitches over those diameters), and the finer
  pitches of ISO 261's clause 5.4 (`M10x0.5`, `M50x1`, `M160x2`:
  [Finer ISO metric pitches](#finer-metric-pitches-of-iso-261)),
  a size's pitches from the coarsest to the finest, but the 8 mm of
  `M125x8` to `M300x8` last ([Third choice and lock nut
  threads](#third-choice-and-lock-nut-threads)); a pitch
  the table does not list is a `custom` thread. An NPT size is listed at its pipe's
  outside diameter (`1/16-27 NPT` to `12-8 NPT`, then ASME B1.20.1's sizes
  14 OD to 24 OD: `14-8 NPT`, `16-8 NPT`, `18-8 NPT`, `20-8 NPT` and
  `24-8 NPT`), an ISO 7-1 size at its gauge diameter. A `thread`
  without a `standard` is ISO metric. The G sizes are ISO 228-1's, with
  G 1 3/8, G 3 1/4 and G 3 3/4 of the older British Standard Pipe series
  and G 2 3/8, which no standard defines: its values come from a pipe
  fitting supplier's chart beside ISO 228-1 (11 threads per inch, the
  internal thread's largest minor diameter 67.080 mm), derived by the
  standard's profile and its 0.640 mm minor tolerance: minor diameter
  66.440 mm, major 69.397 mm, pitch diameter 67.918 mm.

#### Feature definitions > thread > Custom threads with a basis, a designation and a class

A custom thread of a `thread` feature or a tapped `hole` may name the
standard it is based on and a designation in its `custom` size, and a
class in its `thread`:

- `thread.class`: none, or one of the basis's classes (`thread_sizes`).
  It is checked as a table size's: a tapped hole refuses an external
  class (`class 6g is for external threads; use 6H for a hole`) and
  changes nothing; a Thread on a shaft with an internal one fails with
  the same words for its side; a class of another standard is refused
  (`unknown Unified thread class 6g`). It is a label: no geometry changes
  with it.

Queries: `thread_sizes`' `custom` entry lists `bases`, each with `basis`,
`title` (the standard's), `classes_external`, `classes_internal` and
`designation_prefix` (`M`, `Tr`; null where the panels' Use Suggested
Designation offers none: `ThreadBasis::suggested_designation` writes
`<prefix><major>x<pitch>` in millimetres with up to four decimals).
`thread_chamfer` and `thread_undercut` take a custom thread's `basis`
beside its `major` and `pitch` (ISO metric when left out).

#### Feature definitions > thread > Thread libraries of one's own

- `thread_sizes` with `"library": true` (and `project`) adds `library`:
  `sizes` (each `library`, `place` (its title), `list`, `id`, `version`,
  `basis`, `designation`, `major` and `pitch` as stored, `major_diameter`
  and `pitch_mm` in mm, `minor_diameter`, `pitch_diameter`, `shadowed`,
  `choosable`, `conflict` when conflicting) and `problems` (`library`,
  `file`, `record`, `message`, `text`). Its class is then file IO.

## Clearance holes by screw size

| Query | Fields | Result |
|---|---|---|
| `hole_sizes` | `size` (`M6`, case and spaces ignored; an inch size as written, [Inch sizes](#inch-sizes); every size of `family` when left out), `family` (`metric` when left out, `inch` or `all`; ignored with `size`), `major` (a thread's major diameter, mm), `thread` (a tapped hole's thread as `thread_sizes` names it: `standard`, `iso_metric` when left out, `size` (`6`) and `designation` (`M6x1`, optional)), `nut_clearance` (mm, 0 or more; 0.3 when left out) | `sizes` (smallest first; with `family` `all` the metric sizes, then the inch ones): `size`, `family` (`metric`, `inch`), `diameter` (the thread's nominal d; an inch size's basic major diameter), `clearance` (`fine`, `normal`, `coarse`), `counterbore` (`diameter`, `depth`), `counterdrill` (`diameter`, `depth`, `angle` 90), `countersink` (`diameter`, `angle` 90, an inch size's 82; left out for M24), `iso_10642_head` and `iso_15065` (the two diameters a metric countersink is the larger of, where the standard has the size); a metric size's `nut` (`across_flats`, `height`: ISO 4032's), `nut_pocket` (`across_flats`, `depth`: the nut with the clearance), from M3 to M12 `thin_nut` and `thin_nut_pocket` (ISO 4035's), in the insert series `insert` (`diameter`, `depth`, `length`: the hole and the insert; `fits`: `fine`, `normal`, `coarse`, the hole of each Fit; an inch size's too, 1/4 and 3/8), with a rivet nut `rivet_nut` ([Rivet nut holes](#rivet-nut-holes)); `fits` (`fit`, `title`: `fine` Fine, `normal` Normal, `coarse` Coarse), `default_fit` (`normal`), `default_size` (`M6`), `family` (the standard of its `fits` and `default_size`: the size's, else `inch` for `family` `inch`, else `metric`), `families` (`family`, `title` Metric or Inch, `fits` with their titles: Fine, Normal, Coarse or Close, Normal, Loose, and `default_size`: `M6`, `1/4`), `nut_clearance` (the clearance used), `standards` (the sections' titles: `clearance`, `counterbore`, `countersink_head`, `countersink`, `nut`, `insert` naming the insert's source, `rivet_nut`, and `inch` with `clearance`, `counterbore`, `countersink_head`); with `major` also `tapped_countersink` (`diameter`, `angle` 90); with `thread` also `tapped_countersink` (from the size's major diameter unless `major` is given; 90° also for an inch thread), `thread_size` (the screw size of an ISO metric size's nominal diameter, `6` is `M6`, or of a Unified size the inch screw (`1/4` for 1/4-20 UNC: the counterbore 7/16 in, 1/4 in deep), as an entry of `sizes`: a tapped hole's counterbore and counterdrill; left out for a size the table lacks (`5.5`, `#12`, `9/16`) and for the other standards) and `thread_bore` (the designation's basic minor diameter D1, the tapped hole's bore; left out without a designation the standard has). A size neither standard has is refused with both lists (`no clearance hole for the screw size M7: the metric sizes are M1.6, …; the inch sizes are #0, …`), and so are a `major` not greater than zero and a negative `nut_clearance` |

### Clearance holes by screw size > Inch sizes

Code: `core/model-leaves/data/hole_sizes.json` (`inch`: `sizes`, `thread_sizes`
and the rows over 1 in), `core/model-leaves/src/features/hole_sizes.rs`
(`InchSize` with optional `clearance`, `counterbore` and `countersink`,
`ScrewFamily`, `clearance_lookup`, `inch_of_thread`,
`inch_thread_sizes`, `inch_name`), `core/model-api/src/hole_sizes.rs`
(`inch_json`), `app/commands/HoleSizes.cpp` (`holeSizeName`,
`loadScrewSize`, `savedScrewSize`).

## Turn Threading from the thread table

- **`turn_thread`** takes `diameter_end` (optional, X2: the crest
  diameter at `z_end`; `diameter` is X1 at `z_start`) and `thread`
  (optional, `{"standard", "designation"}` as `thread_sizes` names them:
  the standard thread the values were filled from); both written only
  when set. X2 not X1 is a tapered thread: every pass follows the cone
  from the run-in (three leads before Z Start, on the cone too) to Z End,
  written as moves (G32 on the Fanuc turning dialect, G33 with the lead
  along the move on LinuxCNC; G76 cuts straight, so no cycle), and after
  each pass the tool comes away along X at Z End to the clearance beyond
  the larger end (inside the smaller one in a bore) and only then goes
  back along Z, never across the cone. A cone that changes its diameter
  by twice its length or more is refused (the lead is along Z).

| Query | Arguments | Result |
|---|---|---|
| `cam_thread_standard` | `standard` (as `thread_sizes`; `iso_metric` when left out), `designation`, `inside` (false), `length` (the length X2 is worked out over; a taper pipe thread's standard length when left out), `pitch` (the pitch the depth is for; the standard's when left out), `tool_angle` (the tool's included angle; the form's when left out), `tip_radius` (a partial-profile insert's); without `designation`, a thread typed without a standard: `pitch` needed ("Give the thread's pitch."), `tool_angle` 60 when left out | A standard thread's numbers as Threading's panel fills them: `designation`, `form` (`iso`, `whitworth`, `npt`, `trapezoidal`), `angle` (the form's), `pitch`, `diameter` (X1: the major diameter outside, the basic minor diameter inside, `d - P` for a trapezoidal nut; a taper pipe thread's at its small end outside and its opening inside), `diameter_end` (X2 over `length`), `length` (none for a straight thread given none), `taper` (the change of the diameter per mm along the axis: 0.0625, or 0), `full_depth` (a full-profile insert's at `pitch`), `depth` (the depth the generation takes when it is left out) or, when the generation would refuse it, `depth_problem` (why, in words: also a `tip_radius` below 0, the other numbers still given). Without `designation` only `full_depth` and `depth` or `depth_problem` at `pitch`, as the generation takes them without a standard (Threading's panel passes the tip the operation's depth takes). Refused in words: a size not in the table, a multi-start thread, `custom`, a `length` not above zero |
| `cam_turn_face` | `setup` (a lathe setup), `input` (`{"kind": "face", "body", "face", "occurrence"}`), `inside` (false), `sub_spindle` (false: the main spindle's work coordinates) | The face in the setup's work coordinates as the generation measures a threaded face for the values left out, and as the panel fills Z Start, Z End and X1 from it: `z_start` (towards the face), `z_end` (towards the chuck), `diameter` (the largest outside, the smallest in a bore); `thread` when the model has one on the face ([The threads CAM reads from the design](manufacturing.md#the-threads-cam-reads-from-the-design)). Refused in words: a setup not on a lathe, a body not in the design, a face not on the turned profile |

## Parallel internal pipe threads Rp

ISO 7-1 has two internal pipe threads for its one external thread, the
taper `R`: the taper `Rc` and the parallel `Rp`. The `standard`
`iso_parallel` is the parallel one, `Rp 1/16` to `Rp 6`, in a `hole`'s
`thread` and in a [thread](#thread) feature on a hole's wall:

- **Inside only.** On a shaft it fails with the thread to use: "Rp 1/2 is
  an internal thread; use R 1/2 for a shaft". The `thread_sizes` query
  gives the standard `"internal_only": true`; the Thread panel does not
  offer it once a shaft is picked, nor Threading (turning) while its Side
  is Outside.

## Finer metric pitches of ISO 261

Where the pitches of ISO 261's table are not fine enough, its clause 5.4
provides for finer ones. The ISO metric sizes (`iso_metric`; `thread`,
`hole`, hole callouts, `cam_thread_standard`, `thread_sizes`) have 64 of
them:

| Pitch (mm) | Sizes |
|---|---|
| 0.5 | M6 to M12, M14 to M18, M20, M22 |
| 0.75 | M12, M14 to M18, M20, M22, M24 to M28, M30, M32, M33 |
| 1 | M26, M32, M33, M38, M39, M40, M45, M48, M50, M52, M55, M56, M60, M64, M68, M72, M76 |
| 1.5 | M85 to M130 (each size listed), M140, M150 |
| 2 | M160, M170, M180, M190, M200 |

- **The rule:** on the table's own diameters but 35 mm and those added
  later ([Third choice and lock nut
  threads](#third-choice-and-lock-nut-threads)), each of 0.5, 0.75,
  1, 1.5, 2 and 3 mm that is finer than the size's finest pitch of ISO
  261's table, up to Table 1's largest diameter for the pitch: 0.5 mm to
  22, 0.75 mm to 33, 1 mm to 80, 1.5 mm to 150, 2 mm to 200, 3 mm to 300
  mm (at 3 mm every size has it already). `M24x0.5`, `M35x0.75`,
  `M160x1.5` and `M220x2` are not sizes: use a `custom` thread.

- They are sizes like the others: the same basic profile (`M10x0.5`: minor
  diameter 9.458734, pitch diameter 9.675240 mm) and classes. The size
  alone (`M10`) is still the first pitch.

- **What was there before stays as it was.** A scaled copy of a tapped
  hole (`size_step`) takes one of them only when the hole's own thread is
  one: M50x1 at 45 mm is M45x1, M50x0.75 at 45 mm M45x1.5 as before. A
  `custom` thread without a designation is named by its numbers (`50x1`)
  at these sizes too.

## Third choice and lock nut threads

The thread table (`thread`, `hole`, hole callouts, `cam_thread_standard`,
`thread_sizes`) has every diameter and pitch of ISO 261:1998's table, the
trapezoidal sizes of ISO 2902 and ISO 2904 up to 300 mm, and the
trapezoidal threads of rolling bearings' lock nuts and sleeves (ISO 2982).
Of them, these came after the first table:

| Standard | Sizes |
|---|---|
| `iso_metric` | M58, M62, M65 and M75 at 4, 3, 2 and 1.5 mm; M70 at 6, 4, 3, 2 and 1.5; M78x2, M82x2; M135 and M145 at 6, 4, 3 and 2; M155, M165, M175, M185, M195, M205, M215, M225, M235 and M245 at 6, 4 and 3; M210 and M230 at 8, 6, 4 and 3; M255, M265, M275, M285 and M295 at 6 and 4; M270 and M290 at 8, 6 and 4 |
| `iso_metric`, 8 mm pitch | M125, M130, M140, M150, M160, M170, M180, M190, M200, M220, M240, M250, M260, M280, M300 |
| `trapezoidal` | Tr85 to Tr200 every 5 mm and Tr210 to Tr300 every 10 mm, three pitches each, the preferred one first (`Tr100x12`, `Tr100x4`, `Tr100x20`) |
| `trapezoidal`, lock nuts and sleeves | `Tr210x4`, `Tr220x4`, `Tr230x4`, `Tr240x4`, `Tr250x4`, `Tr260x4`, `Tr280x4`, `Tr300x4`; Tr320 to Tr500 every 20 mm at 5 mm (`Tr320x5`) |

- **No coarse pitch, no bare size.** The new ISO metric diameters and
  Tr320 to Tr500 have no coarse or preferred pitch in their standards:
  `M65` fails ("M65 has no coarse pitch: give its pitch too"), `M65x2` is
  the thread. `thread_sizes` marks such a size `"pitch_required": true`.
  The sizes that were there before keep their first pitch for the size
  alone: `M125` is `M125x6`, and `M125x8` is the last of its size.

- **What was there before stays as it was.** A scaled copy of a thread
  that the table had before (`size_step`, Scale) never takes one of these
  sizes: M64x2 at 65 mm stays M64x2. A copy of one of them takes the
  nearest pitch of the size: M65x2 at 62 mm is M62x2. A `custom` thread
  without a designation keeps its numbers for its name (`65x2`) at these
  sizes, and a design's custom thread stays custom.

- Bearing sleeves above 500 mm (Tr530x6 to Tr1060x8) are not sizes: use a
  `custom` thread based on `trapezoidal`.

```json
{"cmd": "add_feature", "def": {"type": "thread",
  "faces": [{"body": "F2.b0", "face": "F2:side(c1)"}],
  "thread": {"designation": "M65x2", "class": "6g"}}}
```

### CAM: Drill and holes > The holes of a setup's bodies

- With `tool_search` (`{smaller, larger, skip}`: how much smaller and
  larger a drill may be than the holes, 0.1 and 0.5 mm when left out, and
  the places not searched: `setup`, `machine`, `crib`, a library as
  `user/<file id>` or `project/<file id>`), a drilling's answer also has
  `tool`: the drill for its holes from those places in their order
  (`{sources, holes, diameters, threaded, smaller, larger, pick, short,
  message}`, a `pick` with its place, name, diameter, flute length and
  the flute length needed). A tapped hole's drill is its thread's tap
  drill: a straight thread's major diameter less its pitch, a taper pipe
  thread's `tap_drill` of the `thread_sizes` query.

### CAM: Drill and holes > Make Hole Operations

`cam_hole_plan` gives Make Hole Operations' plan for a milling setup,
ready for `cam_operation_add`; nothing is changed:

- `rows`: the setup's holes in groups (as `cam_holes`' `groups`) within
  `min` and `max`, each `{group, count, holes, diameter, drill_diameter,
  thread, depth, end, top, steps, tool, ticked, number, reason, note,
  bore, operation}`:
  `drill_diameter` the diameter its drill is chosen for (a tapped group's
  tap drill, 17.473 for 1/2-14 NPT, as the `thread_sizes` query's
  `tap_drill`), `tool` the drill the rule of `cam_holes`' `tool_search`
  picks for it, `number` the machine's tool number when the
  tool is the setup's or the machine's (or the one chosen in `tools`),
  `ticked` false for a group in `skip_groups` or with a `reason` it is not
  drilled here ("Partial holes (cut open at an edge): not drilled here.",
  "Not open from this setup's side.", "No drill this large (the largest
  searched is Ø…): use a Pocket or a Helical Bore."), `bore` the end mill
  at hand that bores the group and `operation` `helical_bore` when it is
  planned so ([Helical Bore in Make Hole
  Operations](#helical-bore-in-make-hole-operations)), `note` for a tapped group
  ("…: tap drill only, tapping later.") or a stepped one ("Stepped
  (counterbore Ø…): drilled only, the counterbore later.").

### CAM: turning on a lathe > Turning operations

| Kind (`kind`) | Fields | What it does |
|---|---|---|
| `{"type": "turn_face"}` | `depth_of_cut` (Z per pass), feed 0.2 mm/rev; `limit_x` | The front from the stock's face to the part's, from outside the stock to the centre (or into the stock's bore, or to `limit_x` and out along the face) |
| `{"type": "turn_rough", "side": "outside" \| "inside", "plunge"}` | `depth_of_cut` (2 mm or the insert's), `stock_to_leave` 0.2 (`stock_to_leave_z` half of it), feed 0.25; `plunge` `"none"` when left out | Passes along Z, backing off at 45 degrees, then once along the contour; grooves are bridged (left to grooving), a wall leaning back taken as a shoulder; the cycle G71. `plunge` (`"none"`, `"tool"`, `"free"`): into undercuts pocket by pocket, written as moves ([Turn Roughing into undercuts](#turn-roughing-into-undercuts)) |
| `{"type": "turn_finish", "side", "plunge"}` | feed 0.1; `plunge` `"none"` when left out | Once along the contour; G70 over the blocks of an earlier roughing of the same contour. `plunge` (`"none"`, `"tool"`, `"free"`): into undercuts ([Turn Finishing into undercuts](#turn-finishing-into-undercuts)), deeper than the insert cuts after a roughing that leaves less ([Turn Roughing into undercuts](#turn-roughing-into-undercuts)) |
| `{"type": "turn_drill", "cycle", "depth", "tip", "peck"}` | `depth` from the part's face; left out, for the part's own bore: through it, 2 mm past the part's back, or the tip at the bottom of a blind one; `tip` true: the tip gets to the depth, false (left out): the full diameter does, the point deeper; `peck` `"none"`, `"chip_break"` or `"full_retract"`, left out: `"full_retract"` for a twist drill deeper than 3 times its diameter, else `"none"`; `turning.peck` the depth of a peck (the drill's diameter) | A hole on the spindle's axis, the part turning at a constant speed (`G97`), the drill at X0 in a holder that stands still: a drill, a spot drill, a countersink or a reamer, on a lathe without live tools too. Written as plain moves. A note (`cam_generate`'s `notes`, `cam_post`'s `warnings`) says a spindle that turns counterclockwise and a drill that comes out behind the stock, inside the chuck. `turn_rough` and `turn_finish` inside after it start in its hole when the stock has no bore, and are refused when its full diameter is not deep enough |
| `{"type": "turn_drill", "cycle": "tapping", "depth"}` | `cycle` left out: `"tapping"` with a tap, else `"drilling"`; `depth` from the part's face to the tap's end, left out only for a bore through the part (2 mm past its back); the pitch and the hand are the tap's, `cutting.spindle_rpm` the speed (6 m/min at the tap's diameter); no feed, no pecks | A thread tapped in the hole on the spindle's axis, the part turning at a constant speed, the right way for the tap's hand. Written by the LinuxCNC turning dialects as one `G33.1 Z K`, refused in words by the others: a tap is never written as plain moves. Without a drilling, a boring or the stock's own bore before it, or after a hole too narrow or not deep enough, `cam_generate` has a finding (`"kind": "hole"`) and `cam_post` a `warnings` entry; it is generated and written all the same. Too narrow is narrower than the tap's `tap_drill`, else its diameter less the pitch (less half of it for a forming tap); a cutting tap without a `tap_drill` in a hole on the axis whose Hole feature has a taper pipe thread of its size goes by that thread's `tap_drill` of the `thread_sizes` query (17.473 for 1/2-14 NPT). One that ends inside the stock has a note in `cam_generate`: `G33.1` runs on past its end until the spindle has turned back |
| `{"type": "turn_groove", "side", "z_from", "z_to"}` | the groove's Z, or the groove's bottom face as the input; `peck`, feed 0.05 | Plunges as wide as the insert between the Z, down to the profile there |
| `{"type": "turn_part_off", "z"}` | `z` the part's back when left out; `peck`, feed 0.05 | The blade's side towards the face cuts at the back, down to the axis |
| `{"type": "turn_thread", "side", "pitch", "diameter", "diameter_end", "z_start", "z_end", "depth", "tip_radius"}`, `thread` | the diameter (major outside, minor inside) and the Z, or the threaded face as the input; `depth` 0.6134 of the pitch outside, 0.5413 inside, for a partial-profile insert corrected for its tip (`tip_radius`, the operation's Insert Tip Radius, else the tool's); `depth_of_cut` the first pass (a third of the depth) | Passes at a constant spindle speed, each the square root of its number deeper, then a finishing pass; the cycle G76. `diameter_end` (X2 at `z_end`; `diameter` is X1 at `z_start`): a tapered thread when X2 is not X1, every pass along the cone, written as moves (no G76). `thread` `{"standard", "designation"}`: a standard thread's form sets the depth left out, and a taper pipe thread's 1:16 an X2 left out ([Turn Threading from the thread table](holes-machine-elements.md#turn-threading-from-the-thread-table)) |

### CAM: Thread Milling > A Thread Milling's kind

- The thread, one of:
  - nothing: the one the design has on the picked holes or bosses (its size,
    hand, start and depth; [The threads CAM reads from the
    design](#the-threads-cam-reads-from-the-design));
  - `thread` `{standard, designation}`: a size of the thread table
    (`thread_sizes`);
  - `diameter` (the major diameter) and `pitch`, with `starts` (1).
