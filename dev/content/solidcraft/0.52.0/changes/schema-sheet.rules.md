{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sheet.rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sheet.rules.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sheet.rules.md)

[Current command](../commands/sheet.rules.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/RuleReply/description ` | ` "A saved rule's expressions, including the default bend-angle display which the saved\ndesign omits. These are expressions, not evaluated values." ` | ` "A saved rule's expressions, including the default bend-angle display and unfold method which\nthe saved design omits. These are expressions, not evaluated values." ` |
| ` /$defs/RuleReply/properties/unfold_method ` | **Not present** | ` {"type": "string"} ` |
| ` /$defs/RuleReply/properties/unfold_value ` | **Not present** | ` {"description": "Empty unless the rule has a 90° bend deduction or allowance.", "type": "string"} ` |
| ` /$defs/RuleReply/required ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display"] ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display", "unfold_method", "unfold_value"] ` |
| ` /$defs/RuleValuesReply/description ` | ` "Evaluated rule values: lengths in millimetres, dimensionless K-factor and canonical choices." ` | ` "Evaluated rule values: lengths in millimetres, dimensionless K-factor and canonical choices.\nA rule that unfolds by bend deduction or allowance gives the K-factor its 90° value works out to." ` |

Native metadata comparison only; runtime compatibility is not verified.
