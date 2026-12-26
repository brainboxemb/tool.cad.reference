{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.status — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.status.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.status.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"id?: one weld's identity (else every weld) → welds: [{id, number, status: built|no_longer_fits|lost|ambiguous|failed|suppressed, why?, size?, fits_mm?, part?, faces?}], each weld found again by its picks' names on the parts as they are now; nothing saved"
```

**0.73.0**

```json
"id?: one weld's identity (else every weld) → welds: [{id, number, status: built|no_longer_fits|lost|ambiguous|failed|suppressed, why?, notices?, size?, fits_mm?, part?, faces?, last_good_shape?: true when its bead on show is its last good shape, drawn in the error colour}], each weld found again by its picks' names on the parts as they are now; notices: a built weld's builder's words about it (a gap bridged, a leg cut short); nothing saved"
```

Native metadata comparison only; runtime compatibility is not verified.
