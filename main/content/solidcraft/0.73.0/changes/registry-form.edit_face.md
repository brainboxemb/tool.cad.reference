{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.edit_face — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.edit_face.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.edit_face.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "form.edit_face",
  "label": "Convert to Freeform",
  "panel": "FORMS",
  "params": "face: [x,y,z] a point on the face | {\"name\": face name}; body?: name; locks?: as surface.edit_face's; freeform?: true (Convert to freeform: needed for an analytic face, else refused not_spline). Opens Form mode with the face's control net as the cage (an analytic face on its exact NURBS form; a closed face's seam points one point): drag, Smooth and Freeze its points; the cage's topology stays the net's. Finish Form adds the Edit Face (surface.edit_face) with each point's move, the neighbours following; Cancel Form changes nothing",
  "ribbon": [
    {
      "group": "Forms",
      "in_menu": true,
      "label": "Convert to Freeform",
      "tab": "Surface"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

Native metadata comparison only; runtime compatibility is not verified.
