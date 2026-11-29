{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sketch.replace — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-sketch.replace.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/sketch.replace.md)

[Current command](../commands/sketch.replace.md)

## Registry fields

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.48.1**

```json
"sketch?: the sketch to replace (default: the active sketch); from: the sketch whose contents take its place (id or name); file?: a design file `from` is in (default: this design). The sketch keeps its plane, place in the timeline and the features built on it; its curves, points, constraints, dimensions and texts become a copy of `from`'s, at the same sketch coordinates (one undo step)"
```

**0.49.0**

```json
"sketch?: the sketch to replace (default: the active sketch); from: the sketch whose contents take its place (id or name); file?: a design file `from` is in (default: this design); keep_ids?: true gives the new curves and points `from`'s ids (default false: new ids, so a feature that names an old curve or point, such as an extrude side face `<Extrude>:side:l6`, must be reselected). The sketch keeps its plane, place in the timeline and the features built on it; its curves, points, constraints, dimensions and texts become a copy of `from`'s, at the same sketch coordinates (one undo step). `ids` maps each of `from`'s curve and point ids to the id it has now"
```

Native metadata comparison only; runtime compatibility is not verified.
