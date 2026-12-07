{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.create.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.create.md)

[Current command](../commands/drawing.create.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/TangentEdges ` | **Not present** | ` {"description": "Edges where faces meet smoothly: hide (the default) or show.", "enum": ["hide", "show"], "type": "string"} ` |
| ` /properties/tangent_edges ` | **Not present** | ` {"$ref": "#/$defs/TangentEdges", "description": "Whether its views draw tangent edges unless a view chooses: hide or show (the template's when\nnot given; hide for the built-ins)."} ` |
| ` /properties/template/description ` | `` "A built-in's name (`drawing.template.list`) or a .json or .scdwg template file\n(`drawing.template.save`): the design's kind's built-in when not given." `` | `` "A built-in's name (`drawing.template.list`) or a .scdwgt template file (`drawing.template.save`;\na .scdwg drawing file or a .json template file is read too): the design's kind's built-in when\nnot given." `` |

Native metadata comparison only; runtime compatibility is not verified.
