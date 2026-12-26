{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.thread — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.thread.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.thread.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/chamfer_angle/description ` | `` "A chamfered end's angle to the axis, on any thread, cosmetic or modelled: a shaft's tip, a\nhole's countersunk entry. Default: 45 deg. Only with `tip: start` or `both`." `` | `` "A chamfered end's angle to the axis, on any thread, cosmetic or modelled: a shaft's tip, a\nhole's countersunk entry. Default: 45 deg. Only with `tip: start`, `end` or `both`." `` |
| ` /properties/chamfer_depth/description ` | See value pair 2 | See value pair 2 |
| ` /properties/clearance ` | See value pair 3 | See value pair 3 |
| ` /properties/start_on_face ` | See value pair 4 | See value pair 4 |
| ` /properties/tip/description ` | See value pair 5 | See value pair 5 |
| ` /properties/tip/enum ` | ` ["none", "start", "both", null] ` | ` ["none", "start", "end", "both", null] ` |

#### Value pair 2: ` /properties/chamfer_depth/description `

**0.61.0**

```json
"A chamfered end's depth, radial: on a shaft from the major diameter, in a hole from the\nminor. Default for a metric shaft: down to the external minor diameter d3 = d - 1.226869 P\n(ISO 724), the largest ISO 4753 allows; for every other thread as far past its root in\nproportion to its depth (1.226869 / 1.082532 of it). Only with `tip: start` or `both`."
```

**0.73.0**

```json
"A chamfered end's depth, radial: on a shaft from the major diameter, in a hole from the\nminor. Default for a metric shaft: down to the external minor diameter d3 = d - 1.226869 P\n(ISO 724), the largest ISO 4753 allows; for every other thread as far past its root in\nproportion to its depth (1.226869 / 1.082532 of it). Only with `tip: start`, `end` or `both`."
```

#### Value pair 3: ` /properties/clearance `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "A modelled thread's clearance, radial, in mm: its whole profile moved that far away from\nthe material, so a printed bolt and nut fit. 0 or more, less than the thread's depth; not on\na taper pipe thread. Default: 0, the thread's own size."
}
```

#### Value pair 4: ` /properties/start_on_face `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "False keeps the start older designs' modelled grooves have, on the world axes; true starts\nthe groove on the side of a Cylinder or of an extruded sketch circle on the frame that\ncylinder was built on, round the axis on its y axis and along it at the end its axis starts\nfrom, so it turns with the part. Any other face, such as an imported one, keeps the start\non the world axes. Default: true.",
  "type": "boolean"
}
```

#### Value pair 5: ` /properties/tip/description `

**0.61.0**

```json
"Chamfered ends, on any thread, cosmetic or modelled: on a shaft a chamfered end as in ISO 4753, the last teeth tapering into the cone; in a hole a countersunk entry. none; start (the end the thread starts from, which must be free: not with an `offset`, which starts the thread inside the face); or both (each free end the thread reaches). A modelled thread's chamfered end is the same cut as a Chamfer of that rim after the Thread: the cone trims the thread's first teeth. Default: none."
```

**0.73.0**

```json
"Chamfered ends, on any thread, cosmetic or modelled: on a shaft a chamfered end as in ISO 4753, the last teeth tapering into the cone; in a hole a countersunk entry. none; start (the end the thread starts from, which must be free: not with an `offset`, which starts the thread inside the face); end (only the far end, which must be free); or both (each free end the thread reaches). A modelled thread's chamfered end is the same cut as a Chamfer of that rim after the Thread: the cone trims the thread's first teeth. Default: none."
```

Native metadata comparison only; runtime compatibility is not verified.
