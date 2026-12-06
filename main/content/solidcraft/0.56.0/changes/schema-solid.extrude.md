{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.extrude.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.extrude.md)

[Current command](../commands/solid.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/all_bodies_touched ` | See value pair 1 | See value pair 1 |
| ` /properties/face/description ` | ` "A point on a planar body face to extrude instead of a sketch profile." ` | `` "A point on a planar body face to extrude instead of a sketch profile. When `face` is given,\nomit `sketch` and `profiles`." `` |
| ` /properties/profiles/description ` | `` "Which of the sketch's profiles to extrude. Default: all of them. Ignored when `face` is\ngiven; not allowed with `thin`." `` | `` "Which of the sketch's profiles to extrude. Default: all of them.\nMust be omitted when `face` is given. Not allowed with `thin`." `` |
| ` /properties/sketch/description ` | `` "The sketch to extrude, by id or name. Default: the active sketch, else the last one.\nIgnored when `face` is given." `` | `` "The sketch to extrude, by id or name. Default: the active sketch, else the last one.\nMust be omitted when `face` is given." `` |
| ` /properties/targets/description ` | ` "The bodies a join, cut or intersect works on. Default for a join from a body's face:\nthat body." ` | ` "The bodies a join, cut or intersect works on. Default for a join from a body's face:\nthat body, and the body a Join To Object runs to." ` |
| ` /properties/to_body_apart/description ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /properties/all_bodies_touched `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "True with no `targets`: a Join or Cut takes every body it touches each time the model\nrebuilds, hidden or not, without the default a Join from a body's face stores or the\nshown bodies kept as its participants.",
  "type": "boolean"
}
```

#### Value pair 6: ` /properties/to_body_apart/description `

**0.54.1**

```json
"On a Join To Object, leave the bodies the `to` and `to2` picks are on as their own\nbodies, so the join changes only the bodies in `targets`. Needs a Join with `to` or `to2`.\nDefault: a call that names its targets leaves those bodies apart; a call that names none\ntakes them too."
```

**0.56.0**

```json
"Kept for older designs. A Join To Object joins the bodies `to` and `to2` lie on only when\nthey are among the targets (true, the default). False is the value designs saved before\nthat keep: those bodies join whatever the targets say. An edit that leaves it out keeps\nthe extrude's own. Needs a Join with `to` or `to2`."
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
