{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "component.physical_override — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-component.physical_override.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/component.physical_override.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set or clear the mass values robot exports use for a component's own bodies (a bought motor\nmodelled as a solid block). Its nested components keep theirs. Give none to clear them.\nProperties and the bill of materials keep the mass worked out from the bodies.",
    "properties": {
      "com": {
        "default": null,
        "description": "Centre of mass in mm, in the component's frame. Default: worked out from its bodies.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "component": {
        "$ref": "#/$defs/IdOrName",
        "description": "The component, by id or name. Not the root design."
      },
      "inertia": {
        "default": null,
        "description": "Inertia about the centre of mass, kg m², along the component's axes: xx, yy, zz, xy, xz, yz.\nDefault: worked out from its bodies, scaled by the mass.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 6,
        "minItems": 6,
        "type": [
          "array",
          "null"
        ]
      },
      "mass": {
        "default": null,
        "description": "Mass in kg. Required with `com` or `inertia`.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "component"
    ],
    "title": "PhysicalOverrideParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `component.physical_override` returns.",
    "properties": {
      "component": {
        "description": "The component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mass": {
        "description": "The mass now saved in kg. Absent when cleared.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component"
    ],
    "title": "PhysicalOverrideResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
