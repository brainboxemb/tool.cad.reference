{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "form.revolve — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-form.revolve.html"
}

**Added** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

[Current command](../commands/form.revolve.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.revolve",
  "label": "Form Revolve",
  "panel": "FORMS",
  "params": "sketch and optional curves, or body and optional edges: one open or closed profile of at most 128 curves in one half-plane beside the axis; axis: as solid.revolve takes it, a line of the profile's sketch (a construction line too), {sketch, curve}, x|y, X|Y|Z, a construction axis, {origin?, dir} or {edge|face: [x,y,z]}, in the sketch plane of a sketched profile, kept by the open Form when left out; angle?: degrees, 0.001..360 either way (360), positive towards the sketch normal's side as solid.revolve turns, right-handed about the axis for a profile of edges or 3D curves; symmetric?: false; segments?: 1..256 along the profile (16); around?: 1..256 around the axis (16), where the profile meets the axis raised to the next multiple of 8 for a full turn, and of 2 for each started quarter of a partial one, at most 1875 cage faces in all; corner_angle?: degrees, 1..180 (30), a sharper turn of the profile stays a sharp edge and a profile that leaves the axis at more makes a pointed tip; caps?: true, close a partial turn of a closed profile. regenerate?: false, required to replace a sculpted cage.",
  "ribbon": [
    {
      "group": "Forms",
      "in_menu": true,
      "label": "Form Revolve",
      "tab": "Surface"
    },
    {
      "group": "Create",
      "in_menu": false,
      "label": "Form Revolve",
      "tab": "Form"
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
