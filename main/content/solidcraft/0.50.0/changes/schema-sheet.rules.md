{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sheet.rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sheet.rules.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sheet.rules.md)

[Current command](../commands/sheet.rules.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/RuleReply/properties/bend_relief_shape ` | **Not present** | ` {"type": "string"} ` |
| ` /$defs/RuleReply/required ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "hem_gap", "gap", "angle_display"] ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display"] ` |
| ` /$defs/RuleValuesReply/properties/bend_relief_shape ` | **Not present** | ` {"type": "string"} ` |
| ` /$defs/RuleValuesReply/required ` | ` ["thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "hem_gap", "gap", "angle_display"] ` | ` ["thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display"] ` |

Native metadata comparison only; runtime compatibility is not verified.
