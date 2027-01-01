{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.drag_scope",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.drag_scope.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.drag_scope.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.drag_scope.json)

## Input JSON Schema

\`assembly.drag\_scope\`: what a left drag on a part does, in any workspace. A setting the window keeps for the session; the design doesn't change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` scope ` | [` DragScope `](#input-json-schema-type-dragscope) | Yes | \`assembly\` (every joint on the part's chain moves), \`subassembly\` (only the joints inside the subassembly it sits in), \`joint\` (only its own joint), \`active\` (in Assemble mode, what sits directly in the active component, each subassembly as one group) or \`none\` (no part moves: the drag selects with a rectangle). |  |


### Referenced types

#### Input JSON Schema type DragScope

` "assembly" ` \| ` "subassembly" ` \| ` "joint" ` \| ` "active" ` \| ` "none" `

What a left drag on a part does: \`assembly.drag\_scope\`'s \`scope\`.

- ` oneOf 1 ` — ` "assembly" `: Every joint on the part's chain moves (\`joint.reach\`'s \`chain\`).
- ` oneOf 2 ` — ` "subassembly" `: Only the joints inside the subassembly the part sits in move.
- ` oneOf 3 ` — ` "joint" `: Only the part's own joint moves.
- ` oneOf 4 ` — ` "active" `: In Assemble mode, what sits directly in the active component moves, each subassembly as one group; what is outside the active component stays.
- ` oneOf 5 ` — ` "none" `: No part moves: the drag selects with a rectangle.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DragScope": {
      "description": "What a left drag on a part does: `assembly.drag_scope`'s `scope`.",
      "oneOf": [
        {
          "const": "assembly",
          "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
          "type": "string"
        },
        {
          "const": "subassembly",
          "description": "Only the joints inside the subassembly the part sits in move.",
          "type": "string"
        },
        {
          "const": "joint",
          "description": "Only the part's own joint moves.",
          "type": "string"
        },
        {
          "const": "active",
          "description": "In Assemble mode, what sits directly in the active component moves, each subassembly as\none group; what is outside the active component stays.",
          "type": "string"
        },
        {
          "const": "none",
          "description": "No part moves: the drag selects with a rectangle.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`assembly.drag_scope`: what a left drag on a part does, in any workspace. A setting the window\nkeeps for the session; the design doesn't change.",
  "properties": {
    "scope": {
      "$ref": "#/$defs/DragScope",
      "description": "`assembly` (every joint on the part's chain moves), `subassembly` (only the joints inside\nthe subassembly it sits in), `joint` (only its own joint), `active` (in Assemble mode, what\nsits directly in the active component, each subassembly as one group) or `none` (no part\nmoves: the drag selects with a rectangle)."
    }
  },
  "required": [
    "scope"
  ],
  "title": "DragScopeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.drag\_scope\` returns: the scope now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` scope ` | [` DragScope `](#output-json-schema-type-dragscope) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type DragScope

` "assembly" ` \| ` "subassembly" ` \| ` "joint" ` \| ` "active" ` \| ` "none" `

What a left drag on a part does: \`assembly.drag\_scope\`'s \`scope\`.

- ` oneOf 1 ` — ` "assembly" `: Every joint on the part's chain moves (\`joint.reach\`'s \`chain\`).
- ` oneOf 2 ` — ` "subassembly" `: Only the joints inside the subassembly the part sits in move.
- ` oneOf 3 ` — ` "joint" `: Only the part's own joint moves.
- ` oneOf 4 ` — ` "active" `: In Assemble mode, what sits directly in the active component moves, each subassembly as one group; what is outside the active component stays.
- ` oneOf 5 ` — ` "none" `: No part moves: the drag selects with a rectangle.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "DragScope": {
      "description": "What a left drag on a part does: `assembly.drag_scope`'s `scope`.",
      "oneOf": [
        {
          "const": "assembly",
          "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
          "type": "string"
        },
        {
          "const": "subassembly",
          "description": "Only the joints inside the subassembly the part sits in move.",
          "type": "string"
        },
        {
          "const": "joint",
          "description": "Only the part's own joint moves.",
          "type": "string"
        },
        {
          "const": "active",
          "description": "In Assemble mode, what sits directly in the active component moves, each subassembly as\none group; what is outside the active component stays.",
          "type": "string"
        },
        {
          "const": "none",
          "description": "No part moves: the drag selects with a rectangle.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.drag_scope` returns: the scope now.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "scope": {
      "$ref": "#/$defs/DragScope"
    }
  },
  "required": [
    "scope"
  ],
  "title": "DragScopeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
scope: assembly|subassembly|joint|active|none → scope. What a left drag on a part does: assembly moves every joint on its chain (the default); subassembly only the joints inside the subassembly it sits in, which stays put; joint only its own joint; active, in Assemble mode, what sits directly in the active component, a subassembly there as one group, and nothing outside it; none moves no part, and the drag selects with a rectangle. The Navigation Bar's Drag menu; kept by the window for the session; the design doesn't change. A part that no joint, rigid group or ground holds is only dragged in Assemble mode.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drag_scope_assembly",
  "id": "assembly.drag_scope",
  "label": "Drag Scope",
  "panel": "",
  "params": "scope: assembly|subassembly|joint|active|none → scope. What a left drag on a part does: assembly moves every joint on its chain (the default); subassembly only the joints inside the subassembly it sits in, which stays put; joint only its own joint; active, in Assemble mode, what sits directly in the active component, a subassembly there as one group, and nothing outside it; none moves no part, and the drag selects with a rectangle. The Navigation Bar's Drag menu; kept by the window for the session; the design doesn't change. A part that no joint, rigid group or ground holds is only dragged in Assemble mode.",
  "ribbon": [
    {
      "group": "Drag",
      "in_menu": false,
      "label": "Drag",
      "tab": "Assemble Mode"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
