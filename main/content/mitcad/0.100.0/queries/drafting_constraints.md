{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_constraints",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_constraints.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_constraints.json)

2D drafting \> Drafting constraints \> \`drafting\_constraints\`

## Native reference text

#### `drafting_constraints`

```json
{"query": "drafting_constraints", "drawing": "D1", "entities": ["2A"]}
```

- The constraints of the space (`sheet`), or of the groups of the
  `entities` given, and `groups`: `entities`, `constraints`, `dof`,
  `fully_constrained` (entities), `redundant` and `conflicting`
  (constraints), `solved`.

Code: `core/drafting/src/constraint.rs` (store, groups, solving,
following edits and parameters), `core/drafting/src/constraint/build.rs`
(the solver adapter), `core/drafting/src/constraint/expression.rs`,
`core/drafting/src/command/constraint_cmds.rs`,
`core/model/src/document/drawings.rs` (`set_drawing`,
`follow_drafting_parameters`), `core/model-api/src/drafting_constraints.rs`,
`core/mcp/src/schemas/drafting_constraints.rs`. Tests:
`core/drafting/src/constraint/tests.rs`,
`core/drafting/src/command/constraint_cmds_tests.rs`,
`core/model-tests/api/src/drafting_constraints_4753_tests.rs`,
`core/model-tests/drawing/src/copied_constraints_6726_tests.rs`,
`core/model-tests/api/src/drafting_table_constraints_6715_tests.rs`, the UI test
`tools/ui-scripts/drafting-constraints.mitcad-ui`.


#### 2D drafting > Drafting constraints > `drafting_add_constraint`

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
