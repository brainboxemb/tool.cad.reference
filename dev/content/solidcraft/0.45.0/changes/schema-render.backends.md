{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "render.backends — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-render.backends.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/render.backends.md)

[Current command](../commands/render.backends.md)

## Input: introduced

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` (root) ` | ` null ` | ` {"$schema": "https://json-schema.org/draft/2020-12/schema", "additionalProperties": false, "description": "No parameters: an empty object, as the handlers take it.", "title": "NoParams", "type": "object"} ` |

## Output: introduced

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.43.0**

```json
null
```

**0.45.0**

```json
{
  "$defs": {
    "CpuResourceProfile": {
      "description": "A CPU render resource profile: its id and its image, geometry, memory and work limits.",
      "properties": {
        "id": {
          "description": "The profile's id (`compact`, `studio`, `workstation`)."
        },
        "limits": {
          "additionalProperties": true,
          "type": "object"
        }
      },
      "required": [
        "id",
        "limits"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.backends` returns: metadata only; nothing renders and no GPU is probed.",
  "properties": {
    "backends": {
      "description": "Each backend with its executors, their availability, profiles and limits.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "cpu_resource_profiles": {
      "description": "The CPU raytracer's resource profiles.",
      "items": {
        "$ref": "#/$defs/CpuResourceProfile"
      },
      "type": "array"
    },
    "default_backend": {
      "description": "The backend a render uses unless a setup names another: `builtin`.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "schema_version": {
      "description": "The version of this reply's shape: 1.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "schema_version",
    "default_backend",
    "backends",
    "cpu_resource_profiles"
  ],
  "title": "RenderBackends",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
