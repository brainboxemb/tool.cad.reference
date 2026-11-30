{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "appearance.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-appearance.list.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/appearance.list.md)

[Current command](../commands/appearance.list.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | `` "`appearance.list` takes one parameter, `body`, optional." `` | `` "`appearance.list` takes two optional parameters: `body` and `active_only`." `` |
| ` /properties/active_only ` | **Not present** | `` {"default": null, "description": "When `true`, include only overrides whose body or component exists in the active model\n(excluding removed, suppressed, rolled-back or orphaned targets). Default: `false`.", "type": ["boolean", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/inactive_bodies ` | **Not present** | `` {"description": "Body names with saved overrides that are not in the active model (removed, suppressed,\nrolled back or orphaned); `appearance.chain` cannot target them while inactive.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
