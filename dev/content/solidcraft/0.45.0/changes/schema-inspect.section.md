{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "inspect.section — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-inspect.section.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/inspect.section.md)

[Current command](../commands/inspect.section.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/PlaneIds ` | **Not present** | ` {"anyOf": [{"format": "uint64", "minimum": 0, "type": "integer"}, {"items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"}], "description": "One plane's id or a list of them."} ` |
| ` /properties/add ` | **Not present** | ` {"description": "Add the plane to the section instead of replacing it (at most 6 planes).", "type": ["boolean", "null"]} ` |
| ` /properties/folder ` | **Not present** | ` {"description": "The Analysis folder's eye: false hides the planes on show until true brings them back.", "type": ["boolean", "null"]} ` |
| ` /properties/hide ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PlaneIds"}, {"type": "null"}], "description": "Hide planes (by id): they stay in the section and cut nothing."} ` |
| ` /properties/offset/description ` | ` "Signed distance along the original plane normal, in design units or an expression." ` | ` "Signed distance against the original plane normal (positive cuts more away), in design units or an expression." ` |
| ` /properties/remove ` | **Not present** | ` {"description": "Take this plane (by id) out of the section.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /properties/replace ` | **Not present** | `` {"description": "Move this plane (by id) to `plane`, keeping the others.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/show ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PlaneIds"}, {"type": "null"}], "description": "Show hidden planes (by id) again."} ` |

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/Section/properties/id ` | **Not present** | ` {"format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /$defs/Section/required ` | ` ["origin", "normal", "hatch"] ` | ` ["id", "origin", "normal", "hatch"] ` |
| ` /$defs/SectionPlaneState ` | See value pair 3 | See value pair 3 |
| ` /properties/folder ` | **Not present** | ` {"description": "While the Analysis folder is hidden: the ids that come back with it.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": ["array", "null"]} ` |
| ` /properties/planes ` | **Not present** | ` {"description": "Every plane of the section, by id.", "items": {"$ref": "#/$defs/SectionPlaneState"}, "type": "array"} ` |
| ` /required ` | ` ["section"] ` | ` ["section", "planes", "folder"] ` |

#### Value pair 3: ` /$defs/SectionPlaneState `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "properties": {
    "hidden": {
      "type": "boolean"
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "normal": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "origin": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "id",
    "origin",
    "normal",
    "hidden"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
