{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "inspect.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-inspect.interference.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/inspect.interference.md)

[Current command](../commands/inspect.interference.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/against ` | See value pair 1 | See value pair 1 |
| ` /properties/bodies/description ` | `` "The bodies to check, by name. Default (or `null`): every body. A name that is no body is\nrefused." `` | `` "The bodies to check, by name. Default (or `null`): every body (but those in `against`,\nwhen it is given). A name that is no body is refused." `` |
| ` /properties/skip_within ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /properties/against `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/NameList"
    },
    {
      "type": "null"
    }
  ],
  "description": "Only pairs with one body in `bodies` and the other here, as in `inspect.clearance`. A\nname that is no body is refused. Default (or `null`): every pair of `bodies`."
}
```

#### Value pair 3: ` /properties/skip_within `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Pairs not to check: of bodies of one occurrence (`occurrence`), or inside one placed\ncomponent, its subcomponents included (`component`), as in `inspect.clearance`. Default\n(or `null`): every pair.",
  "enum": [
    "occurrence",
    "component",
    null
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/checked/description ` | ` "How many solid bodies were checked." ` | `` "How many solid bodies were checked (with `against`: those of `bodies`)." `` |

Native metadata comparison only; runtime compatibility is not verified.
