{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "form.prototype.validate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-form.prototype.validate.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/form.prototype.validate.md)

[Current command](../commands/form.prototype.validate.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/SeamContinuity ` | See value pair 1 | See value pair 1 |
| ` /$defs/SeamKind ` | See value pair 2 | See value pair 2 |
| ` /$defs/SeamRow ` | See value pair 3 | See value pair 3 |
| ` /properties/seams ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SeamContinuity"}, {"type": "null"}], "default": null, "description": "The fitted patches' seams; `None` until the fit converted."} `` |
| ` /required ` | ` ["tolerance_mm", "staged_forms_not_checked", "stage", "shape", "fit", "conversion", "record", "smlib"] ` | ` ["tolerance_mm", "staged_forms_not_checked", "stage", "shape", "fit", "conversion", "record", "smlib", "seams"] ` |

#### Value pair 1: ` /$defs/SeamContinuity `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "How smoothly the fitted patches meet, measured by the kernel along every seam between two of\nthem at `stations` even steps, the ends included.",
  "properties": {
    "angle_threshold_deg": {
      "description": "A seam whose normal angle passes this is flagged, degrees.",
      "format": "double",
      "type": "number"
    },
    "curvature_threshold_per_mm": {
      "description": "A seam whose curvature jump passes this is flagged, 1/mm.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kinds": {
      "description": "One row per kind of seam the Form has.",
      "items": {
        "$ref": "#/$defs/SeamRow"
      },
      "type": "array"
    },
    "message": {
      "description": "Why the seams were not measured; then `kinds` is empty.",
      "type": [
        "string",
        "null"
      ]
    },
    "stations": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "stations",
    "angle_threshold_deg",
    "curvature_threshold_per_mm",
    "kinds",
    "message"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/SeamKind `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Which kind of seam between two fitted patches. A star point is a cage point where other than\nfour edges meet (more than three on an open boundary).",
  "oneOf": [
    {
      "const": "regular",
      "description": "Neither patch touches a star point.",
      "type": "string"
    },
    {
      "const": "beside_star_point",
      "description": "A patch of it touches a star point, but the seam does not end at one.",
      "type": "string"
    },
    {
      "const": "ending_at_star_point",
      "description": "The seam ends at a star point.",
      "type": "string"
    },
    {
      "const": "crease",
      "description": "Between two cage faces whose shared edges are all creased: sharp by design, never flagged.",
      "type": "string"
    }
  ]
}
```

#### Value pair 3: ` /$defs/SeamRow `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "One kind of seam: how many there are and how smoothly the patches meet across them.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "$ref": "#/$defs/SeamKind"
    },
    "max_curvature_jump_per_mm": {
      "description": "G2: the largest jump of the curvature across them, 1/mm.",
      "format": "double",
      "type": "number"
    },
    "max_normal_angle_deg": {
      "description": "G1: the largest angle between the two patches' normals across these seams, degrees.",
      "format": "double",
      "type": "number"
    },
    "over_threshold": {
      "description": "Seams past either threshold of [`SeamContinuity`].",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "seams": {
      "description": "Seams of this kind that measured.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "unmeasured": {
      "description": "Seams of this kind of which no station measured.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "kind",
    "seams",
    "max_normal_angle_deg",
    "max_curvature_jump_per_mm",
    "over_threshold",
    "unmeasured"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
