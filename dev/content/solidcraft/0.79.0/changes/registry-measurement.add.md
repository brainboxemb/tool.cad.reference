{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "measurement.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-measurement.add.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/measurement.add.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "measurement.add",
  "label": "Keep Measurement",
  "panel": "",
  "params": "name?; value: distance|center_distance|max_distance|angle (of two items) or diameter|radius|length|area|volume|angle (of one); items: one or two of {type: face|edge|body, body, at?: [x,y,z] on the face or edge, index?} → the measurement, as measurement.list gives it",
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
