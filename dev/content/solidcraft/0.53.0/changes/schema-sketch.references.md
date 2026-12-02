{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.references — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.references.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.references.md)

[Current command](../commands/sketch.references.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/ReferenceEntry/properties/lost ` | **Not present** | ` {"description": "The reference was not found on the last recompute (it keeps its last geometry).", "type": "boolean"} ` |
| ` /$defs/ReferenceEntry/properties/missing_edges ` | See value pair 2 | See value pair 2 |
| ` /$defs/ReferenceEntry/properties/stale ` | See value pair 3 | See value pair 3 |
| ` /$defs/ReferenceEntry/properties/stale_curves ` | See value pair 4 | See value pair 4 |
| ` /$defs/ReferenceEntry/required ` | ` ["sketch", "sketch_name", "link", "kind", "source", "bodies", "occurrence", "author", "status", "hidden", "frozen", "construction", "omitted", "curves", "points"] ` | ` ["sketch", "sketch_name", "link", "kind", "source", "bodies", "occurrence", "author", "status", "hidden", "frozen", "construction", "omitted", "curves", "points", "stale", "lost", "missing_edges", "stale_curves"] ` |

#### Value pair 2: ` /$defs/ReferenceEntry/properties/missing_edges `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The source edges (persistent names) the link's curves were projected from that the source\nno longer has. Only a projected face's recorded edges, a lost edge's name, or, for a frozen\nprojection whose source is gone, the name of that face, edge or vertex.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

#### Value pair 3: ` /$defs/ReferenceEntry/properties/stale `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "What it stores is not what its source gives now: the model is ahead of the saved\nsketch (`status` `stale`), or a frozen projection's source has moved on or lost an edge.\n`status` says `frozen` first for a frozen one; this tells whether it needs reprojecting.",
  "type": "boolean"
}
```

#### Value pair 4: ` /$defs/ReferenceEntry/properties/stale_curves `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The ids of the link's curves whose source edge is missing, or that differ from what the\nsource gives now (or that it no longer gives). `sketch.update_references` with\n`reproject` brings them up to date.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
