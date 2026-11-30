{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "component.metadata.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-component.metadata.set.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/component.metadata.set.md)

[Current command](../commands/component.metadata.set.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/name_split ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/name_split `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "additionalProperties": false,
  "description": "Derive properties for drawing fields from the name. Null removes the rule.",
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

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/name_split ` | See value pair 1 | See value pair 1 |
| ` /properties/properties/description ` | ` "Its free properties after the change." ` | ` "Its authored free properties after the change." ` |

#### Value pair 1: ` /properties/name_split `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "additionalProperties": false,
  "description": "The optional component name split after the change.",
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
