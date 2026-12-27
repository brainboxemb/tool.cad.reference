{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.section — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-inspect.section.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/SectionReference ` | See value pair 1 | See value pair 1 |
| ` /properties/follow ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SectionReference"}, {"type": "null"}], "description": "Follow the named construction plane (true), or place the given world cut relative to this support.\nRequires a saved section. Omit to keep the cut fixed."} ` |
| ` /properties/pivot ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Point3"}, {"type": "null"}]} ` |
| ` /properties/plane/description ` | ` "Required unless clearing. XY/XZ/YZ, construction name/id, or {origin?,normal}." ` | ` "XY/XZ/YZ, construction name/id, or {origin?,normal}. Defaults to the support frame with an explicit reference." ` |
| ` /properties/x_direction ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/AxisDir"}, {"type": "null"}], "description": "World X direction of the cut and pivot before storing them relative to the reference."} ` |

#### Value pair 1: ` /$defs/SectionReference `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "anyOf": [
    {
      "type": "boolean"
    },
    {
      "additionalProperties": false,
      "properties": {
        "feature": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "path": {
          "default": [],
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "feature"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "face"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "body": {
          "type": "string"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "edge"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "saved": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "saved",
        "plane"
      ],
      "type": "object"
    }
  ],
  "description": "A one-time pick. A face or edge index is converted to persistent topology on save."
}
```

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/SectionPlaneState/properties/reference ` | **Not present** | ` {"type": ["string", "null"]} ` |
| ` /$defs/SectionPlaneState/properties/stale ` | **Not present** | ` {"description": "Attached planes always report whether this is only their last known location.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
