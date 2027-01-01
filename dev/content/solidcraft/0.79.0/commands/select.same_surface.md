{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "select.same_surface",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/select.same_surface.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/select.same_surface.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/select.same_surface.json)

## Input JSON Schema

Select every face of a body that lies on the same kind of surface as one of its faces (that face included), whatever its size, place or radius: all the cylinders of a plate with holes, say. The kind is the one the kernel holds the face on, never read off the mesh. \`body\` and \`face\` name the face together, or \`kind\` names the kind. Without \`face\` and \`kind\` the selected faces give them: several selected faces each add their own kind on their own body. Without \`body\`, \`kind\` searches the bodies selected, or whose faces are. When nothing is of that kind, nothing is selected. A mesh body is refused, as is more than 10,000 faces. What it selects is \`select.set\`'s own reply. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The name of a solid or surface body in the design. Default: the bodies of the selection. | default: ` null ` |
| ` face ` | ` integer \| null ` | No | The index of a face of \`body\`, which must be named too. Default: the selected faces. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` kind ` | [` SurfaceType `](#input-json-schema-type-surfacetype) \| ` null ` | No | The kind of surface to select, instead of a \`face\` that shows it. |  |


### Structure: ` kind `

- ` anyOf 1 ` — [` SurfaceType `](#input-json-schema-type-surfacetype)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SurfaceType

` "plane" ` \| ` "cylinder" ` \| ` "cone" ` \| ` "sphere" ` \| ` "torus" ` \| ` "freeform" `

A kind of surface, as Select Same Surface Type tells faces apart.

- ` oneOf 1 ` — ` "plane" `: A flat face.
- ` oneOf 2 ` — ` "cylinder" `: A round face of one radius: a hole, a shaft, a fillet along a straight edge.
- ` oneOf 3 ` — ` "cone" `: A face that narrows evenly round an axis: a countersink, a chamfer round a hole.
- ` oneOf 4 ` — ` "sphere" `: Part of a ball.
- ` oneOf 5 ` — ` "torus" `: Part of a ring: a fillet round a hole or a shaft.
- ` oneOf 6 ` — ` "freeform" `: Any other surface, such as a loft's walls or a flat face the kernel holds as a spline.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SurfaceType": {
      "description": "A kind of surface, as Select Same Surface Type tells faces apart.",
      "oneOf": [
        {
          "const": "plane",
          "description": "A flat face.",
          "type": "string"
        },
        {
          "const": "cylinder",
          "description": "A round face of one radius: a hole, a shaft, a fillet along a straight edge.",
          "type": "string"
        },
        {
          "const": "cone",
          "description": "A face that narrows evenly round an axis: a countersink, a chamfer round a hole.",
          "type": "string"
        },
        {
          "const": "sphere",
          "description": "Part of a ball.",
          "type": "string"
        },
        {
          "const": "torus",
          "description": "Part of a ring: a fillet round a hole or a shaft.",
          "type": "string"
        },
        {
          "const": "freeform",
          "description": "Any other surface, such as a loft's walls or a flat face the kernel holds as a spline.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select every face of a body that lies on the same kind of surface as one of its faces (that face\nincluded), whatever its size, place or radius: all the cylinders of a plate with holes, say. The\nkind is the one the kernel holds the face on, never read off the mesh. `body` and `face` name the\nface together, or `kind` names the kind. Without `face` and `kind` the selected faces give them:\nseveral selected faces each add their own kind on their own body. Without `body`, `kind` searches\nthe bodies selected, or whose faces are. When nothing is of that kind, nothing is selected. A mesh\nbody is refused, as is more than 10,000 faces. What it selects is `select.set`'s own reply. Not an\nundo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The name of a solid or surface body in the design. Default: the bodies of the selection.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "default": null,
      "description": "The index of a face of `body`, which must be named too. Default: the selected faces.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "kind": {
      "anyOf": [
        {
          "$ref": "#/$defs/SurfaceType"
        },
        {
          "type": "null"
        }
      ],
      "description": "The kind of surface to select, instead of a `face` that shows it."
    }
  },
  "title": "SameSurfaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.set` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SelectSetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: solid or surface body name, face?: face index, kind?: plane | cylinder | cone | sphere | torus | freeform (instead of face); defaults to the selected faces → selects every face of the body on the same kind of surface, as the kernel holds it, never the mesh; freeform is any surface that is none of the other five
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.same_surface",
  "label": "Select Same Surface Type",
  "panel": "",
  "params": "body?: solid or surface body name, face?: face index, kind?: plane | cylinder | cone | sphere | torus | freeform (instead of face); defaults to the selected faces → selects every face of the body on the same kind of surface, as the kernel holds it, never the mesh; freeform is any surface that is none of the other five",
  "ribbon": [],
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
