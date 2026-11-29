{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "component.cycle_color — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-component.cycle_color.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/component.cycle_color.md)

[Current command](../commands/component.cycle_color.md)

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
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Give a component the next colour of the Component Colors palette (`component.cycle_color`). The\ncolour is shared by every instance of the component and is separate from its appearances.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "CycleColorParams",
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
  "description": "What `component.cycle_color` returns: the component it changed and the colour it has now.",
  "properties": {
    "color": {
      "description": "Its identification colour now, as red, green and blue.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "component": {
      "description": "The component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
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
    "component",
    "color"
  ],
  "title": "CycleColorResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
