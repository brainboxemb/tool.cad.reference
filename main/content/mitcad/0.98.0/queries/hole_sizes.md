{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "hole_sizes",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/hole_sizes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/hole_sizes.json)

Clearance holes and recesses by screw size

## Upstream example (not replay-verified)

```json
{
  "query": "hole_sizes",
  "size": "M6"
}
```

## Native reference text

Clearance holes and recesses by screw size

| Query | Fields | Result |
|---|---|---|
| `hole_sizes` | `size` (`M6`, case and spaces ignored; an inch size as written, [Inch sizes](#inch-sizes); every size of `family` when left out), `family` (`metric` when left out, `inch` or `all`; ignored with `size`), `major` (a thread's major diameter, mm), `thread` (a tapped hole's thread as `thread_sizes` names it: `standard`, `iso_metric` when left out, `size` (`6`) and `designation` (`M6x1`, optional)), `nut_clearance` (mm, 0 or more; 0.3 when left out) | `sizes` (smallest first; with `family` `all` the metric sizes, then the inch ones): `size`, `family` (`metric`, `inch`), `diameter` (the thread's nominal d; an inch size's basic major diameter), `clearance` (`fine`, `normal`, `coarse`), `counterbore` (`diameter`, `depth`), `counterdrill` (`diameter`, `depth`, `angle` 90), `countersink` (`diameter`, `angle` 90, an inch size's 82; left out for M24), `iso_10642_head` and `iso_15065` (the two diameters a metric countersink is the larger of, where the standard has the size); a metric size's `nut` (`across_flats`, `height`: ISO 4032's), `nut_pocket` (`across_flats`, `depth`: the nut with the clearance), from M3 to M12 `thin_nut` and `thin_nut_pocket` (ISO 4035's), in the insert series `insert` (`diameter`, `depth`, `length`: the hole and the insert; `fits`: `fine`, `normal`, `coarse`, the hole of each Fit; an inch size's too, 1/4 and 3/8), with a rivet nut `rivet_nut` ([Rivet nut holes](#rivet-nut-holes)); `fits` (`fit`, `title`: `fine` Fine, `normal` Normal, `coarse` Coarse), `default_fit` (`normal`), `default_size` (`M6`), `family` (the standard of its `fits` and `default_size`: the size's, else `inch` for `family` `inch`, else `metric`), `families` (`family`, `title` Metric or Inch, `fits` with their titles: Fine, Normal, Coarse or Close, Normal, Loose, and `default_size`: `M6`, `1/4`), `nut_clearance` (the clearance used), `standards` (the sections' titles: `clearance`, `counterbore`, `countersink_head`, `countersink`, `nut`, `insert` naming the insert's source, `rivet_nut`, and `inch` with `clearance`, `counterbore`, `countersink_head`); with `major` also `tapped_countersink` (`diameter`, `angle` 90); with `thread` also `tapped_countersink` (from the size's major diameter unless `major` is given; 90° also for an inch thread), `thread_size` (the screw size of an ISO metric size's nominal diameter, `6` is `M6`, or of a Unified size the inch screw (`1/4` for 1/4-20 UNC: the counterbore 7/16 in, 1/4 in deep), as an entry of `sizes`: a tapped hole's counterbore and counterdrill; left out for a size the table lacks (`5.5`, `#12`, `9/16`) and for the other standards) and `thread_bore` (the designation's basic minor diameter D1, the tapped hole's bore; left out without a designation the standard has). A size neither standard has is refused with both lists (`no clearance hole for the screw size M7: the metric sizes are M1.6, …; the inch sizes are #0, …`), and so are a `major` not greater than zero and a negative `nut_clearance` |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- queries: `shaft_groove_sizes` ([Shaft grooves](#shaft-grooves)),
  `hole_sizes` ([Clearance holes and recesses by screw
  size](#clearance-holes-and-recesses-by-screw-size)), `thread_undercut`
  ([Thread undercuts from public tables](#thread-undercuts-from-public-tables)),
  `gear_values` and `gear_link` ([gear](#gear)), `pulley_values`
  ([pulley](#pulley)), `seat_frame` ([Seats on shafts](#seats-on-shafts)),
  `place_frame` ([The `at` placement](#the-at-placement)), `gear_pair`
  ([Gear Pair](#gear-pair)), `belt_drive` and `belt_check` ([Belt
  Drive](#belt-drive)), `gear_drive` and `gear_drive_values` ([Gear
  Drive](#gear-drive)), `cam_thread_standard` and `cam_turn_face` ([Turn
  Threading from the thread table and the picked
  face](#turn-threading-from-the-thread-table-and-the-picked-face));

### Feature definitions > hole

- `rivet_nut` (optional): a blind rivet nut's mounting hole,
  `{"size": "M5"}`, a size of the `hole_sizes` query's rivet nuts (M4 to
  M10), whose `rivet_nut.hole` gives the hole's `diameter` (M5: 7). As
  `insert`, it only names where the value came from ([Rivet nut
  holes](#rivet-nut-holes)).

#### Feature definitions > hole > Heat-set insert holes and Hole presets

The insert series of the `hole_sizes` query has the sizes printed parts
ask for, each with three Fit holes, and a hole's `insert` names its fit,
so that the Hole panel can offer Hole Tap Type Heat-Set Insert
(app/COMMANDS.md, "Hole: user presets and heat-set inserts"). The panel's
user presets are the application's (its settings), not the model's: no
command or definition stores them.

#### Feature definitions > hole > Rivet nut holes

- **The `hole_sizes` query**: a metric size with a rivet nut has
  `rivet_nut` `{"hole", "body", "flat_head": {"diameter", "height"},
  "reduced_head": {…}, "grips": [{"name": "0.5-3", "min", "max",
  "length"}]}`; `standards.rivet_nut` names the table.

### Clearance holes and recesses by screw size > Inch sizes

A size is read as written (`size` of the `hole_sizes` query and a
clearance hole's `clearance.size`): with its pitch (`1/4-20`, `1 1/8-7`,
`1-1/8-7`, `#10-24`), its series or class (`1/4-28 UNF`, `1/4-20
UNC-2B`), its unit (`1/4"`, `1 1/8 in`) and a dash in place of the space
(`1-1/8`); `1-8` is the size 1 with its pitch. A size names its own
standard; `family` is then ignored. A hole keeps the size as written: a
definition with `"clearance": {"size": "1/4-20"}` is saved with
`1/4-20`. The Hole panel reads the size's standard and table name from
the query (`hole_sizes` with that `size`: Inch, `1/4`), so the hole opens
as Inch, 1/4 with its fit, the stored values the size gives counted as
following it; OK keeps `1/4-20` while Screw Size is still 1/4 and names
the size chosen otherwise ([app/COMMANDS.md](../../../../app/COMMANDS.md),
Hole: Inch clearance holes).

### Component libraries > Rivet nuts

- **The `hole_sizes` query**: a metric size with a rivet nut has
  `rivet_nut` `{"hole", "body", "flat_head": {"diameter", "height"},
  "reduced_head": {…}, "grips": [{"name": "0.5-3", "min", "max",
  "length"}]}`; `standards.rivet_nut` names the table.
