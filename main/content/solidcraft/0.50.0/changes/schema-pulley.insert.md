{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "pulley.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-pulley.insert.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/pulley.insert.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "BeltProfile": {
        "description": "The belt profile a pulley fits.",
        "oneOf": [
          {
            "const": "gt2",
            "description": "GT2, 2 mm pitch.",
            "type": "string"
          },
          {
            "const": "htd3m",
            "description": "HTD 3M, 3 mm pitch.",
            "type": "string"
          },
          {
            "const": "htd5m",
            "description": "HTD 5M, 5 mm pitch.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Insert a timing-belt pulley as a new component at the origin, its axis along Z. One undo step.",
    "properties": {
      "belt_width": {
        "default": null,
        "description": "The belt's width in mm (default 6 for gt2, 9 for htd3m, 15 for htd5m). The toothed part is\n1 mm wider so the belt runs free.",
        "format": "double",
        "maximum": 100.0,
        "minimum": 1.0,
        "type": [
          "number",
          "null"
        ]
      },
      "bore_diameter": {
        "default": null,
        "description": "An axle hole's diameter in mm, more than 0 (default: no hole).",
        "exclusiveMinimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "bore_offset": {
        "default": null,
        "description": "The axle hole's centre along +X, in mm (default 0: on the axis). The hole, offset and radius together, must stay at least 0.5 mm inside the grooves' bottoms.",
        "maximum": 160,
        "minimum": -160,
        "type": [
          "number",
          "null"
        ]
      },
      "flanges": {
        "default": null,
        "description": "A flange at each end to keep the belt on (default true).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The component's name (default: the pulley's, such as `GT2 Pulley 20T 6mm`).",
        "type": [
          "string",
          "null"
        ]
      },
      "profile": {
        "$ref": "#/$defs/BeltProfile"
      },
      "teeth": {
        "description": "The number of grooves.",
        "format": "uint32",
        "maximum": 200,
        "minimum": 10,
        "type": "integer"
      }
    },
    "required": [
      "profile",
      "teeth"
    ],
    "title": "PulleyInsertParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `pulley.insert` returns.",
    "properties": {
      "component": {
        "description": "The new component's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The component's name.",
        "type": "string"
      },
      "occurrence": {
        "description": "Its occurrence's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "outside_diameter": {
        "description": "Across the lands between the grooves (mm).",
        "format": "double",
        "type": "number"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pitch_diameter": {
        "description": "The belt's pitch line: teeth × pitch / π (mm).",
        "format": "double",
        "type": "number"
      },
      "width": {
        "description": "Along Z, flanges included (mm).",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "component",
      "occurrence",
      "name",
      "pitch_diameter",
      "outside_diameter",
      "width"
    ],
    "title": "InsertedPulley",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
