{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "mesh.reduce — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-mesh.reduce.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/mesh.reduce.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"body?: mesh body name (default: selected body); exactly one of triangle_count: positive integer or percentage: retained percent strictly between 0 and 100; name?: feature name. Creates a separate mesh in the source component, preserving the original. Reports actual triangle count and warns when the target cannot be reached."
```

**0.75.0**

```json
"body?: mesh body name (default: selected body); exactly one of triangle_count: positive integer or percentage: retained percent strictly between 0 and 100; replace_source?: bool (default false); name?: feature name. Creates a separate mesh in the source component, preserving the original; with replace_source it takes the source body's place and name instead (its placement and component stay) and the source stays in the timeline only. Reports actual triangle count and warns when the target cannot be reached."
```

Native metadata comparison only; runtime compatibility is not verified.
