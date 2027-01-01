{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_constraint",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_constraint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_constraint.json)

2D drafting \> Drafting constraints \> \`drafting\_edit\_constraint\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_constraint.json)

## Native command JSON Schema

Changes a dimensional constraint of a drawing's 2D drafting (mitcad#4753), one undo step: its expression (its group solved again with the new value, refused when the geometry cannot reach it), its name (the expressions that use it follow), its form, dimension style or label place. Result: drawing, constraint, groups. Its reference: model\_reference \{"command": "drafting\_edit\_constraint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_constraint" ` | Yes |  |  |
| ` constraint ` | ` string ` | Yes | The constraint, by handle or name (d1) |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` expression ` | ` string ` | No | Its new value or expression |  |
| ` form ` | ` enum ` | No | Dynamic: shown at a fixed size on the screen, not plotted; annotational: drawn with a dimension style and plotted | enum: ` ["dynamic", "annotational"] ` |
| ` name ` | ` string ` | No | Its new name |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` style ` | ` string ` | No | An annotational constraint's dimension style, by name or handle |  |
| ` text_at ` | ` array ` of (` number `) | No | Where its value is shown, in the space's coordinates | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` text_at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_edit_constraint",
    "constraint": "d1",
    "drawing": "D1",
    "expression": "40"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a dimensional constraint of a drawing's 2D drafting (mitcad#4753), one undo step: its expression (its group solved again with the new value, refused when the geometry cannot reach it), its name (the expressions that use it follow), its form, dimension style or label place. Result: drawing, constraint, groups. Its reference: model_reference {\"command\": \"drafting_edit_constraint\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_constraint",
      "constraint": "d1",
      "drawing": "D1",
      "expression": "40"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_edit_constraint"
    },
    "constraint": {
      "description": "The constraint, by handle or name (d1)",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "expression": {
      "description": "Its new value or expression",
      "type": "string"
    },
    "form": {
      "description": "Dynamic: shown at a fixed size on the screen, not plotted; annotational: drawn with a dimension style and plotted",
      "enum": [
        "dynamic",
        "annotational"
      ]
    },
    "name": {
      "description": "Its new name",
      "type": "string"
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
    "constraint"
  ],
  "title": "drafting_edit_constraint",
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

#### `drafting_edit_constraint`

```json
{"cmd": "drafting_edit_constraint", "drawing": "D1", "constraint": "d1",
 "expression": "40"}
```

- `constraint` by handle or name. `expression` (its group solved again;
  refused when the geometry cannot reach it), `name` (the expressions
  that use it follow), `form`, `style`, `text_at`: at least one.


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
