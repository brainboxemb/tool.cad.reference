{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "form.prototype.unweld — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-form.prototype.unweld.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.unweld.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"edges: one separating interior seam; separate?: true; name?. Refined Unweld retains both source hierarchies and requires separate Forms. Base cages may stay in one disjoint Form. Finish publishes both pieces; Cancel restores the source."
```

**0.74.0**

```json
"edges: one separating interior seam; separate?: true; name?. Refined Unweld retains both source hierarchies and requires separate Forms. Base cages may stay in one disjoint Form. With symmetry on, two separate Forms that each still have it keep it; any other cut turns it off and replies symmetry_off: true. Finish publishes both pieces; Cancel restores the source."
```

Native metadata comparison only; runtime compatibility is not verified.
