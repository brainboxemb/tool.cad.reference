{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "config.rule — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-config.rule.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/config.rule.md)

[Current command](../commands/config.rule.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/rule/properties/enforce_on_edit ` | See value pair 1 | See value pair 1 |
| ` /properties/rules/items/properties/enforce_on_edit ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/rule/properties/enforce_on_edit `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Also hold a parameter_range or allow_parameter_values restriction when a parameter is changed by an ordinary edit (parameters.change), refusing the edit and naming the rule. Default: false (checked at activation and preview only). Generators set it on the limits they declare.",
  "type": "boolean"
}
```

#### Value pair 2: ` /properties/rules/items/properties/enforce_on_edit `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Also hold a parameter_range or allow_parameter_values restriction when a parameter is changed by an ordinary edit (parameters.change), refusing the edit and naming the rule. Default: false (checked at activation and preview only). Generators set it on the limits they declare.",
  "type": "boolean"
}
```

Native metadata comparison only; runtime compatibility is not verified.
