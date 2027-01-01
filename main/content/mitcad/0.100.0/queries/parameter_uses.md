{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "parameter_uses",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/parameter_uses.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/parameter_uses.json)

Parameter commands and queries \> Where Used of a parameter

## Native reference text

Parameter commands and queries > Where Used of a parameter

| Query | Fields | Result |
|---|---|---|
| `parameter_uses` | `name` (the parameter), or without it `expression` (a field's value) and `own` (the field's own parameter), both optional | for `name`: `{name, kind, expression, uses}`; without it: `{parameters}`, the parameters the value refers to that the design has, each once in order of first appearance, `own` last when the design has it (none for neither, or for a value that does not parse). Read-only: no undo step, no recompute |

### Parameter commands and queries > Where Used of a parameter

```json
{"query": "parameter_uses", "name": "width"}
{"query": "parameter_uses", "expression": "width + gap", "own": "d4"}
```

An unknown name is refused (`unknown parameter w`); an unused parameter
has an empty `uses`. The application's **Where Used…** shows the answer
(app/COMMANDS.md, "Where Used of a parameter").

Code: `core/model-commands/src/document/parameter_uses.rs` (`parameter_uses`,
`expression_parameter_names`), `core/model-api/src/parameter_uses.rs`.
Tests: `core/model-tests/api/src/parameter_uses_3112_tests.rs` (a direct
sketch dimension, an Extrude's distance through a formula, the formula
and a suppression condition as another use, an expression's parameters
to choose from, an unused and an unknown parameter, a dimension's model
parameter, and nothing changed; an Extrude's two sides as two uses told
apart, a use inside a component with its name) and
`core/model-tests/links/src/parameter_readers_6697_tests.rs` (the formulas
of names, Equation Curves and a linked design's option).

### Parameter commands and queries > Parameters by model location

A reference is a `parameter_uses` use ([Where Used of a
parameter](#where-used-of-a-parameter)) without `direct` and `via`, every
one being direct: `kind` (`dimension`, `field`, `formula`, `other`), and
as there `owner`, `owner_type`, `component`, `field`, `slot`, `parameter`,
`own`, `expression`, `suppressed` and `text`; with `paths`, empty for a
formula and another use. A field's own parameter (`d4` of an Extrude's
distance, a driven dimension's measured value) has its own place as a
reference (`own` true), and the parameters its formula refers to have the
same place; a parameter held directly by a field has it too. A parameter
nothing refers to has no reference. The references: the dimensions and
fields in timeline order, then the other parameters' formulas, then the
other stored uses.

### Exploded views > Explode views and edits of the design

- **Parameters.** A step's distance and angle follow a renamed parameter
  they name (`rename_parameter` and every other command that renames
  one), in the rename's undo step. `delete_parameter` refuses a parameter
  a step uses, naming the view (`parameter gap is used by the explode
  view Explode1`), and the `parameter_uses` query lists it; a feature's
  own parameter a step uses stays as a user parameter when the feature is
  deleted.

### Cut sheets > A cut sheet's lengths

`width`, `height`, `kerf`, `gap` and `edge` are numbers of mm or
expressions of the design's parameters (`"stock"`, `"tool + 2 mm"`), kept as
given and worked out whenever they are used. They are listed by
[`parameter_uses`](parameters.md#where-used-of-a-parameter) as `the cut sheet CutSheet1`, follow a
parameter's change and its new name, and refuse to have it deleted
(`parameter stock is used by the cut sheet CutSheet1`), as the values of
CAM do.

### Nest Parts > A nest's lengths

`spacing`, `edge`, `thickness` and a stock's `width` and `height` are numbers
of mm or expressions of the design's parameters, as a [cut sheet's
lengths](#a-cut-sheets-lengths) are: listed by `parameter_uses` as `the nest
Nest 1`, following a parameter's change and its new name, refusing to have it
deleted. A `thickness` left out is the parts' own whenever they are nested.
