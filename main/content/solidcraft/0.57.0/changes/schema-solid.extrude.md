{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "solid.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-solid.extrude.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/solid.extrude.md)

[Current command](../commands/solid.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/component_name ` | **Not present** | `` {"default": null, "description": "With `new_component`: the component's name. Default: `Component1`, `Component2`…", "type": ["string", "null"]} `` |
| ` /properties/new_component ` | **Not present** | `` {"default": null, "description": "True: as `operation: new_component`. False, in `timeline.redefine`: take the feature out\nof the component it started.", "type": ["boolean", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/component ` | **Not present** | `` {"description": "The component an extrude made with `operation: new_component`. Left out otherwise.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
