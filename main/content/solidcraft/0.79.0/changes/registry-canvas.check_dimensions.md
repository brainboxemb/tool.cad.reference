{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "canvas.check_dimensions — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-canvas.check_dimensions.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/canvas.check_dimensions.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "canvas.check_dimensions",
  "label": "Check Traced Dimensions",
  "panel": "",
  "params": "canvas, sketch: ids; chain: 2 to 256 consecutive lengths; overall: length across the same stations. Each is {from, to: traced line ids, pixel: [x,y] from the top left of the upright source image, mm: positive number, confirmed: true}. Returns readings, sum_mm and any mismatch. Checks the entered numbers only and changes nothing.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
