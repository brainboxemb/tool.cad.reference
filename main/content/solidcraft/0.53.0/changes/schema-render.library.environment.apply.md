{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "render.library.environment.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-render.library.environment.apply.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/render.library.environment.apply.md)

[Current command](../commands/render.library.environment.apply.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/samples/description ` | See value pair 1 | See value pair 1 |
| ` /properties/set/properties/job/anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/set/properties/job/description ` | **Not present** | ` "Saved render job. Use method (raster, cpu_raytrace or gpu_path), not the runtime integrator key. Null clears the job. See docs/render-settings.md." ` |

#### Value pair 1: ` /properties/samples/description `

**0.52.0**

```json
"A CPU setup's samples per lighting estimate: 1, 4, 16 or 64. A GPU setup reads it and\nignores it. Default: 16."
```

**0.53.0**

```json
"A CPU setup's samples per lighting estimate: 1, 4, 16 or 64. A GPU setup reads it and\nignores it. Default: 16. This is independent of camera sampling:\nset.job.options.primary_samples defaults to 1; choose 4 or 16 for\nfixed CPU antialiasing, or configure progressive sampling."
```

#### Value pair 2: ` /properties/set/properties/job/anyOf `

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
