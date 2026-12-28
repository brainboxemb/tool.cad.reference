{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "view.navigator — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-view.navigator.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.navigator.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/body/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/body/description `

**0.74.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body over\n10,000 triangles, or whose thinnest width is under a fifth of its widest, is refused.\nDefault: unchanged."
```

**0.75.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body of\nup to 10,000 triangles is kept exactly. A body with more is thinned to fit when it can be\n(outlines lose their collinear points and flat faces are triangulated again, then outlines\nmove by at most 0.025%, 0.05% and 0.1% of its longest side, the least that fits; every face\nand its colour stays), and is refused when it cannot be. A body whose thinnest width is\nunder a fifth of its widest is refused. Default: unchanged."
```

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/body/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/body/description `

**0.74.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body over\n10,000 triangles, or whose thinnest width is under a fifth of its widest, is refused.\nDefault: unchanged."
```

**0.75.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body of\nup to 10,000 triangles is kept exactly. A body with more is thinned to fit when it can be\n(outlines lose their collinear points and flat faces are triangulated again, then outlines\nmove by at most 0.025%, 0.05% and 0.1% of its longest side, the least that fits; every face\nand its colour stays), and is refused when it cannot be. A body whose thinnest width is\nunder a fifth of its widest is refused. Default: unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
