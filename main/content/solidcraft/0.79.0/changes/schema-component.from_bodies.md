{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.from_bodies — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-component.from_bodies.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.from_bodies.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/history ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/history `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "Take each body's history along: the features that built it, and the sketches and\nconstruction geometry only they use, move into its component. A body whose history\nsomething else depends on moves without it, and `notices` says why. Default: `false`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/BodyComponent/properties/feature/description ` | ` "The Body Transfer feature that moved the body, by id." ` | ` "The Body Transfer feature that moved the body, by id. Left out when its history moved." ` |
| ` /$defs/BodyComponent/properties/feature/type ` | ` "integer" ` | ` ["integer", "null"] ` |
| ` /$defs/BodyComponent/properties/history ` | **Not present** | `` {"description": "With `history`: the features and sketches that moved along, by name in timeline order.", "items": {"type": "string"}, "type": "array"} `` |
| ` /$defs/BodyComponent/required ` | ` ["component", "body", "feature"] ` | ` ["component", "body"] ` |
| ` /properties/notices ` | **Not present** | `` {"description": "With `history`: each body that moved without its history, and why; and the sketches,\nconstruction geometry and suppressed features that stay while the rest moves.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
