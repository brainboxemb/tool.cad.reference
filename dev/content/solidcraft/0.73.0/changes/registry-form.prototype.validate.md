{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.validate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.validate.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.validate.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Inspect", "in_menu": false, "label": "Check", "tab": "Form"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"tolerance?: active/saved Finish tolerance, 0.01 mm by default. Read-only checks of the active fitted Form before Finish booleans; staged Forms are counted but not checked. Reports sampled-fit metrics, conversion stage, shape kind, and separate record/SMLib passed, failed, not-supported or not-run coverage. Does not change Finish acceptance policy."
```

**0.73.0**

```json
"tolerance?: active/saved Finish tolerance, 0.05 mm by default (the app's Forms CAD tolerance). Read-only checks of the active fitted Form before Finish booleans; staged Forms are counted but not checked. Reports sampled-fit metrics, conversion stage, shape kind, and separate record/SMLib passed, failed, not-supported or not-run coverage. Does not change Finish acceptance policy."
```

Native metadata comparison only; runtime compatibility is not verified.
