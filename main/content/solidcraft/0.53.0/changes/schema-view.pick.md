{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "view.pick — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-view.pick.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/view.pick.md)

[Current command](../commands/view.pick.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/NameList ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"items": {"type": "string"}, "maxItems": 10000, "type": "array"}], "description": "A name, or a list of names (at most 10000)."} ` |
| ` /properties/bodies ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/bodies `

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
  "description": "Only these bodies, by name, of the bodies shown, as `inspect.clearance` names them; a\nname that is no body is refused. Default (or `null`): every shown body. An empty list\nnames none, so the rays (or pixels) meet no body. Headless and in the running app alike."
}
```

Native metadata comparison only; runtime compatibility is not verified.
