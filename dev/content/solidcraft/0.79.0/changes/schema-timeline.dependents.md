{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.dependents — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-timeline.dependents.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.dependents.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/FeatureKeys ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"items": {"minimum": 0, "type": ["integer", "string"]}, "maxItems": 10000, "type": "array"}], "description": "One feature name, or a list of feature names and ids."} ` |
| ` /anyOf ` | **Not present** | ` [{"required": ["feature"]}, {"required": ["features"]}] ` |
| ` /description ` | ` "What would go with a feature if it were deleted, and which later features would fail\nwithout it. Nothing is changed." ` | `` "What would go with a feature, or with several deleted together, and which later features would\nfail without them. Nothing is changed. Give `feature`, `features` or both." `` |
| ` /properties/features ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/FeatureKeys"}, {"type": "null"}], "description": "Features checked as one delete, by name or id: one name, or a list. `null` is read as\nabsent."} `` |
| ` /properties/to_marker ` | See value pair 5 | See value pair 5 |
| ` /required ` | ` ["feature"] ` | **Not present** |

#### Value pair 5: ` /properties/to_marker `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "With the history rolled back, check only the features before the marker: the ones after it\nare not built, and `unchecked` names them. Default: false, the whole history is checked.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/deleted_with_it/description ` | ` "The names of the other features that deleting it would delete too." ` | ` "The names of the other features that deleting it, or them, would delete too." ` |
| ` /properties/lost_canvases ` | **Not present** | ` {"description": "The names of the canvases that take their size and place from a sketch that would go. They\nstay in the design, at the size and place set by hand. Left out when none.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/unchecked ` | **Not present** | `` {"description": "The features after the marker that `to_marker` left unchecked. Left out when none.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/would_fail/description ` | ` "The names of the features that work now and would fail without it." ` | ` "The names of the features that work now and would fail without it, or them." ` |

Native metadata comparison only; runtime compatibility is not verified.
