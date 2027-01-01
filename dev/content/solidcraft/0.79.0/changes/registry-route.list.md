{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "route.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-route.list.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.list.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"→ routes: [{route, name, od?, section?, anchors: [{state: at, anchor, occurrence: name, path, at: [x,y,z] world, radius?, round, direction?, slides, normal?} | {state: broken, anchor, reason: path|point|component|source}]}]: every saved route, each anchor where it sits now or why it cannot be read. Use `path` as `occurrence` and `at` as `point` when reusing a listed anchor. Read-only"
```

**0.79.0**

```json
"→ routes: [{route, name, od?, section?, anchors: [{state: at, anchor, occurrence: name, path, at: [x,y,z] world, radius?, round, direction?, slides, normal?} | {state: broken, anchor, reason: path|point|component|source}], support?: {state: at, occurrence, path, at, along, normal, radius} | {state: broken, reason}}]: every saved route, each anchor where it sits now or why it cannot be read, and its rounded support where it sits. Use `path` as `occurrence` and `at` as `point` when reusing a listed anchor. Read-only"
```

Native metadata comparison only; runtime compatibility is not verified.
