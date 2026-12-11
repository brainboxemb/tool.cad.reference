{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.commit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-form.prototype.commit.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.commit.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component_name ` | **Not present** | `` {"description": "The name of the component `new_component` makes.", "type": ["string", "null"]} `` |
| ` /properties/new_component ` | **Not present** | `` {"description": "`true` makes the Form in its own component; `false` takes an edited Form out of the\ncomponent it started.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
