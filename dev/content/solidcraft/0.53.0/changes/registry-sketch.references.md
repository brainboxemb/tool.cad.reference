{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.references — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-sketch.references.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.references.md)

[Current command](../commands/sketch.references.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"sketch?: id|name (default: the active sketch, else every sketch with links). Each link: its source, the occurrence placement it reads (path and name) and the placement of the sketch's component it was made in, its curves and points, hidden, frozen and status: current; stale (shown where the source is now, but stored where it was: editing the sketch or Update References stores it); pending (a placement it reads has an uncaptured move, which it follows once captured); frozen; lost (with the reason; it keeps its last geometry)"
```

**0.53.0**

```json
"sketch?: id|name (default: the active sketch, else every sketch with links). Each link: its source, the occurrence placement it reads (path and name) and the placement of the sketch's component it was made in, its curves and points, hidden, frozen and status: current; stale (shown where the source is now, but stored where it was: editing the sketch or Update References stores it); pending (a placement it reads has an uncaptured move, which it follows once captured); frozen; lost (with the reason; it keeps its last geometry). Also: stale (what it stores differs from what its source gives now, a frozen projection too); lost; missing_edges (the source edges, by persistent name, its curves were projected from that are gone); stale_curves (its curves whose edge is gone or whose geometry differs from the source now: Update References with reproject brings them up to date)"
```

Native metadata comparison only; runtime compatibility is not verified.
