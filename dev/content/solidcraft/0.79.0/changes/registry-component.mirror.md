{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.mirror — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-component.mirror.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.mirror.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"components: [component or occurrence names]; plane: XY|XZ|YZ|construction plane|{origin, normal}; as?: instance (default: the same part, for a part symmetric about one of its own mid-planes) | opposite_hand (a new `<name> (mirror)` part, the exact mirror image); symmetry?: auto|X|Y|Z (the part's own mid-plane); follow?: bool (default true: follows the source and the plane). Joints are not copied"
```

**0.79.0**

```json
"components: [component or occurrence names]; plane: XY|XZ|YZ|construction plane|{origin, normal}; as?: instance (default: the same part, for a part symmetric about one of its own mid-planes) | opposite_hand (a new `<name> (mirror)` part, the exact mirror image); symmetry?: auto|X|Y|Z (the part's own mid-plane); follow?: bool (default true: follows the source and the plane). Joints are not copied. An instance of a part a Combine used up a body of, tools not kept, is a copy of its own (`independent`), as occurrence.copy places it"
```

Native metadata comparison only; runtime compatibility is not verified.
