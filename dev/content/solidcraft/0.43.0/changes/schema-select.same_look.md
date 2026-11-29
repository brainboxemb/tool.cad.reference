{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "select.same_look — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-select.same_look.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/select.same_look.md)

[Current command](../commands/select.same_look.md)

## Input: introduced

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.42.0**

```json
null
```

**0.43.0**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select the objects that use the same appearance as a body, or as one face of it. `body` names a\nbody in the design and defaults to the body of the current selection; `face` says which face to\ntake the appearance from and defaults to the selected face when the call doesn't name another\nbody. A call with neither and no selection is refused, as is a body or face that isn't there and\nmore than 10,000 matches. What it selects is `select.set`'s own reply. Not an undo step.",
  "properties": {
    "body": {
      "description": "The name of a body in the design. Default: the body of the current selection.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "description": "Which face of that body to take the appearance from. Default: the face of the current\nselection, when the call doesn't name another body.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "SameLookParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.42.0**

```json
null
```

**0.43.0**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.set` returns.",
  "properties": {
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SelectSetResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
