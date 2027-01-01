{
  "referenceBackend": "solidcraft",
  "referenceCategory": "selection",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "selection.get",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/selection.get.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/selection.get.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/selection.get.json)

## Input JSON Schema

Read what is selected.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` detail ` | [` Detail `](#input-json-schema-type-detail) \| ` null ` | No | Resolve each item's geometry (default true). Only the first 500 items are resolved; the reply says so in \`detail\_limit\`. |  |


### Structure: ` detail `

- ` anyOf 1 ` — [` Detail `](#input-json-schema-type-detail)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Detail

` boolean `

true or false.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Detail": {
      "description": "true or false.",
      "type": "boolean"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read what is selected.",
  "properties": {
    "detail": {
      "anyOf": [
        {
          "$ref": "#/$defs/Detail"
        },
        {
          "type": "null"
        }
      ],
      "description": "Resolve each item's geometry (default true). Only the first 500 items are resolved; the\nreply says so in `detail_limit`."
    }
  },
  "title": "SelectionGetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`selection.get\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many things are selected. A whole-body selection (see \[\`all\_bodies\`\]) counts every shown body although \[\`items\`\] is empty. | minimum: ` 0 `; format: ` "uint" ` |
| ` items ` | ` array ` of ([` SelectionItem `](#output-json-schema-type-selectionitem)) | Yes | The selected items, in order. |  |
| ` all_bodies ` | ` boolean ` | No | Every shown body is selected, by scope rather than by name: \[\`items\`\] names no bodies. Left out when false, so an ordinary selection reads as it always did. |  |
| ` detail_limit ` | ` integer \| null ` | No | With \`detail\`, when more than this many items are selected: how many were resolved. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` items `

- ` Array item ` — [` SelectionItem `](#output-json-schema-type-selectionitem)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SelectionItem

` object `

A selected item: its fields as \`select.set\` takes them, \`kind\` as \`type\`, and with \`detail\` what is resolved for it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` enum ` | Yes | What the item is; the same as \`type\`. | enum: ` ["occurrence", "joint_origin", "body", "edge", "face", "cut_face", "cut_edge", "cut_vertex", "feature", "sketch_curve", "sketch_point", "sketch_midpoint", "external_sketch_curve", "external_sketch_point", "sketch_constraint", "profile", "plane", "construction_point", "axis", "vertex"] ` |
| ` type ` | ` enum ` | Yes | What the item is, as \`select.set\` names it. | enum: ` ["occurrence", "joint_origin", "body", "edge", "face", "cut_face", "cut_edge", "cut_vertex", "feature", "sketch_curve", "sketch_point", "sketch_midpoint", "external_sketch_curve", "external_sketch_point", "sketch_constraint", "profile", "plane", "construction_point", "axis", "vertex"] ` |
| ` bodies ` | ` array ` of (` string `) | No | An occurrence's bodies, by world name. |  |
| ` component ` | ` object ` | No | The component, \{id, name\}, of an item in an assembly. |  |
| ` construction ` | ` boolean ` | No | Whether a sketch curve is construction geometry. |  |
| ` direction ` | ` not specified ` | No | An edge's direction. |  |
| ` driven ` | ` boolean ` | No | Whether a constraint is a reference dimension. |  |
| ` end ` | ` not specified ` | No | An edge's end. |  |
| ` entity ` | ` string ` | No | What a sketch item is: line, circle, arc, point, midpoint and so on. |  |
| ` feature ` | ` object ` | No | A body's feature: \{id, name\}. |  |
| ` feature_type ` | ` string ` | No | A feature's type. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` grounded ` | ` boolean ` | No | Whether an occurrence is grounded. |  |
| ` name ` | ` string ` | No | A face's or edge's persistent name, a feature's, occurrence's or joint origin's name. |  |
| ` name_exact ` | ` not specified ` | No | Whether a face's name is exact. |  |
| ` occurrence_path ` | ` array ` of (` integer `) | No | The occurrence ids from the top of an assembly. |  |
| ` parameter ` | ` string ` | No | The parameter a dimension is named after. |  |
| ` position ` | ` not specified ` | No | Where a sketch point, midpoint or joint origin is in the world. |  |
| ` sketch ` | ` integer ` | No | A sketch item's sketch, by feature id. |  |
| ` sketch_name ` | ` string ` | No | That sketch's name. |  |
| ` start ` | ` not specified ` | No | An edge's start. |  |
| ` suppressed ` | ` boolean ` | No | Whether a feature is suppressed. |  |
| ` surface ` | ` object ` | No | A face's surface: its type and the figures that go with it. A torus's \`major\_radius\` is more than 0, less than its \`minor\_radius\` on a barrel's lemon-shaped side. |  |
| ` visible ` | ` boolean ` | No | Whether a body or joint origin is shown. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SelectionItem": {
      "additionalProperties": true,
      "description": "A selected item: its fields as `select.set` takes them, `kind` as `type`, and with `detail` what is resolved for it.",
      "properties": {
        "bodies": {
          "description": "An occurrence's bodies, by world name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The component, {id, name}, of an item in an assembly.",
          "type": "object"
        },
        "construction": {
          "description": "Whether a sketch curve is construction geometry.",
          "type": "boolean"
        },
        "direction": {
          "description": "An edge's direction."
        },
        "driven": {
          "description": "Whether a constraint is a reference dimension.",
          "type": "boolean"
        },
        "end": {
          "description": "An edge's end."
        },
        "entity": {
          "description": "What a sketch item is: line, circle, arc, point, midpoint and so on.",
          "type": "string"
        },
        "feature": {
          "description": "A body's feature: {id, name}.",
          "type": "object"
        },
        "feature_type": {
          "description": "A feature's type.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "grounded": {
          "description": "Whether an occurrence is grounded.",
          "type": "boolean"
        },
        "kind": {
          "description": "What the item is; the same as `type`.",
          "enum": [
            "occurrence",
            "joint_origin",
            "body",
            "edge",
            "face",
            "cut_face",
            "cut_edge",
            "cut_vertex",
            "feature",
            "sketch_curve",
            "sketch_point",
            "sketch_midpoint",
            "external_sketch_curve",
            "external_sketch_point",
            "sketch_constraint",
            "profile",
            "plane",
            "construction_point",
            "axis",
            "vertex"
          ]
        },
        "name": {
          "description": "A face's or edge's persistent name, a feature's, occurrence's or joint origin's name.",
          "type": "string"
        },
        "name_exact": {
          "description": "Whether a face's name is exact."
        },
        "occurrence_path": {
          "description": "The occurrence ids from the top of an assembly.",
          "items": {
            "type": "integer"
          },
          "type": "array"
        },
        "parameter": {
          "description": "The parameter a dimension is named after.",
          "type": "string"
        },
        "position": {
          "description": "Where a sketch point, midpoint or joint origin is in the world."
        },
        "sketch": {
          "description": "A sketch item's sketch, by feature id.",
          "type": "integer"
        },
        "sketch_name": {
          "description": "That sketch's name.",
          "type": "string"
        },
        "start": {
          "description": "An edge's start."
        },
        "suppressed": {
          "description": "Whether a feature is suppressed.",
          "type": "boolean"
        },
        "surface": {
          "description": "A face's surface: its type and the figures that go with it. A torus's `major_radius` is more than 0, less than its `minor_radius` on a barrel's lemon-shaped side.",
          "type": "object"
        },
        "type": {
          "description": "What the item is, as `select.set` names it.",
          "enum": [
            "occurrence",
            "joint_origin",
            "body",
            "edge",
            "face",
            "cut_face",
            "cut_edge",
            "cut_vertex",
            "feature",
            "sketch_curve",
            "sketch_point",
            "sketch_midpoint",
            "external_sketch_curve",
            "external_sketch_point",
            "sketch_constraint",
            "profile",
            "plane",
            "construction_point",
            "axis",
            "vertex"
          ]
        },
        "visible": {
          "description": "Whether a body or joint origin is shown.",
          "type": "boolean"
        }
      },
      "required": [
        "kind",
        "type"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `selection.get` returns.",
  "properties": {
    "all_bodies": {
      "description": "Every shown body is selected, by scope rather than by name: [`items`] names no bodies.\nLeft out when false, so an ordinary selection reads as it always did.",
      "type": "boolean"
    },
    "count": {
      "description": "How many things are selected. A whole-body selection (see [`all_bodies`]) counts every\nshown body although [`items`] is empty.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "detail_limit": {
      "description": "With `detail`, when more than this many items are selected: how many were resolved.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "items": {
      "description": "The selected items, in order.",
      "items": {
        "$ref": "#/$defs/SelectionItem"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "count",
    "items"
  ],
  "title": "SelectionGetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
detail?: bool (default true: resolve each item's geometry) → {count, items: [{kind (= type: body|face|edge|vertex|feature|sketch_curve|sketch_point|sketch_midpoint|sketch_constraint|profile|plane|axis|construction_point|joint_origin|occurrence…), the selection's own fields as select.set takes them (body, index, point, id, sketch, path…), and with detail: face: name (persistent face name), name_exact, surface ({type: plane|cylinder|cone|sphere|torus|other, normal/point, origin/axis/radius…}), area_mm2, planar; edge: name (persistent edge name), curve (line|circle|arc|other), length_mm, start, end, center/axis/radius for round edges; body: volume_mm3, feature, visible; joint origin: name, visible, position when resolved; any body item: component {id, name} and occurrence_path in an assembly; sketch items: sketch (its id, as select.set takes it), sketch_name, entity (line|circle|arc|point|midpoint|…), position for points and midpoints}]}; read-only, [] when nothing is selected
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "selection.get",
  "label": "Get Selection",
  "panel": "",
  "params": "detail?: bool (default true: resolve each item's geometry) → {count, items: [{kind (= type: body|face|edge|vertex|feature|sketch_curve|sketch_point|sketch_midpoint|sketch_constraint|profile|plane|axis|construction_point|joint_origin|occurrence…), the selection's own fields as select.set takes them (body, index, point, id, sketch, path…), and with detail: face: name (persistent face name), name_exact, surface ({type: plane|cylinder|cone|sphere|torus|other, normal/point, origin/axis/radius…}), area_mm2, planar; edge: name (persistent edge name), curve (line|circle|arc|other), length_mm, start, end, center/axis/radius for round edges; body: volume_mm3, feature, visible; joint origin: name, visible, position when resolved; any body item: component {id, name} and occurrence_path in an assembly; sketch items: sketch (its id, as select.set takes it), sketch_name, entity (line|circle|arc|point|midpoint|…), position for points and midpoints}]}; read-only, [] when nothing is selected",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | output: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
