{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.zebra — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.zebra.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.zebra.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"stripes?: number across the view (default 12); clear?: true turns the analysis off"
```

**0.79.0**

```json
"stripes?: number across the view (default 12); pattern?: reflection (default: light bars mirrored to the viewer, so the stripes move over the model as the view turns) or isophote (bands of equal angle to the light, which stay where they are on the model); light?: {direction: X, Y, Z or [x,y,z]} for isophote only (default +Z); clear?: true turns the analysis off"
```

Native metadata comparison only; runtime compatibility is not verified.
