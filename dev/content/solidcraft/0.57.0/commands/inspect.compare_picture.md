{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "inspect.compare_picture",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/inspect.compare_picture.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/inspect.compare_picture.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/inspect.compare_picture.json)

Compare Picture

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (7e2995b7)](https://github.com/tangency-labs/solidcraft/tree/7e2995b7b28dc8bde00ff9159c191839a95634f6)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | reference: path to a PNG or JPEG the model should match; |
| 2 | view?/camera?/bodies?/rows? as inspect.silhouette; |
| 3 | crop\_px?: \[x, y, w, h\] in pixels, or crop\_fraction?: \[x, y, w, h\] as fractions 0..1 of the picture (to take one view off a board); |
| 4 | part\_fills\_crop?: false — with true the crop box is the part itself and no background search runs, for a crop that tightly frames the part; |
| 5 | fit?: "width" \| "height" \| "both" (default "width"): one uniform scale, taken from the named dimension ("both" claims both and scales by width, reporting aspect\_mismatch when the shapes differ); |
| 6 | overlay?: a .png file to write the overlay to (red model, blue picture) → overlap (0..1), edges: top\|bottom\|left\|right in mm at nine stations (positive where the model reaches past the picture, null where a station misses one of the two), the grid and its mm\_per\_px, and overlay: the file written, when asked for. The compare is outline only: holes are not compared — both the picture's and the model's holes are filled |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
reference: path to a PNG or JPEG the model should match; view?/camera?/bodies?/rows? as inspect.silhouette; crop_px?: [x, y, w, h] in pixels, or crop_fraction?: [x, y, w, h] as fractions 0..1 of the picture (to take one view off a board); part_fills_crop?: false — with true the crop box is the part itself and no background search runs, for a crop that tightly frames the part; fit?: "width" | "height" | "both" (default "width"): one uniform scale, taken from the named dimension ("both" claims both and scales by width, reporting aspect_mismatch when the shapes differ); overlay?: a .png file to write the overlay to (red model, blue picture) → overlap (0..1), edges: top|bottom|left|right in mm at nine stations (positive where the model reaches past the picture, null where a station misses one of the two), the grid and its mm_per_px, and overlay: the file written, when asked for. The compare is outline only: holes are not compared — both the picture's and the model's holes are filled
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compare",
  "id": "inspect.compare_picture",
  "label": "Compare Picture",
  "panel": "",
  "params": "reference: path to a PNG or JPEG the model should match; view?/camera?/bodies?/rows? as inspect.silhouette; crop_px?: [x, y, w, h] in pixels, or crop_fraction?: [x, y, w, h] as fractions 0..1 of the picture (to take one view off a board); part_fills_crop?: false — with true the crop box is the part itself and no background search runs, for a crop that tightly frames the part; fit?: \"width\" | \"height\" | \"both\" (default \"width\"): one uniform scale, taken from the named dimension (\"both\" claims both and scales by width, reporting aspect_mismatch when the shapes differ); overlay?: a .png file to write the overlay to (red model, blue picture) → overlap (0..1), edges: top|bottom|left|right in mm at nine stations (positive where the model reaches past the picture, null where a station misses one of the two), the grid and its mm_per_px, and overlay: the file written, when asked for. The compare is outline only: holes are not compared — both the picture's and the model's holes are filled",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.compare_picture.md) | metadata changed | unchanged |
| [0.45.0](../../0.45.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.compare_picture.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.compare_picture.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
