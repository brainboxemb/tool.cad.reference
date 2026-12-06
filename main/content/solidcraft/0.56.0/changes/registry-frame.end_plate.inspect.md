{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "frame.end_plate.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-frame.end_plate.inspect.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.end_plate.inspect.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "frame.end_plate.inspect",
  "label": "Inspect Endplate Connector",
  "panel": "",
  "params": "feature: id|name of an Endplate Connector → mark, variant (the profile and cut it fits), section: the profile's section on the end face in plate mm (outline first, then holes; from the first end that resolves), ends: [{number, body}] (body: the end plate's, null while the end is skipped), checks: [{level: ok|info|warn|err, text}], fitting: [{body, index, point}] (member end faces, as the design is now, that would fit and no Endplate Connector has yet; at most 256)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
