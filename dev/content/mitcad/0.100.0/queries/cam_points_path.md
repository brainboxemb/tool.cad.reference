{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_points_path",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_points_path.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_points_path.json)

CAM: turning on a lathe

## Upstream example (not replay-verified)

```json
{
  "points": [
    {
      "x": 36,
      "z": 0
    },
    {
      "x": 36,
      "z": -6
    },
    {
      "angle": "90 deg",
      "chamfer": true,
      "corner": 1,
      "x": 40
    },
    {
      "angle": 180,
      "z": -10
    }
  ],
  "query": "cam_points_path",
  "setup": 2
}
```

## Native reference text

CAM: turning on a lathe

| Query | Fields | Result |
|---|---|---|
| `cam_points_path` | `setup` (a lathe setup), `points` (a points profile's rows, as `lathe.profiles` keeps them) | `{work, toolpath: {moves}}`: the contour the rows make, as Points Profile draws it while its panel is open: a rapid to the first point, then lines and arcs along the rows with their corners, in work coordinates; `work` the setup's frame as `cam_setups` gives it (its `error` while the frame cannot be made; the rows are still checked). `{error}` in words with the row's refusal when the rows cannot be made ("The first point needs both X and Z.", [Points profile rows](#points-profile-rows)). The design is unchanged. Refused for a setup not on a lathe |

## CAM: points profiles for turning

`cam_points_path` draws a profile's rows without keeping them
([CAM: turning on a lathe](#cam-turning-on-a-lathe)).

### CAM: points profiles for turning > Points profile rows

- **Rows that cannot be made** are refused in words with the row, where
  the profile is used (Generate, `cam_points_path`), prefixed "Points
  profile Step: " at Generate: "The first point needs both X and Z.",
  "Point 3 needs X and Z, or one of them and the angle of the line to
  it.", "Point 2: a line at 180 degrees never reaches the coordinate
  given.", "Point 2: a line at 180 degrees runs away from the coordinate
  given.", "Point 2: the angle given is not the angle of the line from the
  point before: leave X, Z or the angle empty.", "Point 2: the corner's
  radius (3) does not fit on its lines.", "Point 4: the first and last
  points have no corner to round or cut off.", "Point 2 is the same as the
  point before it.", "A points profile needs two points at least.". A
  missing coordinate is never guessed.
