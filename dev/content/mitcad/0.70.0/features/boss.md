{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "boss",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/boss.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/boss.json)

Plastic part features \> boss

## Native reference text

### boss

```json
{"type": "boss", "body": "F1.b0", "face": "F1:top", "point": [30, 30, 3],
 "diameter": 10, "height": 12, "hole_diameter": 4, "hole_depth": 10,
 "draft_angle": "1 deg", "fillet": 1, "ribs": 4, "rib_thickness": 1.5,
 "rib_length": 6, "rib_offset": 2, "rule": "F2"}
```

A round post `diameter` across at the face, `height` high, narrowing by
its draft (default the rule's, else none). `ribs` (0 to 64, rounded; a
count in a length slot, as pattern quantities) stand round it from half
its radius out to `rib_length` past its wall (default its radius),
`rib_thickness` thick (default 0.3 times its radius), their tops
`rib_offset` below its top; the first along the direction × X (× Y for
a direction near X: +Y on a face facing up). `fillet` rounds the root
where the post meets the face (the post's wall only). The hole of
`hole_diameter` runs `hole_depth` down from the top (default: to the
face), straight. Faces: the post `side(c1)` and its top `end(r{c1})`, rib
k's sides `side(c<10+4k>…)`, the hole's wall `side(c2)` and its bottom
`start(r{c2})`, the root's rounds `fillet(<edge>)`. Refused: a draft that
closes the post before its top, a hole not inside the top. A boss cannot
be patterned or mirrored (its hole cuts after its post joins).
