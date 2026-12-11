{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "hole_sizes",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/hole_sizes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/hole_sizes.json)

Clearance holes and recesses by screw size

## Native reference text

Clearance holes and recesses by screw size

| Query | Fields | Result |
|---|---|---|
| `hole_sizes` | `size` (`M6`, case and spaces ignored; every size when left out), `major` (a thread's major diameter, mm), `thread` (a tapped hole's thread as `thread_sizes` names it, mitcad#980: `standard`, `iso_metric` when left out, `size` (`6`) and `designation` (`M6x1`, optional)) | `sizes` (smallest first): `size`, `diameter` (the thread's nominal d), `clearance` (`fine`, `normal`, `coarse`), `counterbore` (`diameter`, `depth`), `counterdrill` (`diameter`, `depth`, `angle` 90), `countersink` (`diameter`, `angle` 90; left out for M24), `iso_10642_head` and `iso_15065` (the two diameters the countersink is the larger of, where the standard has the size); `fits` (`fit`, `title`: `fine` Fine, `normal` Normal, `coarse` Coarse), `default_fit` (`normal`), `default_size` (`M6`), `standards` (the sections' titles: `clearance`, `counterbore`, `countersink_head`, `countersink`); with `major` also `tapped_countersink` (`diameter`, `angle` 90); with `thread` also `tapped_countersink` (from the size's major diameter unless `major` is given), `thread_size` (the screw size of an ISO metric size's nominal diameter, `6` is `M6`, as an entry of `sizes`: a tapped hole's counterbore and counterdrill; left out for a size the table lacks, `5.5`, and for the other standards; a Unified size's inch screw since mitcad#3034, see [Inch clearance holes](commands.md#inch-clearance-holes-mitcad3034)) and `thread_bore` (the designation's basic minor diameter D1, the tapped hole's bore; left out without a designation the standard has). For printed parts (mitcad#1518) each size also has `nut` (`across_flats`, `height`: ISO 4032's), `nut_pocket` (`across_flats`, `depth`: the nut with the clearance) and, in the insert series, `insert` (`diameter`, `depth`, `length`: the hole and the insert; `fits`: `fine`, `normal`, `coarse`, the hole of each Fit, mitcad#3865; an inch size's too, 1/4 and 3/8); the answer has `nut_clearance` (the clearance used: the field `nut_clearance`, mm, 0 or more, else 0.3) and `standards` also `nut` and `insert` (naming the insert's source). A size the table lacks is refused (`no clearance hole for the screw size M7: the metric sizes are M1.6, …; the inch sizes are #0, …`; the inch sizes and `family`: [Inch clearance holes](commands.md#inch-clearance-holes-mitcad3034)), and so are a `major` not greater than zero and a negative `nut_clearance` |

## Inch clearance holes

`hole_sizes` takes `family`: `metric` (when left out: the answer as
before), `inch` (the inch sizes, their fits and first size) or `all`
(the metric sizes, then the inch ones, with the metric fits and first
size). A `size` names its own standard and may be written with its pitch
or unit (`1/4-20`, `1/4-28 UNF`, `1/4"`, `#10-24`: the size `1/4`,
`#10`); `family` is then ignored. Each entry of `sizes` has `family`
(`metric`, `inch`); an inch entry has `size`, `diameter` (the basic
major diameter), `clearance` (`fine`, `normal`, `coarse`), `counterbore`
(`diameter`, `depth`), `counterdrill` (`diameter`, `depth`, `angle` 90)
and `countersink` (`diameter`, `angle` 82), no nut or insert. The answer
adds `family` (the standard of its `fits` and `default_size`: the
size's, else `inch` for `family` `inch`, else `metric`), `families`
(`family`, `title` Metric or Inch, `fits` with their titles: Fine,
Normal, Coarse or Close, Normal, Loose, and `default_size`: `M6`,
`1/4`) and `standards.inch` (`clearance`, `counterbore`,
`countersink_head`: the three sections' titles). With `thread` of
standard `unified`, `thread_size` is the inch screw of its size (`1/4`
for 1/4-20 UNC: the counterbore 7/16 in, 1/4 in deep), left out for a
size the inch table lacks (`#12`, `9/16`; over 1 in see [mitcad#3078](#inch-clearance-holes-over-1-in-mitcad3078)); the tapped
countersink stays at 90°. A size neither standard has is refused with
both lists: `no clearance hole for the screw size M7: the metric sizes
are M1.6, …; the inch sizes are #0, …`.

## Inch clearance holes over 1 in

A size is read as written (`size` of the `hole_sizes` query and a
clearance hole's `clearance.size`): with its pitch (`1/4-20`, `1 1/8-7`,
`1-1/8-7`), its series or class (`1/4-28 UNF`, `1/4-20 UNC-2B`), its unit
(`1/4"`, `1 1/8 in`) and a dash in place of the space (`1-1/8`); `1-8` is
the size 1 with its pitch. A hole keeps the size as written: a definition
with `"clearance": {"size": "1/4-20"}` is cut as before and saved with
`1/4-20`. The Hole panel reads the size's standard and table name from the
query (`hole_sizes` with that `size`: Inch, `1/4`), so the hole opens as
Inch, 1/4 with its fit, the stored values the size gives counted as
following it; OK keeps `1/4-20` while Screw Size is still 1/4 and names
the size chosen otherwise.

## Thin nuts and insertion slots to a face

The metric `hole_sizes` entries for M3–M12 have `thin_nut` (ISO 4035's
`across_flats` and `height`) and `thin_nut_pocket` (`across_flats` and
`depth` with the query's `nut_clearance`). The ISO 4032 `nut` and
`nut_pocket` entries are available as before. `kind.source` may record a
nut-pocket selection, for example `{"nut":"thin","size":"M3","clearance":"0.3 mm","fit":"normal"}`.
`nut` takes `hex` or `thin`; `fit` follows the clearance fits and defaults
to `normal`. The pocket still takes its width and depth from its own
`kind.across_flats` and `kind.depth`.

## Heat-set insert holes and Hole presets

The insert series of the `hole_sizes` query (mitcad#1518) grows to the
sizes printed parts ask for, each with three Fit holes, and a hole's
`insert` names its fit, so that the Hole panel can offer Hole Tap Type
Heat-Set Insert (app/COMMANDS.md, "Hole: user presets and heat-set
inserts"). The panel's user presets are the application's (its settings),
not the model's: no command or definition stores them.
