{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.blend.export — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-form.blend.export.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.blend.export.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.blend.export",
  "label": "Export Blender Forms",
  "panel": "FORMS",
  "params": "path: .blend destination; surface?: false (editable quad cages with subdivision and creases) or true (evaluated CAD triangle meshes, no subdivision modifier); features?: saved feature ids (cages require Forms); name?: current editor object name; tolerance?, operation?, targets?: active Form fitting/Finish options. Default: current editor and staged Forms, otherwise saved Forms for cages or current bodies for surfaces. Export never finishes the live editor.",
  "shortcut": null,
  "tab": "SURFACE"
}
```

Native metadata comparison only; runtime compatibility is not verified.
