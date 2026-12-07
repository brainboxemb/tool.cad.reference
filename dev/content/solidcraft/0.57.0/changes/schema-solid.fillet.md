{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "solid.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-solid.fillet.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/solid.fillet.md)

[Current command](../commands/solid.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/FilletTurnParam/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/FilletTurnParam/description `

**0.56.0**

```json
"How two rounds turn where they meet at a sharp side edge on a face they share (the rounds along a boss's base, at its upright edges): auto (the default, mitre with edge_radii) sweeps each turn where the swept turn builds and mitres the rest, never refused where the mitre builds; mitre runs them on to meet in a mitre; swept ends them at the side edge and fills the corner with their section revolved about it, a torus. swept takes type: constant, corner: rolling, no setbacks and fit: exact or reduce, and is refused with the reason where the rounds are unequal, the side edge is curved or tangent, or the ball cannot pass it (a side edge of the rounds' own convexity: a pocket's or a box's corner edge). Matching ignores case."
```

**0.57.0**

```json
"How two rounds turn where they meet at a sharp side edge on a face they share (the rounds along a boss's base at its upright edges, a tray's rim at its inside corners): auto (the default) mitres them, and sweeps a turn only where the mitre does not build; mitre runs them on to meet in a mitre; swept rounds the turn where it can, ending the rounds at the side edge and filling the corner with their section revolved about it, a torus, and mitres every turn it cannot sweep (unequal or variable rounds, a curved or tangent side edge, a side edge the ball cannot pass: a box's outside corner edge), so it is never refused where the mitre builds. With edge_radii, auto and mitre build the mitre. Matching ignores case."
```

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/component ` | **Not present** | `` {"description": "The component an extrude made with `operation: new_component`. Left out otherwise.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
