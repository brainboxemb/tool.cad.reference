{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "belt_drive",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/belt_drive.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/belt_drive.json)

Placement by picked geometry \> Belt Drive

## Native reference text

Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `belt_drive` | `first`, `second` (`at` placements, or seats with their link as `gear_pair`'s), `ratio` (z2 / z1), `profile` (`gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`); optional `belt_lengths` (catalogue pitch lengths, mm), `whole_teeth` (false), `min_teeth` (the table above), `max_teeth` (150; at most 1000, mitcad#748: a larger one, meant as "no limit", is refused with `max_teeth must be at most 1000 teeth, got …`; the search stops anyway at the first tooth count whose pulleys no longer fit between the axes), `min_teeth_in_mesh` (6), `ratio_tolerance` (0.02), `belts` (the nearest belts per candidate, 3), `limit` (20) | `center_distance` (`C`), `axial_offset`, `warning` (as `gear_pair`'s: the axes pointing opposite ways, else `… put the pulleys in one plane so that they run in one belt's plane`), `catalogue` (`given`, `library` or `whole_teeth`), `candidates`: `teeth` (`[z1, z2]`), `ratio`, `ratio_deviation`, `pitch_diameters`, `belt_length` (the pitch length at `C`), `teeth_in_mesh` (on the smaller pulley), `belts` (`length`, `teeth`, `center_distance`, `travel`, `fit`, and for a library belt `library`, `name`, `width`; the smallest travel first), `travel` and `fit` (the first belt's), `first` and `second` (`kind`: `toothed`, `profile`, `teeth`); an error when the axes are not parallel |

### Placement by picked geometry > Belt Drive

The `belt_drive` query takes two placements (the pulleys' axes), a ratio
and a belt profile and lists the tooth counts that fit, each with the
catalogue belts that go round them and the tension travel each needs:
the change of the centre distance from the axes' distance `C` to the
distance at which that belt fits (positive: the axes must move apart).
The belt's pitch length at a centre distance is the open belt's of
[Pulleys](#pulleys); the distance for a belt length is found from it.
The catalogue (`catalogue` in the answer):

- `given`: the pitch lengths of `belt_lengths`;

- `library` (without `belt_lengths`): the closed belts of the parts
  library (`tools/libraries/profiles/linear-belts.json`, each with its
  supplier's page there; the answer's belts name their part as
  `library`, with its `name` and the belt's `width` in mm): GT2 2 mm 200, 280, 400 and 852 mm; HTD 3M 225, 255 and
  351 mm; HTD 5M 255, 355 and 575 mm. No other belt data is assumed;

- `whole_teeth` (the profiles the library has no closed belts of, GT2
  3 mm, T5 and XL, or with `whole_teeth`): every whole number of belt
  teeth, lengths `n * pitch`. The nearest is then at most one pitch of
  travel away (a pitch of belt length is about half a pitch of centre
  distance), so the travel says little: the size of the pulleys decides.
