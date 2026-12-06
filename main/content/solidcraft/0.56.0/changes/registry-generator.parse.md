{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.parse — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-generator.parse.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.parse.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "generator.parse",
  "label": "Read Ordering Code",
  "panel": "",
  "params": "generator: an installed package's id or its folder; code: the ordering code; options?: choices the code does not carry, passed to the script as fields.options → ok, reason? (invalid | not_modelled | limit | error), message? (the generator's own words), generator, code (in the template's spelling), template?, fields?, configuration? (the row to select), parameters (name: expression), description?, provenance? ({row, source, page?, status}), warnings. A refused code is an answer, not an error. Never changes the design",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
