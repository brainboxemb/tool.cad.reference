{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "joint.reach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-joint.reach.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/joint.reach.md)

[Current command](../commands/joint.reach.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.54.1**

```json
"Move an occurrence's point to a place in the world by changing the values of the joints on its\nchain, from where they are to the nearest pose within their limits, through motion links and\nkeeping closed loops closed as joint.drive does. With contact sets on, the joints stop where\ntwo parts of a set would pass into each other (`stopped_by_contact`). With `z` the\noccurrence's axis is turned to point that way too. Reaches as far as it can: the reply says how\nclose it got and what stopped it."
```

**0.56.0**

```json
"Move an occurrence's point to a place in the world by changing the values of the joints on its\nchain, from where they are to the nearest pose within their limits, through motion links and\nkeeping closed loops closed as joint.drive does. With contact sets on, the joints stop where\ntwo parts of a set would pass into each other (`stopped_by_contact`), and those that leave both\nparts where they are go on toward the point. With `z` the occurrence's axis is turned to point\nthat way too, and a contact stops every joint. Reaches as far as it can: the reply says how\nclose it got and what stopped it."
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/stopped_by_contact/description ` | `` "With contact sets on: the pair of a set that stopped it where they touch, as `joint.drive`\nsays; `null` when none." `` | `` "With contact sets on: the pair of a set that stopped it where they touch, as `joint.drive`\nsays (joints that leave both where they are went on from there); `null` when none." `` |

Native metadata comparison only; runtime compatibility is not verified.
