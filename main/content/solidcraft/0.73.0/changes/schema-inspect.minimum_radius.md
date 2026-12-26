{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.minimum_radius — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.minimum_radius.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.minimum_radius.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | `` "The smallest radius of curvature of each sketch curve, edge or face, and where it is. With\nnone of `curves`, `edges` and `faces`: every face of every body." `` | `` "The smallest radius of curvature of each sketch curve, edge or face, and where it is. With\nnone of `curves`, `edges` and `faces`: every face of every shown body. A pick finds only a\nshown body's edge or face." `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RadiusItem/properties/min_radius/description ` | `` "Its smallest radius of curvature (mm); `null` when it is straight or flat." `` | `` "Its smallest radius of curvature (mm); `null` when straight, flat or refused (see `note`)." `` |
| ` /$defs/RadiusItem/properties/note ` | **Not present** | ` {"description": "Why the exact reading was refused, naming the body and face, for picks and listings.", "type": ["string", "null"]} ` |
| ` /properties/min_radius/description ` | `` "The smallest of them all (mm); `null` when everything is straight or flat." `` | `` "The smallest measured radius (mm); `null` when no finite radius was measured.\nRefused faces are excluded (see `unmeasured`)." `` |
| ` /properties/unmeasured ` | See value pair 4 | See value pair 4 |

#### Value pair 4: ` /properties/unmeasured `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How many of the faces could not be measured, so that `min_radius` leaves them out: a\ntighter bend may be on one. Their items carry a `note`. Absent when every face was read.",
  "format": "uint",
  "minimum": 0,
  "type": "integer"
}
```

Native metadata comparison only; runtime compatibility is not verified.
