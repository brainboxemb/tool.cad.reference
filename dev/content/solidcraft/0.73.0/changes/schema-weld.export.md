{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.export.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/WeldStatusKind/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/WeldStatusKind/enum ` | ` ["built", "no_longer_fits", "lost", "ambiguous", "failed", "suppressed"] ` | ` ["built", "no_longer_fits", "lost", "ambiguous", "failed", "suppressed", "converted"] ` |
| ` /properties/with_status/description ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/WeldStatusKind/description `

**0.61.0**

```json
"Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape."
```

**0.73.0**

```json
"Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. converted: it is a\nbody now (weld.to_bodies, SY17); deleting that body lays it again. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape."
```

#### Value pair 3: ` /properties/with_status/description `

**0.61.0**

```json
"Fill each weld's `status` and `status_reason` as weld.status gives them: each weld is found\nagain on its parts as they are now and built on a copy of the design, which takes longer.\nLeft out: those columns stay empty and nothing is built."
```

**0.73.0**

```json
"Fill each weld's `status` and `status_reason` as weld.status gives them: each weld is found\nagain on its parts as they are now and built on a copy of the design, which takes longer.\nLeft out: those columns stay empty, and only a weld whose passes or intermittent lengths are\nnot at hand is built, to list them."
```

Native metadata comparison only; runtime compatibility is not verified.
