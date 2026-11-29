{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sheet.manage_rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sheet.manage_rules.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sheet.manage_rules.md)

[Current command](../commands/sheet.manage_rules.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/BendReliefShape ` | See value pair 1 | See value pair 1 |
| ` /properties/bend_relief_shape ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/BendReliefShape"}, {"type": "null"}], "description": "Bend relief shape: rectangular (default), obround or tear. Ignored when deleting."} ` |

#### Value pair 1: ` /$defs/BendReliefShape `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "rectangular, obround or tear, in any case (blanks around it are ignored).",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]|[Oo][Bb][Rr][Oo][Uu][Nn][Dd]|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
  "type": "string"
}
```

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/RuleReply/properties/bend_relief_shape ` | **Not present** | ` {"type": "string"} ` |
| ` /$defs/RuleReply/required ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "hem_gap", "gap", "angle_display"] ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display"] ` |
| ` /$defs/RuleValuesReply/properties/bend_relief_shape ` | **Not present** | ` {"type": "string"} ` |
| ` /$defs/RuleValuesReply/required ` | ` ["thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "hem_gap", "gap", "angle_display"] ` | ` ["thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display"] ` |

Native metadata comparison only; runtime compatibility is not verified.
