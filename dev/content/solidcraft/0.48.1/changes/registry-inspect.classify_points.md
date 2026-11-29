{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "inspect.classify_points — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-inspect.classify_points.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.classify_points.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.classify_points",
  "label": "Classify Points",
  "panel": "",
  "params": "body: name; points: 1–256 world-space [x,y,z] in mm; face?: face name or point on a face → results in input order: {class: inside|outside|on}; on also gives face (persistent name) and normal (outward unit vector). Exact trimmed geometry at the body's modelling tolerance; mesh bodies refused. At shared edges/vertices, face selects the normal, otherwise the first containing face in model.faces order",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
