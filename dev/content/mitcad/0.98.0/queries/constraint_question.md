{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "constraint_question",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/constraint_question.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/constraint_question.json)

Asking before moving components off assembly constraints

## Native reference text

Asking before moving components off assembly constraints

| Query | Fields | Result |
|---|---|---|
| `constraint_question` | none | `ask`; `breaks`, the rows the last command (when it was refused for them) would have moved off, in timeline order of the sets: `set`, `set_name`, `component` and `component_name` (the set's), `row` (from 1), `type` (the row's stored key, as `insert_axis`), `by` and `by_name` (the feature that moves it off, the change's new one too), `occurrences` (the moved occurrences' names from the set's component) and `paths` (their uids, `O2/O5`); `message` while there are any |

## Asking before moving components off assembly constraints

```json
{"cmd": "set_constraint_questions", "ask": true}
{"cmd": "add_feature", "component": "Frame",
 "def": {"type": "move_occurrence", "occurrences": ["O3"],
         "transform": {"type": "translate_xyz", "x": 145, "y": -200, "z": 0}}}
{"query": "constraint_question"}
→ {"ask": true, "message": "This change moves components off 2 rows of assembly constraints that hold now.",
   "breaks": [{"set": "F4", "set_name": "Constraint1", "row": 1, "type": "align",
               "component": "C1", "component_name": "Frame", "by": "F6", "by_name": "Move2",
               "occurrences": ["Second:1"], "paths": ["O3"]}, …]}
{"cmd": "break_constraints", "command": {"cmd": "add_feature", "component": "Frame", "def": {…}}}
→ {"uid": "F6", "name": "Move2", …}
```

The application tells the document to ask (app/COMMANDS.md, "Asking before
moving components off assembly constraints") and shows the question;
Continue sends `break_constraints`.
