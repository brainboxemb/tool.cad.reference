{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "note.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-note.add.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/note.add.md)

## Registry fields

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.76.0**

```json
"anchor?: [x,y,z] (the point in model space, mm; without it, where the selection points, or the origin); text: the note (may span lines); hidden?: bool (saved but not drawn); plane?: an annotation plane's id (the note lies on it: listed under it, hidden with it, removed with it); component?: id (default: the plane's, else 0, the root) → note: id"
```

**0.77.0**

```json
"anchor?: [x,y,z] (the point in model space, mm; without it, where the selection points, or the origin); text: the note (may span lines); hidden?: bool (saved but not drawn); color?: red, orange, yellow, green, blue or purple (the callout's fill; default: none); plane?: an annotation plane's id (the note lies on it: listed under it, hidden with it, removed with it); component?: id (default: the plane's, else 0, the root) → note: id"
```

Native metadata comparison only; runtime compatibility is not verified.
