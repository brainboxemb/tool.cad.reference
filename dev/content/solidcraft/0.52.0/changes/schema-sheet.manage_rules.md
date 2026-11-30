{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sheet.manage_rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sheet.manage_rules.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sheet.manage_rules.md)

[Current command](../commands/sheet.manage_rules.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/SheetUnfoldMethod ` | **Not present** | ` {"description": "k_factor, deduction or allowance, ignoring case and surrounding blanks (also k-factor, k factor, kfactor, bend_deduction and bend_allowance).", "type": "string"} ` |
| ` /properties/unfold_method ` | See value pair 2 | See value pair 2 |
| ` /properties/unfold_value ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/unfold_method `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/SheetUnfoldMethod"
    },
    {
      "type": "null"
    }
  ],
  "description": "Where the bends' K-factor comes from: k_factor (the rule's `k_factor`), or deduction or\nallowance (worked out from `unfold_value`), ignoring case and surrounding blanks.\nIgnored when deleting."
}
```

#### Value pair 3: ` /properties/unfold_value `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "The 90° bend deduction or allowance a press brake chart gives for the rule's thickness and\nbend radius; read only when `unfold_method` is deduction or allowance. Ignored when deleting."
}
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/RuleReply/description ` | ` "A saved rule's expressions, including the default bend-angle display which the saved\ndesign omits. These are expressions, not evaluated values." ` | ` "A saved rule's expressions, including the default bend-angle display and unfold method which\nthe saved design omits. These are expressions, not evaluated values." ` |
| ` /$defs/RuleReply/properties/unfold_method ` | **Not present** | ` {"type": "string"} ` |
| ` /$defs/RuleReply/properties/unfold_value ` | **Not present** | ` {"description": "Empty unless the rule has a 90° bend deduction or allowance.", "type": "string"} ` |
| ` /$defs/RuleReply/required ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display"] ` | ` ["name", "thickness", "k_factor", "bend_radius", "relief_width", "relief_depth", "corner_relief", "corner_relief_shape", "bend_relief_shape", "hem_gap", "gap", "angle_display", "unfold_method", "unfold_value"] ` |
| ` /$defs/RuleValuesReply/description ` | ` "Evaluated rule values: lengths in millimetres, dimensionless K-factor and canonical choices." ` | ` "Evaluated rule values: lengths in millimetres, dimensionless K-factor and canonical choices.\nA rule that unfolds by bend deduction or allowance gives the K-factor its 90° value works out to." ` |

Native metadata comparison only; runtime compatibility is not verified.
