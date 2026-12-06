{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-generator.check.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.check.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "generator.check",
  "label": "Check Generator",
  "panel": "",
  "params": "generator: an installed package's id or its folder → generator, passed, results: [{code, ok, problems}]. Runs the package's declared [[example]] codes, each in a scratch design: it must read, print back as itself, insert and measure as declared (volume, bounding box, faces), and an invalid example must be refused; the open design is not changed",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
