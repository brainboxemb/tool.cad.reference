{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "component.metadata — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-component.metadata.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/component.metadata.md)

[Current command](../commands/component.metadata.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/name_split ` | See value pair 1 | See value pair 1 |
| ` /properties/properties/description ` | `` "The free properties, `{name: text}`. Empty for the design." `` | `` "The authored free properties, `{name: text}`. Empty for the design." `` |

#### Value pair 1: ` /properties/name_split `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "additionalProperties": false,
  "description": "The optional component name split used by drawing fields.",
  "properties": {
    "left_property": {
      "maxLength": 128,
      "minLength": 1,
      "type": "string"
    },
    "right_property": {
      "maxLength": 128,
      "minLength": 1,
      "type": "string"
    },
    "separator": {
      "maxLength": 128,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "separator",
    "left_property",
    "right_property"
  ],
  "type": [
    "object",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
