{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "inspect.compare_picture — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-inspect.compare_picture.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/inspect.compare_picture.md)

[Current command](../commands/inspect.compare_picture.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"reference: path to a PNG or JPEG the model should match; view?/camera?/bodies?/rows? as inspect.silhouette; crop_px?: [x, y, w, h] in pixels, or crop_fraction?: [x, y, w, h] as fractions 0..1 of the picture (to take one view off a board); part_fills_crop?: false — with true the crop box is the part itself and no background search runs, for a crop that tightly frames the part; fit?: \"width\" | \"height\" | \"both\" (default \"width\"): one uniform scale, taken from the named dimension (\"both\" claims both and scales by width, reporting aspect_mismatch when the shapes differ); overlay?: false leaves the overlay PNG out → overlap (0..1), edges: top|bottom|left|right in mm at nine stations (positive where the model reaches past the picture, null where a station misses one of the two), the grid and its mm_per_px, and overlay_png (red model, blue picture) as base64 PNG. The compare is outline only: holes are not compared — both the picture's and the model's holes are filled"
```

**0.48.1**

```json
"reference: path to a PNG or JPEG the model should match; view?/camera?/bodies?/rows? as inspect.silhouette; crop_px?: [x, y, w, h] in pixels, or crop_fraction?: [x, y, w, h] as fractions 0..1 of the picture (to take one view off a board); part_fills_crop?: false — with true the crop box is the part itself and no background search runs, for a crop that tightly frames the part; fit?: \"width\" | \"height\" | \"both\" (default \"width\"): one uniform scale, taken from the named dimension (\"both\" claims both and scales by width, reporting aspect_mismatch when the shapes differ); overlay?: a .png file to write the overlay to (red model, blue picture) → overlap (0..1), edges: top|bottom|left|right in mm at nine stations (positive where the model reaches past the picture, null where a station misses one of the two), the grid and its mm_per_px, and overlay: the file written, when asked for. The compare is outline only: holes are not compared — both the picture's and the model's holes are filled"
```

Native metadata comparison only; runtime compatibility is not verified.
