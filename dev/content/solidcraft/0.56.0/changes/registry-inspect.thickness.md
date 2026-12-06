{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.thickness — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-inspect.thickness.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.thickness.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shell",
  "id": "inspect.thickness",
  "label": "Thickness Analysis",
  "panel": "INSPECT",
  "params": "min?: the thinnest wall wanted, a length (default 1 mm), shown red and thinner red too; max?: the thickest wall wanted, a length (default none), shown blue and thicker blue too (without it, blue starts at twice `min`); a limit given as an expression follows the parameters it names; clear?: true turns the analysis off. Each shown solid body is shaded by the thickness of material behind its faces: from each point of its display mesh into the body along the face's inward normal to the face across, measured on the exact faces. → for each body, how many points were measured, the thinnest and thickest of them ({thickness, point, face}) and how many are thinner than `min` (and thicker than `max`); the thinnest place of all, with its body; and, past 64 shown bodies, the ones left out",
  "shortcut": null,
  "tab": "SKETCH"
}
```

Native metadata comparison only; runtime compatibility is not verified.
