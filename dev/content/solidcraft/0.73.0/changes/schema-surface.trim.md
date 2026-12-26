{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.trim.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.trim.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/extend/description ` | See value pair 1 | See value pair 1 |
| ` /properties/keep/description ` | See value pair 2 | See value pair 2 |
| ` /properties/keep_with/anyOf ` | ` [{"$ref": "#/$defs/Point3"}, {"items": {"$ref": "#/$defs/Point3"}, "maxItems": 10000, "minItems": 1, "type": "array"}] ` | ` [{"$ref": "#/$defs/Point3"}, {"items": {"anyOf": [{"$ref": "#/$defs/Point3"}, {"items": {"$ref": "#/$defs/Point3"}, "maxItems": 10000, "minItems": 1, "type": "array"}]}, "maxItems": 10000, "minItems": 1, "type": "array"}] ` |
| ` /properties/keep_with/description ` | See value pair 4 | See value pair 4 |
| ` /properties/stitch/description ` | `` "Mutual trim: the kept pieces are sewn into `body`, and `with` is then gone." `` | `` "Mutual trim only (with `with`), default false: the kept pieces are sewn into `body`, and\n`with` is then gone; refused where they share no edge." `` |
| ` /properties/tool/description ` | See value pair 6 | See value pair 6 |
| ` /properties/with/anyOf ` | **Not present** | ` [{"type": "string"}, {"items": {"type": "string"}, "maxItems": 64, "minItems": 1, "type": "array"}] ` |
| ` /properties/with/description ` | See value pair 8 | See value pair 8 |
| ` /properties/with/type ` | ` "string" ` | **Not present** |

#### Value pair 1: ` /properties/extend/description `

**0.61.0**

```json
"Mutual trim: a surface that stops short of the other is extended to meet it."
```

**0.73.0**

```json
"Mutual trim only (with `with`), default false: the side of a surface that stops short of\nthe other, nearest the other, is continued naturally up to the other's surface, or up to\nits sheet as it is where its faces lie on several surfaces (refused where part of the\nextension would pass beside that sheet). Without it, a surface short of the other is\nrefused."
```

#### Value pair 2: ` /properties/keep/description `

**0.61.0**

```json
"A point on the side to keep, or points on the regions to keep: the pieces that hang together once cut."
```

**0.73.0**

```json
"A point on the side to keep, or points on the regions to keep: the pieces that hang together once cut. Where the cut is by a sheet whose faces lie on several surfaces (a mutual trim or a whole-sheet tool), each point keeps the connected piece nearest it, and a point on the cut is refused. With a whole solid as the tool, one point keeps every piece on its side of the solid, inside or outside, and a list keeps the pieces nearest its points."
```

#### Value pair 4: ` /properties/keep_with/description `

**0.61.0**

```json
"A point on the side to keep, or points on the regions to keep: the pieces that hang together once cut."
```

**0.73.0**

```json
"What to keep of the other surface, as `keep` says of `body`: a point on the side to keep, or points on the regions to keep. With a list of surfaces in `with`, a list with one such entry (a point, or a list of points) per surface, in order."
```

#### Value pair 6: ` /properties/tool/description `

**0.61.0**

```json
"The whole bounded cutting sheet (`body`), or one extended face (`body` and `point`)."
```

**0.73.0**

```json
"The whole bounded cutting sheet or solid (`body`), or one extended face (`body` and `point`). A solid cuts where its boundary meets the surface; one point in `keep` then keeps every part inside the solid (a point inside it) or outside it (a point outside it)."
```

#### Value pair 8: ` /properties/with/description `

**0.61.0**

```json
"Mutual trim: another surface body, one face each; each is cut where the other's surface (extended) meets it. Leave out `plane`, `tool` and `curves`."
```

**0.73.0**

```json
"Mutual trim: another surface body; either or both may have several faces. Each is cut where the other meets it: by the other's surface (extended) when the other is one face or all its faces lie on one surface (coplanar stitched patches), else by the other's whole bounded sheet as it is, which must cut it through (a sheet that meets it only inside is refused). A surface whose edge or corner lies on the other ends on it and is kept whole; one that touches it only at a corner has no edge to sew, so `stitch` refuses it. `keep_with` says what to keep of it. Leave out `plane`, `tool` and `curves`. A list of surface bodies trims every surface, `body` included, by each of the others as two are (three sheets closing a corner, say), with `keep_with` one entry per surface."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/PickedEdge ` | See value pair 2 | See value pair 2 |
| ` /properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /properties/ms/description ` | ` "How long the feature took to evaluate, in milliseconds." ` | `` "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since)." `` |
| ` /properties/picks ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /$defs/PickedEdge `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Where one edge pick of a fillet or chamfer landed.",
  "properties": {
    "body": {
      "description": "The body the edge is on.",
      "type": "string"
    },
    "distance": {
      "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "edge": {
      "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pick": {
      "description": "The point picked.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "pick",
    "body",
    "edge",
    "index",
    "distance"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/picks `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
  "items": {
    "$ref": "#/$defs/PickedEdge"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
