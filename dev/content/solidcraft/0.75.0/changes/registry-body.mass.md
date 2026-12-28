{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "body.mass — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-body.mass.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/body.mass.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"body: its name, or bodies: several, or component: id or name for all its own bodies; include: bool: false leaves the bodies out of the mass (a body there only to be seen, such as a cable or tendon drawn along its route): they keep their material and look but add no mass, centre of mass or inertia to component.properties, occurrence.properties, assembly.mass_properties, the bill of materials' weight or a URDF, MJCF, SDF or USD export, where they are still drawn and collide as body.collision says; a link holding only such bodies is written as a link with no closed body is (URDF, MJCF and SDF give it their token mass, USD writes its placement with no rigid body or mass); true counts them again; saved in the design"
```

**0.75.0**

```json
"body: its name, or bodies: several, or component: id or name for all its own bodies; include: bool: false leaves the bodies out of the mass (a body there only to be seen, such as a cable or tendon drawn along its route): they keep their material and look but add no mass, centre of mass or inertia to component.properties, occurrence.properties, assembly.mass_properties, the bill of materials' weight or a URDF, MJCF, SDF or USD export, where they are still drawn and collide as body.collision says; a link holding only such bodies is written as a link with no closed body is (URDF, MJCF and SDF give it their token mass, USD writes its placement with no rigid body or mass); true counts them again; mass?: kg (one body; null takes it off): the body weighs that instead of its volume times its material's density, in all of those and the joint tools, its centre of mass its shape's and its inertia scaled with it; include or mass or both; saved in the design"
```

Native metadata comparison only; runtime compatibility is not verified.
