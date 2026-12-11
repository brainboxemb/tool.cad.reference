{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "surface.thicken — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-surface.thicken.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.thicken.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component_name ` | **Not present** | `` {"default": null, "description": "With `new_component`: the component's name. Default: `Component1`, `Component2`…", "type": ["string", "null"]} `` |
| ` /properties/keep_removed ` | **Not present** | `` {"default": null, "description": "A cut only: each body the cut takes material from also gives a new body of that\nmaterial, the first named `body_name` where the command takes one. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/new_component ` | **Not present** | `` {"default": null, "description": "True: as `operation: new_component`. False, in `timeline.redefine`: take the feature out\nof the component it started.", "type": ["boolean", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
