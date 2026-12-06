{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "parameter_uses",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/parameter_uses.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/parameter_uses.json)

Where Used of a parameter

## Native reference text

Where Used of a parameter

| Query | Fields | Result |
|---|---|---|
| `parameter_uses` | `name` (the parameter), or without it `expression` (a field's value) and `own` (the field's own parameter), both optional | for `name`: `{name, kind, expression, uses}`; without it: `{parameters}`, the parameters the value refers to that the design has, each once in order of first appearance, `own` last when the design has it (none for neither, or for a value that does not parse) |

## Where Used of a parameter

GitHub mitcad/Mitcad#955: to see what a parameter controls before
changing it. The `parameter_uses` query lists every use of one parameter
in the design, read-only: a user parameter, a feature's or a dimension's
model parameter (automatic as `d4` or named), or a driven dimension's
reference parameter. It changes nothing: no undo step, no recompute.

```json
{"query": "parameter_uses", "name": "width"}
{"query": "parameter_uses", "expression": "width + gap", "own": "d4"}
```

An unknown name is refused (`unknown parameter w`); an unused parameter
has an empty `uses`. The application's **Where Used…** shows the answer
(app/COMMANDS.md, "Where Used of a parameter").

Code: `core/model/src/document/parameter_uses.rs` (`parameter_uses`,
`expression_parameter_names`), `core/model-api/src/parameter_uses.rs`.
Tests: `core/model-tests/api/src/parameter_uses_3112_tests.rs` (a direct
sketch dimension, an Extrude's distance through a formula, the formula
and a suppression condition as another use, an expression's parameters
to choose from, an unused and an unknown parameter, a dimension's model
parameter, and nothing changed; mitcad#3308: an Extrude's two sides as two
uses told apart, a use inside a component with its name).

## Parameters by model location

A reference is a `parameter_uses` use (above, "Where Used of a
parameter") without `direct` and `via`, every one being direct: `kind`
(`dimension`, `field`, `formula`, `other`), and as there `owner`,
`owner_type`, `component`, `field`, `slot`, `parameter`, `own`,
`expression`, `suppressed` and `text`; with `paths`, empty for a formula
and another use. A field's own parameter (`d4` of an Extrude's distance,
a driven dimension's measured value) has its own place as a reference
(`own` true), and the parameters its formula refers to have the same
place; a parameter held directly by a field has it too. A parameter
nothing refers to has no reference. The references: the dimensions and
fields in timeline order, then the other parameters' formulas, then the
other stored uses.
