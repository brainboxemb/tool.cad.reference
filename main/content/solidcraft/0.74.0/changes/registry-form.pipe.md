{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "form.pipe — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-form.pipe.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.pipe.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"sketch and optional curves, or body and optional edges: source path; diameter?, section_density?:1..12, path_samples?:1..20. Overrides replace the segment list; zero diameter/samples inherit globals. regenerate?: false, required to replace a sculpted pipe cage."
```

**0.74.0**

```json
"sketch and optional curves, or body and optional edges: source path; diameter?, section_density?:1..12, path_samples?:1..20. Overrides replace the segment list; zero diameter/samples inherit globals. start?, end?: soft|flat|round|point|open (soft), shape of the free ends; closed loops and junction ends ignore them. Round and Point reach one radius beyond the end of the path with their controls (the surface about 0.44 and 0.85 of a radius at one section segment); Soft and Flat end at it. regenerate?: false, required to replace a sculpted pipe cage."
```

Native metadata comparison only; runtime compatibility is not verified.
