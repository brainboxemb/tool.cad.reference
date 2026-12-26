{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.reorder_many — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.reorder_many.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.reorder_many.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /allOf ` | See value pair 1 | See value pair 1 |
| ` /properties/after ` | **Not present** | `` {"$ref": "#/$defs/FeatureRef", "description": "The block goes right after this feature, by id or name, found in the timeline as it is\nwhen the command runs. It can't be one of `features`."} `` |
| ` /properties/before ` | **Not present** | `` {"$ref": "#/$defs/FeatureRef", "description": "The block goes right before this feature, as `after` reads it."} `` |
| ` /properties/position/description ` | See value pair 4 | See value pair 4 |
| ` /required ` | ` ["features", "position"] ` | ` ["features"] ` |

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

#### Value pair 4: ` /properties/position/description `

**0.61.0**

```json
"Where the block goes: the insertion slot among the timeline's features, counted before the\nblock is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a\nnumber past the end is the end."
```

**0.73.0**

```json
"Where the block goes: the insertion slot among the timeline's features, counted before the\nblock is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a\nnumber past the end is the end. Give exactly one of `position`, `after` and `before`."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/position/description ` | ` "The slot asked for, at most the number of features the timeline holds." ` | `` "The slot asked for, or the one `after` or `before` named, at most the number of features\nthe timeline holds." `` |

Native metadata comparison only; runtime compatibility is not verified.
