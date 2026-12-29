{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "pointcloud.deviation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-pointcloud.deviation.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/pointcloud.deviation.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /anyOf ` | ` [{"required": ["cloud"]}, {"required": ["mesh"]}] ` | ` [{"required": ["cloud"]}, {"properties": {"shown_only": {"enum": [false, null]}}, "required": ["mesh"]}] ` |
| ` /properties/shown_only ` | **Not present** | ` {"default": null, "description": "For a point cloud, apply visibility and up to four point filters before sampling. Default false.", "type": ["boolean", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/left_out ` | **Not present** | ` {"description": "With shown_only, points excluded before sampling, regardless of max_samples.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /properties/left_out_by ` | **Not present** | ` {"description": "With shown_only, active point filter names or visibility if the cloud or its folder is hidden.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/sample_indices ` | **Not present** | ` {"description": "Source point indices in distances order with shown_only and per_point.", "items": {"format": "uint", "minimum": 0, "type": "integer"}, "type": ["array", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
