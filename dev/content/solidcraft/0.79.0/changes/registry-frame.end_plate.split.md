{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "frame.end_plate.split — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-frame.end_plate.split.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.split.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: id|name of an Endplate Connector, ends: [number] (1–256; some of its ends, not all) → feature, mark, would_fail: [feature names] (those the moved plates' old names broke): a new Endplate Connector with the next free mark, a copy of the type and those ends, which leave the original; their plates take the new mark"
```

**0.79.0**

```json
"feature: id|name of an Endplate Connector, ends: [number] (1–256; some of its ends, not all) → feature, mark, would_fail: [feature names] (those the moved plates' old names broke): a new Endplate Connector with the next free mark, a copy of the type and those ends, which leave the original; their plates take the new mark, and what is set on them (material, colour, mass, named selections) goes with them"
```

Native metadata comparison only; runtime compatibility is not verified.
