{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "view.perspective — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-view.perspective.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/view.perspective.md)

[Current command](../commands/view.perspective.md)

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
  "description": "`view.perspective`: draw the view in perspective or orthographic. A display setting the app\nkeeps, not saved with the design; a sketch being edited is always drawn orthographic.",
  "properties": {
    "enabled": {
      "description": "True draws the view in perspective, false orthographic.",
      "type": "boolean"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "PerspectiveParams",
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
  "description": "What `view.perspective` returns.",
  "properties": {
    "enabled": {
      "description": "Whether the view is drawn in perspective now.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "PerspectiveResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
