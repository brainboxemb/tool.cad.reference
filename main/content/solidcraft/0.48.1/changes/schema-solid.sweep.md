{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.sweep.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.sweep.md)

[Current command](../commands/solid.sweep.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/body ` | See value pair 1 | See value pair 1 |
| ` /properties/face ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Point3"}, {"type": "null"}], "description": "A point on a planar body face to sweep instead of a sketch profile."} ` |
| ` /properties/face_body ` | **Not present** | `` {"default": null, "description": "The body whose face to use, where faces of several bodies meet at `face`.", "type": ["string", "null"]} `` |
| ` /properties/fixed ` | **Not present** | `` {"default": null, "description": "With `face`: the face's plane as a fixed plane, as `solid.extrude`'s.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /properties/body `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "default": null,
  "description": "With `face`, among placed instances: the body whose placement `face` is read in (read by\nthe engine's frame mapping, before the command runs). Default: `face_body`, else the\nbody nearest the point.",
  "type": [
    "string",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
