{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.classify_points — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.classify_points.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.classify_points.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"body: name; points: 1–256 world-space [x,y,z] in mm; face?: face name or point on a face → results in input order: {class: inside|outside|on}; on also gives face (persistent name) and normal (outward unit vector). Exact trimmed geometry at the body's modelling tolerance; mesh bodies refused. At shared edges/vertices, face selects the normal, otherwise the first containing face in model.faces order"
```

**0.73.0**

```json
"body: name; points: 1–256 world-space [x,y,z] in mm; face?: face name or point on a face → results in input order: {class: inside|outside|on}. Boundary results include face (persistent name) and normal (outward unit vector). Exact trimmed geometry. In a face interior the gap may reach the sum of the body and face tolerances (0.00002 mm if each is 0.00001 mm). At a vertex the sum of the body and vertex tolerances applies per axis. At shared edges/vertices, face selects the normal, otherwise the first containing face in model.faces order. Mesh bodies refused"
```

Native metadata comparison only; runtime compatibility is not verified.
