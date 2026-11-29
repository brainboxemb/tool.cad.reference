{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "component.properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-component.properties.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/component.properties.md)

[Current command](../commands/component.properties.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/PhysicalOverrideSaved ` | See value pair 1 | See value pair 1 |
| ` /properties/physical_override ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/PhysicalOverrideSaved"}, {"type": "null"}], "description": "What robot exports use instead of the measured values (`component.physical_override`),\nwhen one is saved."} `` |

#### Value pair 1: ` /$defs/PhysicalOverrideSaved `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "description": "A component's saved physical override (`component.physical_override`).",
  "properties": {
    "com": {
      "description": "The centre of mass in the component's frame, in mm; left out for the measured one.",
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "inertia": {
      "description": "The inertia [xx, yy, zz, xy, xz, yz] about the centre of mass along the component's axes,\nin kg m²; left out for the measured one scaled to the mass.",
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
      "description": "The mass, in kg.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "mass"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
