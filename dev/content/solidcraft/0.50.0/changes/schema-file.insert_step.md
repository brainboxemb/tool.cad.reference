{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/features_added/description ` | `` "FreeCAD only, with `history: features`: the ids of the features the rebuild added." `` | `` "FreeCAD only, with `history: features` or `sketches`: the ids of the features the rebuild\nadded (with `sketches`, the sketches)." `` |
| ` /properties/history/description ` | `` "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt; absent\nwhen its solids came in as one Import feature." `` | `` "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt;\n`\"sketches\"` when its solids came in as one Import feature with its sketches beside them;\nabsent when its solids came in alone." `` |

Native metadata comparison only; runtime compatibility is not verified.
