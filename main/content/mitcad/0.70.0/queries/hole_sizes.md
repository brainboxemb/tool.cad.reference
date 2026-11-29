{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "hole_sizes",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/hole_sizes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/hole_sizes.json)

Clearance holes and recesses by screw size

## Native reference text

Clearance holes and recesses by screw size

| Query | Fields | Result |
|---|---|---|
| `hole_sizes` | `size` (`M6`, case and spaces ignored; every size when left out), `major` (a thread's major diameter, mm), `thread` (a tapped hole's thread as `thread_sizes` names it, mitcad#980: `standard`, `iso_metric` when left out, `size` (`6`) and `designation` (`M6x1`, optional)) | `sizes` (smallest first): `size`, `diameter` (the thread's nominal d), `clearance` (`fine`, `normal`, `coarse`), `counterbore` (`diameter`, `depth`), `counterdrill` (`diameter`, `depth`, `angle` 90), `countersink` (`diameter`, `angle` 90; left out for M24), `iso_10642_head` and `iso_15065` (the two diameters the countersink is the larger of, where the standard has the size); `fits` (`fit`, `title`: `fine` Fine, `normal` Normal, `coarse` Coarse), `default_fit` (`normal`), `default_size` (`M6`), `standards` (the sections' titles: `clearance`, `counterbore`, `countersink_head`, `countersink`); with `major` also `tapped_countersink` (`diameter`, `angle` 90); with `thread` also `tapped_countersink` (from the size's major diameter unless `major` is given), `thread_size` (the screw size of an ISO metric size's nominal diameter, `6` is `M6`, as an entry of `sizes`: a tapped hole's counterbore and counterdrill; left out for a size the table lacks, `5.5`, and for the other standards) and `thread_bore` (the designation's basic minor diameter D1, the tapped hole's bore; left out without a designation the standard has). For printed parts (mitcad#1518) each size also has `nut` (`across_flats`, `height`: ISO 4032's), `nut_pocket` (`across_flats`, `depth`: the nut with the clearance) and, in the insert series, `insert` (`diameter`, `depth`, `length`: the hole and the insert); the answer has `nut_clearance` (the clearance used: the field `nut_clearance`, mm, 0 or more, else 0.3) and `standards` also `nut` and `insert` (naming the insert's source). A size the table lacks is refused (`no clearance hole for the screw size M7: the sizes are M1.6, …`), and so are a `major` not greater than zero and a negative `nut_clearance` |
