{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "solid.sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-solid.sweep.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/solid.sweep.md)

[Current command](../commands/solid.sweep.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/PathList ` | See value pair 1 | See value pair 1 |
| ` /properties/path/$ref ` | ` "#/$defs/StringList" ` | ` "#/$defs/PathList" ` |
| ` /properties/path/description ` | ` "The path's curve ids, in order along the path. Not needed when the path is a body's edges." ` | `` "The path's curve ids, in order along the path; an entry may be `{\"sketch\": <sketch>,\n\"curve\": <id>}` for a curve of another sketch (#16168). Not needed when the path is a\nbody's edges." `` |

#### Value pair 1: ` /$defs/PathList `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "type": "string"
    },
    {
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "properties": {
              "curve": {
                "type": "string"
              },
              "sketch": {
                "description": "The sketch the curve is in.",
                "type": [
                  "number",
                  "string"
                ]
              }
            },
            "required": [
              "sketch",
              "curve"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 1000,
      "type": "array"
    }
  ],
  "description": "A curve id of the path's sketch, or a list of path entries; an entry is a curve id or {\"sketch\": <sketch>, \"curve\": <id>} for a curve of another sketch."
}
```

Native metadata comparison only; runtime compatibility is not verified.
