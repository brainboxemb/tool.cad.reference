{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.inspect.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.inspect.md)

[Current command](../commands/sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/SketchPlaneReply ` | See value pair 1 | See value pair 1 |
| ` /properties/planar_dof ` | **Not present** | ` {"description": "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608).", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /properties/plane/$ref ` | **Not present** | ` "#/$defs/SketchPlaneReply" ` |
| ` /properties/plane/additionalProperties ` | ` true ` | **Not present** |
| ` /properties/plane/description ` | ` "Where it lies, as saved." ` | ` "The evaluated plane in its component's coordinates, including resolved face attachments." ` |
| ` /properties/plane/type ` | ` "object" ` | **Not present** |
| ` /properties/wire_constraints ` | **Not present** | ` {"description": "The 3D constraints and dimensions, as saved.", "items": {"additionalProperties": true, "type": "object"}, "type": "array"} ` |
| ` /properties/wires_solve ` | **Not present** | `` {"additionalProperties": true, "description": "The 3D constraints' solve (#10608): `{ok, dof, failing, ...}`, or null for a sketch with\nno drawn 3D curves. Its freedoms are counted in `dof`.", "type": ["object", "null"]} `` |
| ` /properties/world_plane ` | See value pair 9 | See value pair 9 |
| ` /required ` | ` ["id", "name", "plane", "status", "dof", "fully_constrained", "failing", "curves", "points", "constraints", "profiles", "profiles_3d", "links", "wires", "visible"] ` | ` ["id", "name", "plane", "world_plane", "status", "dof", "fully_constrained", "planar_dof", "failing", "wires_solve", "wire_constraints", "curves", "points", "constraints", "profiles", "profiles_3d", "links", "wires", "visible"] ` |

#### Value pair 1: ` /$defs/SketchPlaneReply `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "A sketch plane: its origin and orthonormal axes. Its normal is `x_dir` crossed with `y_dir`.",
  "properties": {
    "origin": {
      "description": "The sketch origin, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "x_dir": {
      "description": "Sketch X, a unit direction.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "y_dir": {
      "description": "Sketch Y, a unit direction perpendicular to X.",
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
    "origin",
    "x_dir",
    "y_dir"
  ],
  "type": "object"
}
```

#### Value pair 9: ` /properties/world_plane `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "$ref": "#/$defs/SketchPlaneReply",
  "description": "The frame used by `points[].world`, including pending moves and the active authoring path.\nWithout an explicit authoring path for the sketch's component, uses its first placement.\nIf the placed model has no copy of the sketch, uses the component-local `plane`, as the points do."
}
```

Native metadata comparison only; runtime compatibility is not verified.
