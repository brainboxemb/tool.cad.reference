{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.create — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.create.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.create.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Create", "in_menu": true, "label": "Create Form", "tab": "Model"}, {"group": "Forms", "in_menu": false, "label": "Create Form", "tab": "Surface"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"primitive?: box|cylinder|quadball|sphere|pipe|face|torus|tube; dimensions?: [x,y,z] mm; segments?: [x,y,z]; radii?: [major,minor]; path?: [[x,y,z]]; size?: 40 mm; spans?: 2; levels?: 0..4 (3). Begin an editable Form session. Finish Form saves fitted CAD and editable source."
```

**0.73.0**

```json
"result?: solid|surface, what Finish makes (the Model tab's button starts solid, the Surface tab's surface; omitted, a closed cage makes a solid and an open one a surface; solid refuses an open cage at Finish); primitive?: box|cylinder|quadball|sphere|pipe|face|torus|tube; dimensions?: [x,y,z] mm; segments?: [x,y,z]; radii?: [major,minor]; path?: [[x,y,z]]; size?: 40 mm; spans?: 2; levels?: 0..4 (3). Begin an editable Form session. Finish Form saves fitted CAD and editable source."
```

Native metadata comparison only; runtime compatibility is not verified.
