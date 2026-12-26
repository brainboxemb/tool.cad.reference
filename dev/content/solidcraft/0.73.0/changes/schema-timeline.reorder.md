{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.reorder — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.reorder.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.reorder.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /allOf ` | See value pair 1 | See value pair 1 |
| ` /properties/after ` | **Not present** | ` {"$ref": "#/$defs/FeatureRef", "description": "The feature goes right after this other feature, by id or name, found in the timeline as\nit is when the command runs."} ` |
| ` /properties/before ` | **Not present** | `` {"$ref": "#/$defs/FeatureRef", "description": "The feature goes right before this other feature, as `after` reads it."} `` |
| ` /properties/position/description ` | `` "Its new index in the timeline, from 0. A number below 0 is 0, a fraction is cut to a whole\nnumber, and a number past the end is the last slot (the reply's `note` says so)." `` | `` "Its new index in the timeline, from 0. A number below 0 is 0, a fraction is cut to a whole\nnumber, and a number past the end is the last slot (the reply's `note` says so). Give\nexactly one of `position`, `after` and `before`." `` |
| ` /required ` | ` ["feature", "position"] ` | ` ["feature"] ` |

#### Value pair 1: ` /allOf `

**0.61.0**

Not present.

**0.73.0**

```json
[
  {
    "anyOf": [
      {
        "not": {
          "anyOf": [
            {
              "required": [
                "after"
              ]
            },
            {
              "required": [
                "before"
              ]
            }
          ]
        },
        "required": [
          "position"
        ]
      },
      {
        "not": {
          "anyOf": [
            {
              "required": [
                "position"
              ]
            },
            {
              "required": [
                "before"
              ]
            }
          ]
        },
        "required": [
          "after"
        ]
      },
      {
        "not": {
          "anyOf": [
            {
              "required": [
                "position"
              ]
            },
            {
              "required": [
                "after"
              ]
            }
          ]
        },
        "required": [
          "before"
        ]
      }
    ]
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
