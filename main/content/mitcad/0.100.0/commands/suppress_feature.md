{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "suppress_feature",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/suppress_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/suppress_feature.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/suppress_feature.json)

## Native command JSON Schema

Suppresses a feature, takes the suppression away, or makes it follow a condition. With dependents, the result lists in suppressed the features whose suppression changed (uids in timeline order). Its reference: model\_reference \{"command": "suppress\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "suppress_feature" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` dependents ` | ` boolean ` | No | When suppressing: also suppress the active features that depend on it, in the same undo step; one whose suppression follows a condition is left to it. Not with suppressed false or expression | default: ` false ` |
| ` expression ` | ` string ` | No | Instead of suppressed: a condition the suppression follows (Holes == 'No'); "" removes it |  |
| ` suppressed ` | ` boolean ` | No | true suppresses, false takes the suppression away | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "suppress_feature",
    "uid": "F3"
  },
  {
    "cmd": "suppress_feature",
    "expression": "Holes == 'No'",
    "uid": "F3"
  },
  {
    "cmd": "suppress_feature",
    "dependents": true,
    "uid": "F2"
  },
  {
    "cmd": "suppress_feature",
    "suppressed": false,
    "uid": "F3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Suppresses a feature, takes the suppression away, or makes it follow a condition. With dependents, the result lists in suppressed the features whose suppression changed (uids in timeline order). Its reference: model_reference {\"command\": \"suppress_feature\"}.",
  "examples": [
    {
      "cmd": "suppress_feature",
      "uid": "F3"
    },
    {
      "cmd": "suppress_feature",
      "expression": "Holes == 'No'",
      "uid": "F3"
    },
    {
      "cmd": "suppress_feature",
      "dependents": true,
      "uid": "F2"
    },
    {
      "cmd": "suppress_feature",
      "suppressed": false,
      "uid": "F3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "suppress_feature"
    },
    "dependents": {
      "default": false,
      "description": "When suppressing: also suppress the active features that depend on it, in the same undo step; one whose suppression follows a condition is left to it. Not with suppressed false or expression",
      "type": "boolean"
    },
    "expression": {
      "description": "Instead of suppressed: a condition the suppression follows (Holes == 'No'); \"\" removes it",
      "type": "string"
    },
    "suppressed": {
      "default": true,
      "description": "true suppresses, false takes the suppression away",
      "type": "boolean"
    },
    "uid": {
      "description": "The feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "suppress_feature",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `suppress_feature` | `uid`, `suppressed` (default true), or `expression` (a condition: suppressed while it holds, `Holes == 'No'`; [Bindings](#bindings-values-from-expressions)); `dependents` (default false: with `suppressed: true`, the active features that use it too, [Suppressing with the dependents](#suppressing-with-the-dependents)) | with `dependents` `suppressed`: the uids whose suppression changed, in timeline order; undo step `Suppress Extrude2`, `Unsuppress Extrude2`, with an expression `Suppress Extrude2 When` (an empty one: `Clear Suppress When of Extrude2`) |

## Bindings: values from expressions

A feature's suppression follows a condition the same way:
`suppress_feature` with `expression` ([Timeline and
parameters](#timeline-and-parameters)), undo step `Suppress Extrude2 When`.
The features of a linked design take one too, its base feature among them,
as they are suppressed by hand: the condition is this design's and stays
through Update Link. Those of the assembly around a design edited in place
are refused.

```json
{"cmd": "suppress_feature", "uid": "F3", "expression": "Holes == 'No'"}
{"cmd": "set_body_visible", "uid": "F2.b0", "expression": "Lid == 'Yes'"}
{"cmd": "set_occurrence_visible", "occurrence": "O1", "expression": "w > 40 mm"}
```

- **Values follow.** Every command settles the bound values after its
  edit, in the same undo step: changing `Color` in Change Parameters, a
  configuration row, a CSV import or undo all switch the look. The value
  is stored next to the expression, so readers that ignore bindings (the
  exports, older versions) see the value as if it were set by hand.
  - A changed suppression recomputes from that feature on, as
    `suppress_feature` does; the features before it keep their results.
  - Appearance, material and visibility recompute nothing.
  - A material that follows an expression gives the body the new
    material's appearance by the rule of [Materials](app-and-agents.md#materials): unless
    the body's appearance was set by hand or follows an expression of its
    own.

## Commands

A command that brings a warning to a feature that was there before it
says so in its result: `"warnings"` lists each warning such
a feature has now and did not have before the command, as
`"<feature's name>: <warning>"` in timeline order, the text the `feature`
query gives (with the names, for agents), and `"warning_messages"` says
the same in plain words. So `set_parameter`, `suppress_feature`,
`set_marker`, `undo` and the others tell, for example, that a driven
dimension split an extruded profile and the extrude kept its region as
the pieces (`"Extrude1: region r{…} found as r{…} + r{…} after a change in
Sketch1"`), without a look at the timeline; a warning that stays as it
was is not repeated, and one that goes brings nothing. In `add_feature`
and `edit_feature` they come after the feature's own warnings (which are
without its name; no `"warning_messages"` there); in a sketch command
after its own, in both lists. A feature the command added is left out
(`add_feature` gives its own, an import reports its items). A command
whose `"warnings"` say something else (an export's, a count) keeps them
as they are. In every case each is also a warning among the result's
`"notices"`, with the feature's uid as its `target` and its places.
Tests: `core.model.sketch-refs` (`profile_selection_tests.rs`), `cli.mcp`
(`mcp-test.py`, with `"timeline": "none"`).

#### Commands > Timeline and parameters > Suppressing with the dependents

- A dependent whose suppression follows a condition (`expression`) is
  left to its condition; the feature's own condition is removed, as
  `suppress_feature` without `dependents` removes it.

## Failed features in command results

- `edited`: the command added the feature or edited it: its definition,
  suppression or component changed, or it is the `uid` of
  `edit_feature`, `suppress_feature` or `reorder_feature` or the `sketch`
  of a sketch command (an edit of a dimension's value changes no
  definition);
