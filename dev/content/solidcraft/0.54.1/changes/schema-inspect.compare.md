{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.compare — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.compare.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/inspect.compare.md)

[Current command](../commands/inspect.compare.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/measure_regions ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/measure_regions `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "Measure each region's volume, centre and box exactly, on the cuts a − b and b − a (default\ntrue). false skips the cuts: the regions and deviations, found from the surfaces, are given\nand the regions' volumes are not measured. Each cut is stopped after 30 s or at its work\nbudget, for bodies whose surfaces lie almost on each other.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Region/properties/not_measured/description ` | `` "Why it isn't measured (the cut couldn't be made, a body encloses no volume, no piece fell\nhere); `null` when it is." `` | `` "Why it isn't measured (the cut couldn't be made, was stopped after 30 s or at its work\nbudget, or wasn't asked for; a body encloses no volume; no piece fell here); `null` when it is." `` |
| ` /properties/warnings/description ` | ` "What makes the comparison less certain: a body whose surface doesn't enclose what it\nmeasures, a cut that couldn't be made, a body that encloses no volume." ` | ` "What makes the comparison less certain: a body whose surface doesn't enclose what it\nmeasures, a cut that couldn't be made or was stopped (after 30 s or at its work budget), a\nbody that encloses no volume." ` |

Native metadata comparison only; runtime compatibility is not verified.
