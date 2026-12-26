{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.extrude — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.extrude.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.extrude.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.extrude",
  "label": "Form Extrude",
  "panel": "FORMS",
  "params": "sketch and optional curves, or body and optional edges: one closed, flat profile of at most 128 curves that does not cross itself; distance?: mm along the normal of the profile's plane, either way (20); symmetric?: false; segments?: 3..256 around the profile (16); layers?: 1..64 along the distance (2), at most 1875 cage faces in all; corner_angle?: degrees, 1..180 (30), a sharper turn of the profile stays a sharp edge; caps?: true, close both ends. regenerate?: false, required to replace a sculpted cage.",
  "ribbon": [
    {
      "group": "Forms",
      "in_menu": true,
      "label": "Form Extrude",
      "tab": "Surface"
    },
    {
      "group": "Create",
      "in_menu": false,
      "label": "Form Extrude",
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
