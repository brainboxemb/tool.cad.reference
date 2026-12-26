{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.commit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.commit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.commit.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Finish Form", "in_menu": false, "label": "Finish Form", "tab": "Form"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"tolerance?: mm; operation?: new|join|cut|intersect|new_component; new_component?: true makes the Form in its own component, false takes an edited one out of it; component_name?; targets?: body names; name?. Uses staged Finish options when omitted. Fit and sew CAD patches and save the editable Form feature."
```

**0.73.0**

```json
"tolerance?: mm (default: the staged Finish tolerance, else the saved one, else 0.05 mm as the app uses); operation?: new|join|cut|intersect|new_component; new_component?: true makes the Form in its own component, false takes an edited one out of it; component_name?; targets?: body names; name?. Uses staged Finish options when omitted. Fit and sew CAD patches and save the editable Form feature."
```

Native metadata comparison only; runtime compatibility is not verified.
