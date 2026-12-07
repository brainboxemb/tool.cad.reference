{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "set_parameter",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/set_parameter.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/set_parameter.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/set_parameter.json)

## Native command JSON Schema

Changes a parameter, all its fields in one undo step. Result: changed (the parameters whose values changed). Its reference: model\_reference \{"command": "set\_parameter"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_parameter" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The parameter | minLength: ` 1 ` |
| ` comment ` | ` string ` | No | Its comment |  |
| ` expression ` | ` string ` | No | Instead of value: an expression |  |
| ` favorite ` | ` boolean ` | No | Another name of published |  |
| ` formula ` | ` string \| null ` | No | The default expression of a driven default; without value or expression it becomes the expression; null or "" removes it |  |
| ` group ` | ` string ` | No | A user parameter's group: a path nested with / (Cabinet/Doors), made when it does not exist; "" takes it out of its group |  |
| ` help ` | ` string \| null ` | No | A sentence or two the form shows as the field's help; null or "" clears it |  |
| ` label ` | ` string \| null ` | No | The name the form shows; null or "": the name with \_ as spaces |  |
| ` max ` | ` number \| string \| null ` | No | The greatest value (a value or an expression; null or "" removes it; model\_reference \{"section": "Parameter limits"\}) |  |
| ` min ` | ` number \| string \| null ` | No | The least value (a value or an expression; null or "" removes it; model\_reference \{"section": "Parameter limits"\}) |  |
| ` per_occurrence ` | ` boolean ` | No | A user parameter kept per occurrence of an inserted component of this design (a label's text): each occurrence may have its own value, set with set\_occurrence\_parameters |  |
| ` published ` | ` boolean \| null ` | No | A user parameter on the design's form (true or false), or null to follow its group |  |
| ` reset ` | ` boolean ` | No | Puts the formula back as the expression | default: ` false ` |
| ` step ` | ` number \| string \| null ` | No | The step between allowed values (a value or an expression; null or "" removes it; model\_reference \{"section": "Parameter limits"\}) |  |
| ` strict ` | ` boolean ` | No | Refuse values outside the limits instead of warning |  |
| ` type ` | ` string \| null ` | No | Its type: number, integer (a unitless whole number), boolean (1 or 0), choice (one of its values) or text; null or "": the type its unit and values give. A type that does not fit the unit or values is refused | enum: ` ["number", "integer", "boolean", "choice", "text", "", null] ` |
| ` unit ` | ` string ` | No | Its unit |  |
| ` value ` | ` number \| string \| boolean ` | No | Its new value, written in the parameter's unit: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2"); a boolean's true or false is written 1 or 0 |  |
| ` value_labels ` | ` object \| null ` | No | A label per allowed value; null clears them, keyed by the value's expression as written in values (\{"'flat'": "Flat base"\}) |  |
| ` value_pictures ` | ` object \| null ` | No | A picture per allowed value (an image file beside the design, or an icon name of the app); null clears them, keyed by the value's expression as written in values (\{"'flat'": "Flat base"\}) |  |
| ` values ` | ` array \| null ` | No | The allowed values; null or \[\] removes them |  |
| ` visible_when ` | ` string \| null ` | No | A condition (Holes, Width \> 100 mm): the field is shown only while it holds; null or "" removes it |  |
| ` widget ` | ` string \| null ` | No | The form's control: field, slider (needs min and max), checkbox (a boolean), dropdown or pictures (a choice); null or "": its type's default | enum: ` ["field", "slider", "checkbox", "dropdown", "pictures", "", null] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_parameter",
    "name": "w",
    "value": 50
  },
  {
    "cmd": "set_parameter",
    "expression": "2 * h",
    "name": "w"
  },
  {
    "cmd": "set_parameter",
    "group": "Cabinet",
    "name": "w"
  },
  {
    "cmd": "set_parameter",
    "help": "The bracket's width",
    "label": "Width",
    "name": "w",
    "published": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a parameter, all its fields in one undo step. Result: changed (the parameters whose values changed). Its reference: model_reference {\"command\": \"set_parameter\"}.",
  "examples": [
    {
      "cmd": "set_parameter",
      "name": "w",
      "value": 50
    },
    {
      "cmd": "set_parameter",
      "expression": "2 * h",
      "name": "w"
    },
    {
      "cmd": "set_parameter",
      "group": "Cabinet",
      "name": "w"
    },
    {
      "cmd": "set_parameter",
      "help": "The bracket's width",
      "label": "Width",
      "name": "w",
      "published": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_parameter"
    },
    "comment": {
      "description": "Its comment",
      "type": "string"
    },
    "expression": {
      "description": "Instead of value: an expression",
      "type": "string"
    },
    "favorite": {
      "description": "Another name of published",
      "type": "boolean"
    },
    "formula": {
      "description": "The default expression of a driven default; without value or expression it becomes the expression; null or \"\" removes it",
      "type": [
        "string",
        "null"
      ]
    },
    "group": {
      "description": "A user parameter's group: a path nested with / (Cabinet/Doors), made when it does not exist; \"\" takes it out of its group",
      "type": "string"
    },
    "help": {
      "description": "A sentence or two the form shows as the field's help; null or \"\" clears it",
      "type": [
        "string",
        "null"
      ]
    },
    "label": {
      "description": "The name the form shows; null or \"\": the name with _ as spaces",
      "type": [
        "string",
        "null"
      ]
    },
    "max": {
      "description": "The greatest value (a value or an expression; null or \"\" removes it; model_reference {\"section\": \"Parameter limits\"})",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "min": {
      "description": "The least value (a value or an expression; null or \"\" removes it; model_reference {\"section\": \"Parameter limits\"})",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "name": {
      "description": "The parameter",
      "minLength": 1,
      "type": "string"
    },
    "per_occurrence": {
      "description": "A user parameter kept per occurrence of an inserted component of this design (a label's text): each occurrence may have its own value, set with set_occurrence_parameters",
      "type": "boolean"
    },
    "published": {
      "description": "A user parameter on the design's form (true or false), or null to follow its group",
      "type": [
        "boolean",
        "null"
      ]
    },
    "reset": {
      "default": false,
      "description": "Puts the formula back as the expression",
      "type": "boolean"
    },
    "step": {
      "description": "The step between allowed values (a value or an expression; null or \"\" removes it; model_reference {\"section\": \"Parameter limits\"})",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "strict": {
      "description": "Refuse values outside the limits instead of warning",
      "type": "boolean"
    },
    "type": {
      "description": "Its type: number, integer (a unitless whole number), boolean (1 or 0), choice (one of its values) or text; null or \"\": the type its unit and values give. A type that does not fit the unit or values is refused",
      "enum": [
        "number",
        "integer",
        "boolean",
        "choice",
        "text",
        "",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "unit": {
      "description": "Its unit",
      "type": "string"
    },
    "value": {
      "description": "Its new value, written in the parameter's unit: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\"); a boolean's true or false is written 1 or 0",
      "type": [
        "number",
        "string",
        "boolean"
      ]
    },
    "value_labels": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "A label per allowed value; null clears them, keyed by the value's expression as written in values ({\"'flat'\": \"Flat base\"})",
      "type": [
        "object",
        "null"
      ]
    },
    "value_pictures": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "A picture per allowed value (an image file beside the design, or an icon name of the app); null clears them, keyed by the value's expression as written in values ({\"'flat'\": \"Flat base\"})",
      "type": [
        "object",
        "null"
      ]
    },
    "values": {
      "description": "The allowed values; null or [] removes them",
      "type": [
        "array",
        "null"
      ]
    },
    "visible_when": {
      "description": "A condition (Holes, Width > 100 mm): the field is shown only while it holds; null or \"\" removes it",
      "type": [
        "string",
        "null"
      ]
    },
    "widget": {
      "description": "The form's control: field, slider (needs min and max), checkbox (a boolean), dropdown or pictures (a choice); null or \"\": its type's default",
      "enum": [
        "field",
        "slider",
        "checkbox",
        "dropdown",
        "pictures",
        "",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "set_parameter",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `set_parameter` | `name`, and any of: `value` (number in mm or rad, written in the parameter's unit, or an expression; `true`/`false` for a boolean) or `expression`, `unit`, `comment`, `favorite`, `min`, `max`, `step`, `strict` ([Parameter limits](commands-2.md#parameter-limits)), `group` (a user parameter's; `""` takes it out of its group, [Parameter groups](#parameter-groups-mitcad2180)), `type`, `published`, `label`, `help`, `widget`, `value_labels`, `value_pictures`, `visible_when`, `formula`, `reset` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)); one undo step | `changed`: parameters whose values changed, the text parameters whose texts changed among them, whether `value` or `expression` was given |

## Values

- **A sketch dimension's value that uses the dimension's own parameter**
  (mitcad#1535), by its name or through other parameters
  (`BuckleDiameter * 2` in the dimension of `BuckleDiameter`), keeps
  that parameter, with its name, expression and value, as a user
  parameter, and the dimension takes the value as a new parameter of its
  own (the next free `d<n>`; `Slot = BuckleDiameter * 2` names it `Slot`),
  in the same `sketch.set_dimension` and undo step. Every expression,
  configuration and comment that names the parameter keeps it. The bare
  name (`BuckleDiameter`) only moves the parameter to the user parameters
  and makes the dimension use it, at the same value. The result's
  `user_parameters` lists what moved (`name`, `dimension`, and the
  `parameter` the dimension uses now) and its `notes` say it
  (`BuckleDiameter is now a user parameter (5 mm); dimension k3 is d7 =
  BuckleDiameter * 2`), and its `note_messages` in plain words for a
  person (`…; the dimension is d7 = BuckleDiameter * 2`, mitcad#1612: a
  sketch command's `warnings` and `notes` are the agents', with ids, and
  `warning_messages` and `note_messages` beside them what the application
  shows). A parameter that another dimension of the sketch
  uses as well stays the sketch's: the dimension only gets a parameter of
  its own. `BuckleDiameter = BuckleDiameter * 2` (the own name on the
  left) names and sets the own parameter as before, so it is refused as a
  circular reference, as any parameter's own name in its own expression
  is (`set_parameter`). A 3D sketch's dimensions follow the same rule in
  `sketch3d.set_dimension`, with the same result fields (mitcad#1550).

- A driven sketch dimension has a read-only **reference parameter**
  (mitcad#231): the next free `d<n>`, commented `Sketch1 length (driven)`,
  kind `reference` in the `parameters` query, owned by the sketch. Its
  value is what the dimension measures, set each time the sketch solves;
  its expression is that value as a number. It can be renamed and used in
  expressions; `set_parameter` with a value, an expression or a unit is
  refused. `sketch.set_dimension` on the dimension makes it driving, and
  the reference becomes its model parameter under the same name;
  `sketch.set_driven` makes a driving dimension's own parameter its
  reference, keeping the name.

## Commands

A command that brings a warning to a feature that was there before it
says so in its result (mitcad#1729): `"warnings"` lists each warning such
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

### Commands > Timeline and parameters

- `add_parameter` and `set_parameter` reject commands containing both
  `value` and `expression`. `set_parameter` also accepts only `unit`,
  `comment`, `favorite` or `group`; a unit-only edit keeps the existing
  expression, so `10 mm` in `cm` is still 10 mm. A unit of another kind
  (a length to an angle or to no unit) keeps the number instead
  (mitcad#3183): an expression that is one number in the old unit
  (`0.2 mm`, as the `parameters` query's `shown_expression` gives `0.2`)
  becomes that number bare, read in the new unit (`0.2` without a unit,
  0.2 deg), in the same undo step, and only when no other parameter's
  value changes with it (else refused: "gap cannot change to Number: rim
  would change from 0.12 cm to 0.3 cm"); any other expression stays and
  is refused when it does not fit the new unit.

## Parameter groups

- **A parameter is in at most one group.** `add_parameter` takes `group`
  (in the same undo step; the group is made when it does not exist), and
  `set_parameter`'s `group` moves a parameter (`""` takes it out of its
  group). `set_parameter_group` moves several in one undo step
  (`{"cmd": "set_parameter_group", "names": ["width", "depth"], "group":
  "Cabinet"}`, `Move 2 Parameters to Group Cabinet`). Only user
  parameters have groups: a dimension's or a feature's parameter is
  refused (`d1 is not a user parameter: only user parameters go in
  groups`). A parameter that is deleted, or that a feature adopts, leaves
  its group; a renamed one keeps it.

## Refused expressions in words

A parameter command refused for its expression or a limit (`add_parameter`,
`set_parameter`: a syntax error, a name that is no parameter, a value of
another kind, a division by zero) says what is wrong and where in words,
without the parser's byte offset and without a `parameter X:` before it;
the model's own text, with the offset, is the agents' detail, in the
refusal's last line ([Errors: message, places and
detail](commands-2.md#errors-message-places-and-detail)):

```json
{"cmd": "add_parameter", "name": "cabinet_lenght", "expression": "table_lenght+sheet_thickness", "unit": "mm"}
```

## Parameters in drawings' texts

Code: `core/model/src/drawing/parameter_text.rs` (`fill_references`,
`references`, `rename_references`, `Drawing::rename_parameter`, called
from `Document::apply_inner` with the configurations' renames),
`DrawingTemplatesOps::parameter_text`, `with_parameters` and
`missing_title_parameters` and the title block's `param:` names
(`core/model-api/src/drawing_templates.rs`), the notes and texts laid out
with their values in `annotate_sheet` (`drawing_annotations.rs`) and the
title block's warning in `draw_sheet` (`drawings.rs`). Tests:
`core.model.drawing` (`core/model-tests/drawing/src/parameter_reference_tests.rs`):
a text note, a leader note, a text in a view and a title block field show
a number with its unit, an angle in degrees and a text parameter, follow
`set_parameter` on the sheet and in the PDF, SVG, DXF and DWG files and a
rename; two drawings follow their own parameters and keep them through
saving and opening; a template saved with references opens in a design
that lacks one, shows it as written with the warning and can be edited;
and the reading rules in `parameter_text.rs`'s own tests.

## Casework

A cabinet, a box or a drawer of wooden panels joined by Wood Joints, in
one command and one undo step (mitcad#2604, step 3;
`core/model-api/src/casework.rs`; the application's Casework in the Build
tab's Profile group). The panels are ordinary features and bodies, so
everything else edits them as any other: each panel is a Box feature (a
new body named after the part), and the joints between them are
[Wood Joint](#wood-joint) features, which grow a panel into the other
part and cut the other part. The sizes are parameters of the casework's
own, in a parameter group (`Cabinet1`, `Box1`, `Drawer1`, the first base
whose parameters are free), and every panel's place and size and every
joint's depth are expressions of them: `set_parameter` of one (a wider
cabinet, thicker panels) moves and sizes the panels and their joints
again.

### Configurations: options, rows and rules > The table

`configurations` in the design file and in `set_configurations`:

- **The row of a combination.** The row whose option values the
  parameters have (all its values in a table without options) is the
  combination's row; it gives the designation, the part
  number and the supplier URL. Any other combination of an open table
  takes the library's designation pattern with the option values in
  braces (`ISO 4762 M{Size}x{Length}`: a text option's text, a number
  option's number in its unit without the unit, `16`), as BUILD writes
  `{L}`. A closed table refuses a combination that is no row, and a
  command that chooses its options (`configure`, `set_parameter` of an
  option, the cascade) also sets the row's other `parameters`, except
  those the command sets itself.

### Configurations: options, rows and rules > Allowed values

- `add_parameter` and `set_parameter` take `values` as a list of
  expression texts or numbers (in the parameter's unit); `null` or `[]`
  removes it in `set_parameter`. The `parameters` query's `limits` has
  `values` (as written, or null), `values_value` (evaluated: mm or rad for
  a number, the texts for a text) and `values_text` (`["300 mm", …]`).
  The design file stores `values` with the parameter; undo, copies and
  renames treat it as the other limits; the parameters CSV has a `values`
  column (the list as a JSON array of expression texts, `["300
  mm","500 mm"]`; empty for none).

### Configurations: options, rows and rules > The cascade

After every change of parameters (`set_parameter`, `apply_configuration`,
`configure`, the parameters CSV import, `set_configurations`, and so MCP
and the CLI, which send those commands), the model goes through the
options in order:

1. An option keeps its value when it is allowed.

2. Otherwise it **moves**: a number with a range to the nearest allowed
   value by the step rule of [Parameter limits](#parameter-limits); a list
   to the nearest listed value (a number), else to the default row's value
   when it is allowed, else to the first allowed value; a single allowed
   value is chosen by itself.

3. An option the change itself set, an option before the first of those
   (only the later options move; all may when the change set no option),
   and a driven option, is never moved.

`set_parameter`, `apply_configuration` and `import_parameters_csv` add
`moves` to their answers (left out when empty for the first and the
last). Rust: `Document::configuration_moves()` gives the moves of the
last command.

### Configurations: options, rows and rules > Commands and queries

A **value** in `configure` and in the `configure` query is a text
option's text (`"Black"`), or for a number option a number in mm or rad
(as `set_parameter`'s `value`) or a constant expression (`"800 mm"`);
`configure` writes the constant (`'Black'`, `800 mm`). An expression with
parameter references, a driven option and a parameter that is no option
are refused.

Tests: `core/model-tests/api/src/configurations_tests.rs` (`values` on
numbers and texts with save, load, undo, renames and the CSV; the
`configure` query on list, range and driven options; `configure`; open
and closed tables; an old table opened and written new; the design
note's rules and moves, opposite rules, an empty intersection, refusals
of `set_parameter`, driven options and the CSV, renames and deletes,
Check Rules), `expr::limits::tests` (snapping to the allowed values),
`library::tests` (the designation of a combination that is no row),
`core/model-tests/links/src/library_tests.rs` (old tables through
`set_configurations` and library parts).

## Options of inserted components

- **The source's rules hold.** A **bound** value (its expression names
  this design's parameters, or it is one) is never moved; a **constant**
  is. The cascade runs when the options are set (insert,
  `set_component_parameters`, `update_library_parts`, `update_links`):
  the constants it moves are written into the part and listed in `moves`
  (`option`, `from`, `to`, `from_expression`, `to_expression`, `rule`,
  `text`: `Length 1500 mm → 1000 mm: Black is short`). When a bound value
  breaks a rule, the part fails with the rule (`the rule Black is short:
  …`): the component has the error status of a failed feature, the answers
  give it as `refused` (`rule`, `message`, `text`), and the design's own
  change (`set_parameter` of the bound parameter) goes through. A constant
  that a later change of a bound value no longer allows is moved in the
  evaluation, with a warning on the part.

## Configurations and tables

**Option values from a column.** A parameter's `values` limit
([Allowed values](#allowed-values)) can be a table column instead of a
list: `"values": "Screws.Size"` in `add_parameter`, `set_parameter`, the
`parameters` query and the design file (which also reads the list of that
one entry, `["Screws.Size"]`; a column is a whole list, never mixed with
listed values).

## Parameter limits

`add_parameter` and `set_parameter` take `min`, `max` and `step` as an
expression text or a number (in the parameter's unit), `null` or `""`
removing one in `set_parameter`, and `strict` as a boolean; fields left out
keep what the parameter has. `set_parameter` with limits and an
`expression` (or `value`, `unit`) changes them in one undo step (`Change
Limits of Width`), so that a new expression is checked against the new
limits; the same limits and expression again are no command.

## Text parameters

- **Commands.** `add_parameter` with a text expression and no `unit` makes
  a text parameter (`{"cmd": "add_parameter", "name": "Label",
  "expression": "'6qt'"}`), as does `"unit": "Text"`. `set_parameter` with
  `unit` `Text` makes a parameter a text one (its expression must give a
  text), and another unit a number again; a parameter a sketch text
  follows keeps its unit (`… Sketch1 uses it as a text`). A text
  parameter has no limits: `min`, `max` or `step` for one is refused ("a
  text parameter has no minimum, maximum or step").

## Formula assistance

The editor's templates are ordinary expression text. Limits continue to use
`set_parameter` with `min`, `max`, `step` and `strict`; setting a formula and its
limits together remains one undoable parameter command.

## A parameter's range tried on a copy

The `parameter_range` query (mitcad#1730) evaluates the design at values
of one parameter, by default its min and its max ([Parameter
limits](commands-2.md#parameter-limits)), without changing the document: each value
is set with `set_parameter` on a copy of the document that recomputes
from its cached results, and the answer compares the design there with
the design at the current value. The document, its undo history, its
results and its revision stay as they were. One parameter at a time.

| Query | Fields | Result |
|---|---|---|
| `parameter_range` | `parameter` (name); optional `values` (1 to 50 numbers in mm, radians or plain numbers, as `set_parameter`'s `value`) or `steps` (2 to 50 values evenly from its min to its max, both included; 2 when neither is given), `time_limit_s` (1 to 600 seconds for all values together, default 30) | `parameter`; `current` (`value`, `text`, `body_count`, `bodies`, `failed_features`, `feature_warnings`); `values`, one per value: `value`, `text`, then `changed`, `body_count`, `body_count_change`, `bodies` (`uid`, `name`, `volume`, `bbox` {`min`, `max`}, and `volume_change` and `bbox_change` {`min`, `max`} against the same body now, or `new`; `changed`), `removed_bodies` (`uid`, `name`), `failed_features` (`feature`, `name`, `error`, `new` when it does not fail now), `new_warnings` (`feature`, `name`, `warning` as the feature gives it, `message` as a person reads it), `applied`, `applied_text` and `limited` when the limits held the parameter at another value; or `error` when `set_parameter` refused the value; or `timed_out`; `timing_ms` each; `timed_out`, `timing_ms` and `time_limit_s` of the whole query; changes nothing |

- A value is set as `set_parameter`'s `value` sets it: limits that are
  not strict hold it at the min, the max or the step (`applied`,
  `limited`), a strict limit refuses it (`error`), and the
  configurations' rules follow it.

## BUILD: a part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- **When:** every command whose step changes what a part's designation is
  made of: a typed length (`build_edit`'s `length`, Derived Component's
  Length, Press Pull's Edit Instead on its free end), a bound length that
  follows its face (the face's part edited), an along-edge member's edge or
  offsets (or the face it lies on moving), a length formula's parameters
  (`set_parameter`), a row or the options (`build_edit`'s `config`,
  `parameters`). The part takes the new designation, made unique among the
  components (when two parts trade designations in one step, each takes
  the plain name the other leaves).
