{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "render.library.studio.prepare — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-render.library.studio.prepare.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/render.library.studio.prepare.md)

[Current command](../commands/render.library.studio.prepare.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/set/properties/job/anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/set/properties/job/description ` | **Not present** | ` "Saved render job. Use method (raster, cpu_raytrace or gpu_path), not the runtime integrator key. Null clears the job. See docs/render-settings.md." ` |

#### Value pair 1: ` /properties/set/properties/job/anyOf `

**0.52.0**

Not present.

**0.53.0**

```json
[
  {
    "type": "null"
  },
  {
    "additionalProperties": false,
    "properties": {
      "method": {
        "enum": [
          "raster"
        ]
      },
      "transparent_background": {
        "default": false,
        "type": "boolean"
      }
    },
    "required": [
      "method"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "method": {
        "enum": [
          "cpu_raytrace"
        ]
      },
      "options": {
        "description": "CPU options; HDR lighting samples are independent of camera samples. Progressive sampling requires primary_samples: 1.",
        "properties": {
          "primary_samples": {
            "default": 1,
            "description": "Camera rays per pixel for fixed sampling.",
            "enum": [
              1,
              4,
              16
            ],
            "type": "integer"
          }
        },
        "type": "object"
      },
      "transparent_background": {
        "default": false,
        "type": "boolean"
      }
    },
    "required": [
      "method"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "method": {
        "enum": [
          "gpu_path"
        ]
      },
      "options": {
        "description": "Saved GPU path tracing options.",
        "type": "object"
      },
      "transparent_background": {
        "default": false,
        "type": "boolean"
      }
    },
    "required": [
      "method"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
