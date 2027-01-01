{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "terrain_volume",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/terrain_volume.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/terrain_volume.json)

Point clouds \> Survey point clouds

## Native reference text

Point clouds > Survey point clouds

| Query | Fields | Result |
|---|---|---|
| `terrain_volume` | `name` (the cloud), `cell` (mm), `datum` (mm, 0), `boundary` or `profiles` (as `extract_contours`'s) | `above_mm3` (cut: heights above the datum times the cell's area), `below_mm3` (fill), `net_mm3`, `area_mm2`, `cells`, `empty_cells` (inside the boundary without a height, left out), `filled_cells`, `low_mm`, `high_mm`, `points`, `name` |

#### Point clouds > Survey point clouds > Boundaries of sketch profiles

`extract_contours` and `terrain_volume` take `"profiles": [{"sketch",
"region"}]` (as Extrude's) instead of a `boundary` polygon ("give the
boundary as points or as sketch profiles, not both"):

```json
{"query":"terrain_volume","name":"Survey","cell":500,
 "profiles":[{"sketch":"F4","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}
```

Each profile's loops go through its sketch's frame and its component's
first placement into the design and are seen from above (Z left out),
curves followed within a twentieth of the cell. A cell is inside when its
middle lies in a profile, inside its outer loop and outside its holes;
several profiles add up. A reference takes every region it means now: a
whole sketch text (`r{t<n>}`) each of its letters, the openings in them
left out. Refused in words: a sketch that is not in the
design or no sketch, a profile its sketch does not have (or a sketch
suppressed or after the marker: "the boundary's sketch profile is not
found: …"), a profile that "encloses no area seen from above" (on an
upright plane), one with a periodic spline ("the boundary's profile has
a closed spline, which a boundary does not take: …"). The other refusals
are the polygon's.
