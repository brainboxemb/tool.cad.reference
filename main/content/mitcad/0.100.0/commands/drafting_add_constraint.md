{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_add_constraint",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_add_constraint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_add_constraint.json)

2D drafting \> Drafting constraints \> \`drafting\_add\_constraint\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_add_constraint.json)

## Native command JSON Schema

Adds a constraint to entities of a drawing's 2D drafting (mitcad#4753) and solves its group, one undo step. Geometric: coincident, collinear, concentric, fix, parallel, perpendicular, horizontal, vertical, tangent, symmetric (two parts and a line), equal. Dimensional: aligned, horizontal\_distance, vertical\_distance, angular, radius, diameter, named d1, ang1, rad1, dia1 with an expression of the design's parameters and the drawing's other dimensional constraints (lengths in the drawing's unit, angles in degrees). Refused when it cannot hold with the constraints there or they hold it already. Result: drawing, constraint, groups (dof, fully\_constrained, redundant, conflicting, solved). Its reference: model\_reference \{"command": "drafting\_add\_constraint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_add_constraint" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` kind ` | ` enum ` | Yes |  | enum: ` ["coincident", "collinear", "concentric", "fix", "parallel", "perpendicular", "horizontal", "vertical", "tangent", "symmetric", "equal", "aligned", "horizontal_distance", "vertical_distance", "angular", "radius", "diameter"] ` |
| ` refs ` | ` array ` of (` object `) | Yes | The parts it holds, in order | minItems: ` 1 `; maxItems: ` 3 ` |
| ` expression ` | ` string ` | No | A dimensional constraint's value or expression (width/2, d1\*2); left out, its value as drawn |  |
| ` form ` | ` enum ` | No | Dynamic: shown at a fixed size on the screen, not plotted; annotational: drawn with a dimension style and plotted | enum: ` ["dynamic", "annotational"] ` |
| ` name ` | ` string ` | No | A dimensional constraint's name; left out, the next free one (d3) |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` style ` | ` string ` | No | An annotational constraint's dimension style, by name or handle |  |
| ` text_at ` | ` array ` of (` number `) | No | Where its value is shown, in the space's coordinates | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` refs `

- ` Array item ` — ` object `
    - ` entity ` — ` string ` (required in this object): The entity's handle
    - ` part ` — ` string `: start, end, middle, center, vertex N or segment N (a polyline's, from 0); left out, the entity itself

### Structure: ` text_at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_add_constraint",
    "drawing": "D1",
    "kind": "horizontal",
    "refs": [
      {
        "entity": "2A"
      }
    ]
  },
  {
    "cmd": "drafting_add_constraint",
    "drawing": "D1",
    "expression": "width/2",
    "kind": "aligned",
    "refs": [
      {
        "entity": "2A",
        "part": "start"
      },
      {
        "entity": "2B",
        "part": "end"
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a constraint to entities of a drawing's 2D drafting (mitcad#4753) and solves its group, one undo step. Geometric: coincident, collinear, concentric, fix, parallel, perpendicular, horizontal, vertical, tangent, symmetric (two parts and a line), equal. Dimensional: aligned, horizontal_distance, vertical_distance, angular, radius, diameter, named d1, ang1, rad1, dia1 with an expression of the design's parameters and the drawing's other dimensional constraints (lengths in the drawing's unit, angles in degrees). Refused when it cannot hold with the constraints there or they hold it already. Result: drawing, constraint, groups (dof, fully_constrained, redundant, conflicting, solved). Its reference: model_reference {\"command\": \"drafting_add_constraint\"}.",
  "examples": [
    {
      "cmd": "drafting_add_constraint",
      "drawing": "D1",
      "kind": "horizontal",
      "refs": [
        {
          "entity": "2A"
        }
      ]
    },
    {
      "cmd": "drafting_add_constraint",
      "drawing": "D1",
      "expression": "width/2",
      "kind": "aligned",
      "refs": [
        {
          "entity": "2A",
          "part": "start"
        },
        {
          "entity": "2B",
          "part": "end"
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_add_constraint"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "expression": {
      "description": "A dimensional constraint's value or expression (width/2, d1*2); left out, its value as drawn",
      "type": "string"
    },
    "form": {
      "description": "Dynamic: shown at a fixed size on the screen, not plotted; annotational: drawn with a dimension style and plotted",
      "enum": [
        "dynamic",
        "annotational"
      ]
    },
    "kind": {
      "enum": [
        "coincident",
        "collinear",
        "concentric",
        "fix",
        "parallel",
        "perpendicular",
        "horizontal",
        "vertical",
        "tangent",
        "symmetric",
        "equal",
        "aligned",
        "horizontal_distance",
        "vertical_distance",
        "angular",
        "radius",
        "diameter"
      ]
    },
    "name": {
      "description": "A dimensional constraint's name; left out, the next free one (d3)",
      "type": "string"
    },
    "refs": {
      "description": "The parts it holds, in order",
      "items": {
        "properties": {
          "entity": {
            "description": "The entity's handle",
            "type": "string"
          },
          "part": {
            "description": "start, end, middle, center, vertex N or segment N (a polyline's, from 0); left out, the entity itself",
            "type": "string"
          }
        },
        "required": [
          "entity"
        ],
        "type": "object"
      },
      "maxItems": 3,
      "minItems": 1,
      "type": "array"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "style": {
      "description": "An annotational constraint's dimension style, by name or handle",
      "type": "string"
    },
    "text_at": {
      "description": "Where its value is shown, in the space's coordinates",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "kind",
    "refs"
  ],
  "title": "drafting_add_constraint",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

#### `drafting_add_constraint`

```json
{"cmd": "drafting_add_constraint", "drawing": "D1", "kind": "aligned",
 "refs": [{"entity": "2A", "part": "start"}, {"entity": "2B", "part": "end"}],
 "expression": "width/2"}
```

- `sheet` (from 0): its paper space; else the model space. `expression`,
  `name`, `form`, `style` (an annotational one's dimension style, by
  name or handle), `text_at`: a dimensional one's.
- The `expression` follows the design's parameters, and the tables it
  looks values up in itself (`INDEX(Sizes.Value; 1)`): an edit of a cell
  or an import of the table's CSV gives the constraint its new value and
  solves its group again, in the edit's undo step.
- One undo step, `Add Aligned constraint to Drawing1`. Answer: `drawing`,
  `constraint` (`handle`, `kind`, `refs`, `dimensional` with `name`,
  `expression`, `value`: drawing unit or radians, `form`), `groups` (as
  `drafting_constraints`).


## 2D drafting: Dimension on the Model tab

The constraint it adds is a dimensional constraint as Dimensional
Constraint's (`dimensional_constraint`, `DCON`), named `d1`, `ang1`,
`rad1`, `dia1` as those are, but always **annotational** (`"form":
"annotational"` in `drafting_constraints`), the one exception to the
dynamic form `DCON` and `drafting_add_constraint` give by default: it is
drawn as a dimension of the current dimension style, its label
*name=value* (an expression as typed, `d1=2*6`), in the annotational
constraints' tile (`constraints-<n>`) that the Model tab, the sheets'
model space views (`drafting_add_viewport`, a `model_space` view of
`add_drawing_view`), Print and the exported PDF draw, once per view and
at the view's scale, with the true value measured in the model space. A
model space view never draws the constraints' marks (geometric symbols,
dynamic constraints). `drafting_edit_constraint` changes its value, expression, name, form,
style or label place; undo, redo, save and
open keep it as any constraint.
