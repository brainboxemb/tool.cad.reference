{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.project_to_surface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.project_to_surface.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/sketch.project_to_surface.md)

[Current command](../commands/sketch.project_to_surface.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SurfaceDirectionParam ` | **Not present** | ` {"description": "sketch (any case, the default): along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in.", "pattern": "^([sS][kK][eE][tT][cC][hH]\|[cC][uU][rR][vV][eE])$", "type": "string"} ` |
| ` /properties/direction ` | **Not present** | `` {"$ref": "#/$defs/SurfaceDirectionParam", "description": "Which normal the curves are projected along: `sketch` (default), the active sketch's;\n`curve`, that of the sketch each curve is drawn in."} `` |

Native metadata comparison only; runtime compatibility is not verified.
