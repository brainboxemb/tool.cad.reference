{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_parameter",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_parameter.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_parameter.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_parameter.json)

## Native command JSON Schema

Adds a named user parameter. Its reference: model\_reference \{"command": "add\_parameter"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_parameter" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its name: not a unit, function or constant (round, mm, pi) | minLength: ` 1 ` |
| ` comment ` | ` string ` | No | A comment | default: ` "" ` |
| ` expression ` | ` string ` | No | Instead of value: an expression |  |
| ` favorite ` | ` boolean ` | No | Another name of published |  |
| ` formula ` | ` string \| null ` | No | The default expression of a driven default; without value or expression it is the expression too |  |
| ` group ` | ` string ` | No | Its group: a path nested with / (Cabinet/Doors), made when it does not exist; empty for none | default: ` "" ` |
| ` help ` | ` string \| null ` | No | A sentence or two the form shows as the field's help |  |
| ` label ` | ` string \| null ` | No | The name the form shows; empty: the name with \_ as spaces |  |
| ` max ` | ` number \| string \| null ` | No | The greatest value (a value or an expression; null or "" removes it; model\_reference \{"section": "Parameter limits"\}) |  |
| ` min ` | ` number \| string \| null ` | No | The least value (a value or an expression; null or "" removes it; model\_reference \{"section": "Parameter limits"\}) |  |
| ` per_occurrence ` | ` boolean ` | No | Kept per occurrence of an inserted component of this design (a label's text): set with set\_occurrence\_parameters |  |
| ` published ` | ` boolean \| null ` | No | On the design's form (true or false); null or left out: as its group |  |
| ` step ` | ` number \| string \| null ` | No | The step between allowed values (a value or an expression; null or "" removes it; model\_reference \{"section": "Parameter limits"\}) |  |
| ` strict ` | ` boolean ` | No | Refuse values outside the limits instead of warning |  |
| ` type ` | ` string \| null ` | No | Its type: number, integer (a unitless whole number), boolean (1 or 0), choice (one of its values) or text; null or "": the type its unit and values give. A type that does not fit the unit or values is refused | enum: ` ["number", "integer", "boolean", "choice", "text", "", null] ` |
| ` unit ` | ` string ` | No | Its unit (mm, in, deg, ...); left out: from the value |  |
| ` value ` | ` number \| string ` | No | Its value: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` value_labels ` | ` object \| null ` | No | A label per allowed value, keyed by the value's expression as written in values (\{"'flat'": "Flat base"\}) |  |
| ` value_pictures ` | ` object \| null ` | No | A picture per allowed value: an image file beside the design (a relative path) or an icon name of the app, keyed by the value's expression as written in values (\{"'flat'": "Flat base"\}) |  |
| ` values ` | ` array \| null ` | No | The allowed values (expression texts or numbers); null or \[\] removes them |  |
| ` visible_when ` | ` string \| null ` | No | A condition (Holes, Width \> 100 mm): the field is shown only while it holds |  |
| ` widget ` | ` string \| null ` | No | The form's control: field, slider (needs min and max), checkbox (a boolean), dropdown or pictures (a choice); null or "": its type's default | enum: ` ["field", "slider", "checkbox", "dropdown", "pictures", "", null] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_parameter",
    "comment": "Width",
    "name": "w",
    "value": "40 mm"
  },
  {
    "cmd": "add_parameter",
    "expression": "w / 2",
    "name": "half"
  },
  {
    "cmd": "add_parameter",
    "expression": "1",
    "label": "Mounting holes",
    "name": "Holes",
    "published": true,
    "type": "boolean"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a named user parameter. Its reference: model_reference {\"command\": \"add_parameter\"}.",
  "examples": [
    {
      "cmd": "add_parameter",
      "comment": "Width",
      "name": "w",
      "value": "40 mm"
    },
    {
      "cmd": "add_parameter",
      "expression": "w / 2",
      "name": "half"
    },
    {
      "cmd": "add_parameter",
      "expression": "1",
      "label": "Mounting holes",
      "name": "Holes",
      "published": true,
      "type": "boolean"
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_parameter"
    },
    "comment": {
      "default": "",
      "description": "A comment",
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
      "description": "The default expression of a driven default; without value or expression it is the expression too",
      "type": [
        "string",
        "null"
      ]
    },
    "group": {
      "default": "",
      "description": "Its group: a path nested with / (Cabinet/Doors), made when it does not exist; empty for none",
      "type": "string"
    },
    "help": {
      "description": "A sentence or two the form shows as the field's help",
      "type": [
        "string",
        "null"
      ]
    },
    "label": {
      "description": "The name the form shows; empty: the name with _ as spaces",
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
      "description": "Its name: not a unit, function or constant (round, mm, pi)",
      "minLength": 1,
      "type": "string"
    },
    "per_occurrence": {
      "description": "Kept per occurrence of an inserted component of this design (a label's text): set with set_occurrence_parameters",
      "type": "boolean"
    },
    "published": {
      "description": "On the design's form (true or false); null or left out: as its group",
      "type": [
        "boolean",
        "null"
      ]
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
      "description": "Its unit (mm, in, deg, ...); left out: from the value",
      "type": "string"
    },
    "value": {
      "description": "Its value: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "value_labels": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "A label per allowed value, keyed by the value's expression as written in values ({\"'flat'\": \"Flat base\"})",
      "type": [
        "object",
        "null"
      ]
    },
    "value_pictures": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "A picture per allowed value: an image file beside the design (a relative path) or an icon name of the app, keyed by the value's expression as written in values ({\"'flat'\": \"Flat base\"})",
      "type": [
        "object",
        "null"
      ]
    },
    "values": {
      "description": "The allowed values (expression texts or numbers); null or [] removes them",
      "type": [
        "array",
        "null"
      ]
    },
    "visible_when": {
      "description": "A condition (Holes, Width > 100 mm): the field is shown only while it holds",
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
  "title": "add_parameter",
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
| `add_parameter` | `name`, `value` (number in mm, or an expression) or `expression`, `unit` (optional), `comment`, `min`, `max`, `step`, `strict` ([Parameter limits](parameters.md#parameter-limits)), `group` (a path nested with `/`, made when it does not exist; [Parameter groups](parameters.md#parameter-groups)), and the form fields of `set_parameter` but `reset` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)), one undo step | |

## Values

- `name = expression` in a slot (`"width = 40"`, `"width = d1 * 2"`)
  names the slot's parameter as it sets it, in the same command and undo
  step: the parameter the feature owns there (or the one the
  slot uses, when it already has that name) is renamed and takes the
  expression; without one, a new dimension parameter of that name is
  made. A name another parameter has, or an invalid name, rejects the
  command; for an invalid one the refusal says why (`Pattern Extent is not
  a parameter name: a name has no spaces, use letters, digits and _`, `mm
  is a unit, not a parameter name`), as in `add_parameter` and
  `rename_parameter`. A single `=` after a word is this form; expressions compare
  with `==`. Renames by any command keep configurations, bindings,
  explode views, the parameters that
  [saved Positions](assemblies.md#positions-of-an-assembly) set and the
  [comments](app-and-agents.md#comments) on a parameter in step.

### Values > Formulas in the style of spreadsheets

- Function names and `PI` are case-insensitive (`FLOOR`, `Floor`,
  `floor`; `pi`); parameter names, units and `E` are not. A parameter
  name that is a function or `PI` in any case (`Max`, `pi`, `Sum`) is
  reserved: `add_parameter` and `rename_parameter` refuse it, and a design
  file or an import with such a parameter renames it (`Max_1`, a load
  warning or an import report row) and rewrites the expressions,
  configuration rows and features that use it.

### Values > Refused expressions in words

A parameter command refused for its expression or a limit (`add_parameter`,
`set_parameter`: a syntax error, a name that is no parameter, a value of
another kind, a division by zero) says what is wrong and where in words,
without the parser's byte offset and without a `parameter X:` before it;
the model's own text, with the offset, is the agents' detail, in the
refusal's last line ([Errors: message, places and
detail](#errors-message-places-and-detail)):

```json
{"cmd": "add_parameter", "name": "cabinet_lenght", "expression": "table_lenght+sheet_thickness", "unit": "mm"}
```

is refused with

### Commands > Timeline and parameters

- `add_parameter` and `set_parameter` reject commands containing both
  `value` and `expression`. `set_parameter` also accepts only `unit`,
  `comment`, `favorite` or `group`; a unit-only edit keeps the existing
  expression, so `10 mm` in `cm` stays 10 mm. A unit of another kind
  (a length to an angle or to no unit) keeps the number instead:
  an expression that is one number in the old unit
  (`0.2 mm`, as the `parameters` query's `shown_expression` gives `0.2`)
  becomes that number bare, read in the new unit (`0.2` without a unit,
  0.2 deg), in the same undo step, and only when no other parameter's
  value changes with it (else refused: "gap cannot change to Number: rim
  would change from 0.12 cm to 0.3 cm"); any other expression stays and
  is refused when it does not fit the new unit.

## References within a command array

A plate w × h (60 × 40) with its bottom left corner at the origin, a top
side that sags 10 mm inwards (a clockwise arc of radius 50), fully
constrained, extruded by t, in one array; changing w or h afterwards
moves the corners they drive ([Point coordinates as
expressions](#point-coordinates-as-expressions)):

```json
[{"cmd": "add_parameter", "name": "w", "value": 60},
 {"cmd": "add_parameter", "name": "h", "value": 40},
 {"cmd": "add_parameter", "name": "t", "value": 5},
 {"cmd": "sketch.create", "as": "sk"},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l1",
  "start": ["0", "0"], "end": ["w", 0]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l2",
  "start": {"ref": "l1.end"}, "end": ["w", "h"]},
 {"cmd": "sketch.arc", "sketch": {"ref": "sk.uid"}, "as": "a1", "mode": "three_point",
  "start": {"ref": "l2.end"}, "through": [30, 30], "end": [0, "h"]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l3",
  "start": {"ref": "a1.end"}, "end": {"ref": "l1.start"}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "horizontal", "line": {"ref": "l1.made.0"}}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "vertical", "line": {"ref": "l3.made.0"}}},
 {"cmd": "sketch.add_dimension", "sketch": {"ref": "sk.uid"},
  "dimension": {"type": "radius", "curve": {"ref": "a1.made.0"}}},
 {"cmd": "add_feature", "as": "body",
  "def": {"type": "extrude", "profiles": [{"sketch": {"ref": "sk.uid"}, "point": [30, 10]}],
          "extent": {"type": "distance", "distance": "t"}, "operation": "new_body"}}]
```

The arc's `end` is written before `l3` exists, so `l3` starts at
`{"ref": "a1.end"}`, the point at (0, h), although the arc is stored from
there to (w, h); `l3` closes the outline on `{"ref": "l1.start"}`. The
dimension's result has `"status": {"dof": 0, …}`.

# Parameters, configurations and properties

The commands that add, change, rename and delete parameters and their
groups (`add_parameter`, `set_parameter`, `add_parameter_group`, …) and
the `parameters`, `parameter_groups`, `form` and `evaluate` queries are in
[Timeline and parameters](core.md#timeline-and-parameters) and
[Values](core.md#values); this file describes what their fields mean
(limits, allowed values, text parameters, groups) and the commands and
queries of tables, configurations, component options and properties.

### Parameters > Parameter limits

`add_parameter` and `set_parameter` take `min`, `max` and `step` as an
expression text or a number (in the parameter's unit), `null` or `""`
removing one in `set_parameter`, and `strict` as a boolean; fields left out
keep what the parameter has. `set_parameter` with limits and an
`expression` (or `value`, `unit`) changes them in one undo step (`Change
Limits of Width`), so that a new expression is checked against the new
limits; the same limits and expression again are no command. Edit Formula
sets a formula and its limits the same way, in one undo step.

### Parameters > Allowed values

- `add_parameter` and `set_parameter` take `values` as a list of
  expression texts or numbers (in the parameter's unit), or a column
  (`"Screws.Size"`); `null` or `[]` removes it in `set_parameter`. The
  `parameters` query's `limits` has `values` (as written, or null),
  `values_value` (evaluated: mm or rad for a number, the texts for a text)
  and `values_text` (`["300 mm", …]`). The design file stores `values`
  with the parameter; undo, copies and renames treat it as the other
  limits; the parameters CSV has a `values` column (the list as a JSON
  array of expression texts, `["300 mm","500 mm"]`; empty for none).

### Parameters > Text parameters

- **Commands.** `add_parameter` with a text expression and no `unit` makes
  a text parameter (`{"cmd": "add_parameter", "name": "Label",
  "expression": "'6qt'"}`), as does `"unit": "Text"`. `set_parameter` with
  `unit` `Text` makes a parameter a text one (its expression must give a
  text), and another unit a number again; a parameter a sketch text
  follows keeps its unit (`… Sketch1 uses it as a text`). A text
  parameter has no limits but `values`: `min`, `max` or `step` for one is
  refused ("a text parameter has no minimum, maximum or step").

### Parameters > Parameter groups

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

### Parameter commands and queries > Parameters as CSV

An import takes the rows as the `.f3d` import takes a design's
parameters (`core/import-replay/src/params.rs`):

- **Units.** The `unit` column's unit (`mm`, `in`, `deg`, `°`, `""` for
  unitless, any unit the [Values](core.md#values) take); one that does
  not parse refuses the row. Without a unit column a new parameter gets
  the unit of its expression's value, as `add_parameter` gives it.

### Configurations: options, rows and rules > Configurations and tables

**Option values from a column.** A parameter's `values` limit
([Allowed values](#allowed-values)) can be a table column instead of a
list: `"values": "Screws.Size"` in `add_parameter`, `set_parameter`, the
`parameters` query and the design file (which also reads the list of that
one entry, `["Screws.Size"]`; a column is a whole list, never mixed with
listed values).
