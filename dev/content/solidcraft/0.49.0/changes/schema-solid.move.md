{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "solid.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-solid.move.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/solid.move.md)

[Current command](../commands/solid.move.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/about/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/about/description `

**0.48.1**

```json
"The edge or round face of the model the turn was picked on, `{edge|face: [x,y,z], body?}`:\nthe move keeps turning about it where it is, when an earlier step moves the body\n(#17974). `axis` and `origin` give the line where it is now and the turn's sense."
```

**0.49.0**

```json
"The edge or round face of the model the turn was picked on, `{edge|face: [x,y,z], body?}`:\nthe move keeps turning about it where it is, when an earlier step moves the body\n(#17974). `axis` gives the turn's sense, and with `origin` the line used when the edge\nis not found."
```

Native metadata comparison only; runtime compatibility is not verified.
