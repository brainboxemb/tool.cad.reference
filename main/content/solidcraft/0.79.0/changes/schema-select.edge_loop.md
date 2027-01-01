{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "select.edge_loop — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-select.edge_loop.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/select.edge_loop.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/face/description ` | ` "The index of the face whose loop is selected: one of the edge's faces." ` | ` "The index of the face whose loop is selected: one of the edge's faces. Give it to take the\nloop round a sheet's face from one of its free edges." ` |

#### Value pair 1: ` /description `

**0.77.0**

```json
"Select the closed loop of edges around a face that holds one edge (#18094): the edges of that\nface's boundary loop, read from the body's exact topology, not from its mesh. `body` and `edge`\nname the edge together; without them, the last selected edge. `face` says which of the edge's\nfaces gives the loop. Without it, a flat face comes before a curved one (a fillet or a hole's\nwall), then a face with more than one loop (the edge bounds a pocket, a hole or a boss on it),\nthen the face with the lowest index. The loop follows the face, so a vertex where three or more\nedges meet does not make the choice ambiguous. A mesh body has no edge loops and is refused.\nNot an undo step."
```

**0.79.0**

```json
"Select the closed loop of edges around a face that holds one edge (#18094): the edges of that\nface's boundary loop, read from the body's exact topology, not from its mesh. `body` and `edge`\nname the edge together; without them, the last selected edge. `face` says which of the edge's\nfaces gives the loop. Without it, a flat face comes before a curved one (a fillet or a hole's\nwall), then a face with more than one loop (the edge bounds a pocket, a hole or a boss on it),\nthen the face with the lowest index. A free edge of a sheet, with only one face, gives without\n`face` the loop of free edges round the opening it bounds, across as many faces as it takes, as\nPatch closes it. The loop follows the face, so a vertex where three or more\nedges meet does not make the choice ambiguous. A mesh body has no edge loops and is refused.\nNot an undo step."
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/face/description ` | ` "The face whose loop was selected." ` | ` "The face whose loop was selected; for a sheet's opening, the face of the edge given." ` |

Native metadata comparison only; runtime compatibility is not verified.
