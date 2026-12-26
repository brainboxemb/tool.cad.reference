{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "body.mass — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-body.mass.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/body.mass.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "body.mass",
  "label": "Include in Mass",
  "panel": "",
  "params": "body: its name, or bodies: several, or component: id or name for all its own bodies; include: bool: false leaves the bodies out of the mass (a body there only to be seen, such as a cable or tendon drawn along its route): they keep their material and look but add no mass, centre of mass or inertia to component.properties, occurrence.properties, assembly.mass_properties, the bill of materials' weight or a URDF, MJCF, SDF or USD export, where they are still drawn and collide as body.collision says; a link holding only such bodies is written as a link with no closed body is (URDF, MJCF and SDF give it their token mass, USD writes its placement with no rigid body or mass); true counts them again; saved in the design",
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
