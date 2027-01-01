{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/parameters.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/parameters.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `parameters` | | `name`, `expression`, `unit` (`""` for unitless), `value` (mm or rad), `text` (the value in its unit, `"12.5 mm"`), `number_text` (the same without the unit, `"12.5"`; a text parameter's text), `shown_expression` (the expression as the parameters table shows it: the number alone when the expression is one literal in the parameter's own unit, `"10"` for `10 mm` in a millimeter parameter, else the expression as written), `comment`, `kind` (`user`, `model`, `reference`: a driven dimension's, read-only, `linked`: a linked skeleton's, read-only), `owner` (the feature of a model or reference parameter), `dependencies` (names its expression and its limits use), `favorite` and `published`, `type`, and when set `published_own`, `type_set`, the form fields, `overridden` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)), `group` (a user parameter's group, only when it is in one; [Parameter groups](parameters.md#parameter-groups)); for a user parameter something uses `used_by` (what keeps `delete_parameter` from deleting it, in words: features, bindings, CAM setups and operations, `a sketch dimension of the drawing <name>` and `a dimensional constraint of the drawing <name>` (of a component's drawing with ` in <component>`), `the rule <name>`, `the configurations`, and the parameters whose expressions use it, a feature's as `d1 of the feature Extrude1`); with limits also `limits`, `unclamped`, `unclamped_text`, `unclamped_number_text` (without the unit), `limited`, `limit_message`, `limit_references`, and `intrinsic` for a feature's own limits ([Parameter limits](parameters.md#parameter-limits)); for a driven dimension of a linked projection of a linked design's circle or arc `source_parameter` and `source_component` (the parameter that drives that curve there and the linked component's name; [Linked parameter of a driven dimension](linked-designs.md#linked-parameter-of-a-driven-dimension)); for a `linked` one `source_parameter`, `source_component` and `source_gone`, and `group` under the component's name ([A linked skeleton's parameters](linked-designs.md#a-linked-skeletons-parameters)) |

## Values

- Decimal point or comma: `"1,5 mm"` is `"1.5 mm"`. A comma directly
  between two digits is a decimal comma (also `,5` and `5,`); any other
  comma separates function arguments (`max(a, b)`, `max(1, 5)`), and `;`
  always does. `max(1,5)` is therefore `max(1.5)`, and its error says to
  write `max(1; 5)`. No thousands separators: `1,000` is 1 and `1 000` an
  error. Parameters keep their expressions with decimal points, in the
  design file and in the `parameters` query.

- A driven sketch dimension has a read-only **reference parameter**:
  the next free `d<n>`, commented `Sketch1 length (driven)`,
  kind `reference` in the `parameters` query, owned by the sketch. Its
  value is what the dimension measures, set each time the sketch solves;
  its expression is that value as a number. It can be renamed and used in
  expressions; `set_parameter` with a value, an expression or a unit is
  refused. `sketch.set_dimension` on the dimension makes it driving, and
  the reference becomes its model parameter under the same name;
  `sketch.set_driven` makes a driving dimension's own parameter its
  reference, keeping the name.

### Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `add_feature` | `def`, `name` (optional), `component` (optional: a component's uid or name; the active component when left out), `after` or `index` (optional: where in the timeline, see [Adding a feature mid-timeline](#adding-a-feature-mid-timeline)); `fit_faces` and `shared` (a thread, at the marker: its faces fitted to it in the same undo step, [Fitting the face to the thread](holes-machine-elements.md#fitting-the-face-to-the-thread)); `uid` (optional: the feature's uid instead of the next one, refused when a feature has it; counting goes on after the larger of the two, [Scripts from the timeline](#scripts-from-the-timeline)); `pieces` (optional, with `uid`: what the feature remembers of the pieces of its splits, as the design file's `split_pieces`); `display_size` (optional, mm: a `construction_plane`'s (one side or `[width, height]`) or `construction_axis`'s drawn size, greater than 0 and at most 1 000 000; left out or null: none), `display_offset` (optional, `[x, y]` mm: how far a `construction_plane`'s drawing is moved) and `screen_size` (optional, true: Keep Screen Size; refused on another feature type before anything is added, [A construction plane's or axis's display size with its feature](construction-measure.md#display-size-and-keep-screen-size)) | `uid`, `name`, `parameters` (created); with `fit_faces` `fitted` and `fit_left`; for New Bodies and New Components `areas` ([what each area made](solid-features.md#new-bodies-and-new-components)); for a new-component operation placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](#design-policy)); one undo step, the display size in it |
| `edit_feature` | `uid`, `def` (same type); `display_size`, `display_offset` (optional, as for `add_feature`: null clears it, left out keeps it; refused before the feature changes) and `screen_size` (optional: left out keeps it); `name` (optional: the feature's name from now on, set in the same undo step; an empty one is refused before the feature changes) | `parameters` (created); `user_parameters` and `notes` when a value that uses its slot's own parameter kept that parameter as a user parameter ([Values](#values)); `areas` as for `add_feature`; when the edit makes a new component placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](#design-policy)); one undo step, the edit's label (`Resize Plane1` when only the display size changes) |
| `delete_feature` | `uid`, `dependents` (default false) | `deleted`: uids in timeline order; `notices` for the cut-scope exclusions it dropped ([Assembly scope for Extrude Cut](solid-features.md#assembly-scope-for-extrude-cut)). What a joint that goes as a dependent placed stays where it is, with what is joined to it |
| `suppress_feature` | `uid`, `suppressed` (default true), or `expression` (a condition: suppressed while it holds, `Holes == 'No'`; [Bindings](#bindings-values-from-expressions)); `dependents` (default false: with `suppressed: true`, the active features that use it too, [Suppressing with the dependents](#suppressing-with-the-dependents)) | with `dependents` `suppressed`: the uids whose suppression changed, in timeline order; undo step `Suppress Extrude2`, `Unsuppress Extrude2`, with an expression `Suppress Extrude2 When` (an empty one: `Clear Suppress When of Extrude2`) |
| `reorder_feature` | `uid`, `index` (new timeline index); `entries` (optional: of the timeline's entries at its new place, how many go before it; all when left out, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)) | |
| `rename_feature` | `uid`, `name` | |
| `rename_body` | `uid` (body), `name`; or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas)) | with `formula`: `name`, the name it gives |
| `set_marker` | `position`: the number of features before the marker; `temporary` (default false); `hold_results` (default false, [Rolled-back results held](sketch-geometry.md#rolled-back-results-held)); `hold_placements` (default false: the results held as with `hold_results`, and the occurrences shown where they were, [Where a sketch edit shows the components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)); `entries` (optional: of the timeline's entries at `position`, how many are before the marker, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)) | |
| `add_parameter` | `name`, `value` (number in mm, or an expression) or `expression`, `unit` (optional), `comment`, `min`, `max`, `step`, `strict` ([Parameter limits](parameters.md#parameter-limits)), `group` (a path nested with `/`, made when it does not exist; [Parameter groups](parameters.md#parameter-groups)), and the form fields of `set_parameter` but `reset` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)), one undo step | |
| `set_parameter` | `name`, and any of: `value` (number in mm or rad, written in the parameter's unit, or an expression; `true`/`false` for a boolean) or `expression`, `unit`, `comment`, `favorite`, `min`, `max`, `step`, `strict` ([Parameter limits](parameters.md#parameter-limits)), `group` (a user parameter's; `""` takes it out of its group, [Parameter groups](parameters.md#parameter-groups)), `type`, `published`, `label`, `help`, `widget`, `value_labels`, `value_pictures`, `visible_when`, `formula`, `reset` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)); one undo step | `changed`: parameters whose values changed, the text parameters whose texts changed among them, whether `value` or `expression` was given |
| `rename_parameter` | `name`, `new_name` | |
| `remove_parameter_name` | `name`: a dimension's or a feature's parameter (or a driven dimension's reference) | `name`: its automatic name now (the next free `d<n>`), `rewritten`: the parameters whose expressions were rewritten ([Values](#values)) |
| `delete_parameter` | `name`; refused while something uses it, naming each (the `used_by` of `parameters`): a feature, another parameter, a binding, a dimension of a drawing sketch (`parameter Reach is used by a sketch dimension of the drawing Drawing1`), a drawing's dimensional constraint (`… by a dimensional constraint of the drawing Drawing1`), … | |
| `add_parameter_group` | `group`: a path nested with `/` (`Cabinet/Doors`); the parent groups it lacks are made too ([Parameter groups](parameters.md#parameter-groups)) | `group`: its path |
| `rename_parameter_group` | `group`, `new_group` (the whole new path) | `group`: the new path |
| `delete_parameter_group` | `group`: its parameters move to its parent group, its subgroups up a level | `moved`: the parameters that were in it |
| `set_parameter_group` | `names` (user parameters), `group` (`""`: out of their groups) | `group` |
| `set_parameter_group_properties` | `group`, any of `label`, `help`, `icon`, `collapsed`, `visible_when`, `published`, `order` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)) | `group` |
| `order_parameter_group` | `group` (`""`: the top), `parameters` and/or `subgroups` in form order | `group` |
| `set_units` | `length`: the document's length unit (`mm`, `cm`, `m`, `in`, `ft`, …); optional, each in the same undo step: `sketch_length_decimals` (an object of length units by their symbols and their decimal places for sketch lengths, 0 to 12 each, [Sketch length decimal places](sketch-geometry.md#sketch-length-decimal-places)), `sketch_length_trim` (bool: decimal sketch lengths drop their trailing zeros), `sketch_angle_decimals` (0 to 12: sketch angles' places in degrees), `sketch_angle_trim` (bool) ([New-design sketch display](sketch-geometry.md#sketch-length-decimal-places)) | `changed`; one undo step for all of it: `Change Units to in` when the unit changes, else `Sketch Length Decimal Places` when only lengths' places change, `Sketch Angle Decimal Places` when only the angles' settings change, `Sketch Decimal Places` otherwise; none when nothing differs. Places beyond 12 are refused (`sketch lengths are shown with 0 to 12 decimal places, not 13`, `sketch angles are shown with 0 to 12 decimal places, not 13`), and a key that is no length unit (`“deg” is not a length unit`): nothing changes then, not the unit either |
| `group_features` | `features` (uids of a run of features next to each other in the timeline, in any order, none in a group yet), `name` (default the next free `Group<n>`) | `name` |
| `ungroup` | `name` | the features stay |
| `rename_group` | `name`, `new_name` | |
| `recompute` | `all` (default false): every feature evaluated again from the start, without cached or stored results ([Recompute All](#recompute-all)) | `notices`: one information for each drawing of an older design file whose views were pinned to the bodies shown (*Drawings in the design*), when there are any; with `all`, `changed` |
| `sketch.*` | see [Sketch commands](sketch-geometry.md#sketch-commands) | |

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

- Parameters copied from another document retain that document's default
  units for implicit units inside expressions. The `parameters` query and
  saved parameter record expose them as `expression_units` (`length`,
  `angle`). Editing the expression or applying a configuration keeps these
  defaults; the parameter's own `unit` takes precedence for its
  dimensions. Changing the destination document's units does not reinterpret
  these copied expressions. Their parameter references remain editable.

## Point coordinates as expressions

- **Result:** as other edits (the new dimensions in `dimensions`, new
  parameters in `parameters`, the origin point among `entities` when it
  was made), and `coordinates`, each coordinate's dimension and the
  parameter it uses: `[{"point": "p5", "axis": "x", "dimension": "k7",
  "expression": "w", "parameter": "w"}]`.

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `cam` | left out when nothing of the CAM differs: `setups` (in `to`'s order, deleted ones where they were), `machines`, `nests`, `posts` and `holders`. Each change: the item's id (`cam_setup`, `cam_operation`, `cam_pattern` with one of its operations' ids, `cam_machine` with its name, `cam_tool` with its number, `cam_nest`, `cam_post`, `cam_holder`), `kind` (also `moved`), `name`, `moved`, `place` (`added after Pocket 1`), `fields` (`field`, `label`, `from`, `to`, `from_text`, `to_text`, `text`), `items` (a setup's operations and patterns, a machine's tools), `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

# Parameters, configurations and properties

The commands that add, change, rename and delete parameters and their
groups (`add_parameter`, `set_parameter`, `add_parameter_group`, …) and
the `parameters`, `parameter_groups`, `form` and `evaluate` queries are in
[Timeline and parameters](core.md#timeline-and-parameters) and
[Values](core.md#values); this file describes what their fields mean
(limits, allowed values, text parameters, groups) and the commands and
queries of tables, configurations, component options and properties.

### Parameters > Parameter limits

**The `parameters` query.** A parameter with limits also has:

- `limits`: `min`, `max`, `step` (the expressions as written, or null),
  `strict`, and for each of `min`, `max`, `step`: `<limit>_value`
  (evaluated, mm or rad, or null), `<limit>_text` (in the parameter's unit,
  `"300 mm"`) and `<limit>_number` (the number in the parameter's unit);
  `values`, `values_value` and `values_text` ([Allowed
  values](#allowed-values));

- `unclamped` (the expression's result before the limits, mm or rad) and
  `unclamped_text`; `value` and `text` are the limited value;

- `limited`: `min`, `max`, `step`, `values` or null;

- `limit_message`: what the limit did, in words (`Width is limited to its
  maximum 300 mm (its expression gives 372 mm)`, `Width is rounded to its
  step of 1 mm: 33 mm (its expression gives 33.3 mm)`), or null;

- `limit_references`: the parameters its limits use.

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

- **The `parameters` query** gives a text parameter `"unit": "Text"`,
  `"text"` its text and `"value"` 0. The `evaluate` query takes `"kind":
  "text"` (or a text parameter's name as `parameter`) and answers `text`,
  `references` and `expression`, no `value`.

### Parameters > Parameter groups

- **Queries.** The `parameters` query gives a grouped parameter's `group`
  (none for an ungrouped one); the `parameter_groups` query lists every
  group with its `path`, its own `name`, its `parent` and the `parameters`
  in it, a parent before its subgroups, in the order the groups were made.

### Parameter commands and queries > Move to User Parameters

| Command | Fields | Result |
|---|---|---|
| `move_to_user_parameters` | `names`: model parameters (kind `model` in the `parameters` query) | `user_parameters`: for each moved parameter its `name`, the `feature` that owned it (uid) with its `feature_name` (absent for a model parameter no feature owned) and the `slot` of that feature that uses it (`extent.distance`; empty when none does); one undo step `Move depth to User Parameters` (`Move 2 Parameters to User Parameters`) |

### Parameter commands and queries > Parameters as CSV

| Query | Fields | Result |
|---|---|---|
| `parameters_csv` | `kinds` (optional: a list of `user`, `model`, `reference` and `linked`; only the parameters of these kinds, all when left out) | `csv`: MitCad's table of the parameters, `parameters`: the number of rows written; with `kinds` also `use_left_out`: how many of the written parameters use, in their expression or limits, a parameter the table leaves out |
| `parameters_csv_preview` | `csv` | what `import_parameters_csv` would do (the answer below); nothing changes |

- **MitCad's table**, header
  `name,kind,unit,expression,value,comment,favorite,min,max,step,strict`:
  one row per parameter in creation order, its kind (`user`, `model`,
  `reference`, `linked`), its unit as the `parameters` query gives it (`""` for
  unitless, `Text` for a [text parameter](#text-parameters), whose value
  column is its text as it is), its expression, its value as a number in
  its unit (the shortest decimal that gives the value back: `12.5`, `90`
  for `90 deg`; the limited value), its comment, `true` or `false` for a
  favourite, and its [limits](#parameter-limits): `min`, `max` and `step`
  as written (`10`, `count * 20 mm`, `0.5 mm`; empty when not set) and
  `true` or `false` for `strict`.

## Tables

The other queries:

- `parameters`: each parameter's `table_dependencies`, the columns it
  looks values up in (`["Screws.Size", "Screws.dk"]`).

### Configurations: options, rows and rules > The table

`configurations` in the design file (left out when empty) and in
`set_configurations`:

| Field | |
|---|---|
| `options` | names of user parameters, in choice order: the order in which the cascade repairs them and the choosers show them |
| `closed` | default false. An **open** table allows every combination the rules allow; a **closed** table allows only its rows' combinations |
| `open` | a closed table's open options ([Open options of a closed table](#open-options-of-a-closed-table)); default empty |
| `parameters` | other parameters the rows set (a closed table only) |
| `default` | a row's name; the first row when left out |
| `rows` | presets: `name` (unique; what `apply_configuration`, `library.config`, BUILD's `build.rows` and `derived_part.config` name), `values` ({parameter: expression}: the options' constants and a closed table's `parameters`), and optional `designation`, `part_number`, `supplier_url` |
| `rules` | see [Rules](#rules) |

- **The row of a combination.** The row whose option values the
  parameters have (all its values in a table without options) is the
  combination's row; it gives the designation, the part number and the
  supplier URL. Where no row sets an option (a board's rows C16 and C24
  beside its length, the option a part cut to length has or is read with),
  the row is the one chosen by its name, while the parameters have the
  values it sets, if any. Any other combination of an open
  table takes the library's designation pattern with the option values in
  braces (`ISO 4762 M{Size}x{Length}`: a text option's text, a number
  option's number in its unit without the unit, `16`), as BUILD writes `{L}`. A closed
  table refuses a combination that is no row, and a command that chooses
  its options (`configure`, `set_parameter` of an option, the cascade)
  also sets the row's other `parameters`, except those the command sets
  itself.

- **Problems** (`problems` of the queries; `set_configurations` and
  opening a file refuse the table with the first): an option or parameter
  that does not exist, is not a user parameter, or is listed twice; a
  parameter that is both; an option of an open table among `parameters`
  of rows (an open table's rows set options only); a row without a name,
  two rows with the same name, a value for a parameter not in the table, a
  row option value that is not a constant, a closed table's row without a
  value for an option (`A: no value for Size`), two rows of a closed table
  with the same combination (`B: another row has the same Size and
  Length`), a value its parameter refuses (unit, cycle, syntax, a strict
  limit: `A: d = 1 deg: …`), a default that is no row, the open options'
  problems ([Open options of a closed
  table](#open-options-of-a-closed-table)) and the rules' problems
  ([Rules](#rules)).

- **The old form.** A table with `selectors` opens as a closed table:
  each selector becomes a text parameter of its name (the next free name,
  `Size2`, when a parameter already has it, with a warning), each row's
  `select` becomes its values of those options (as texts: `"Size":
  "'M5'"`), and the new options take the values of the row the
  parameters have (else of the default row). Row names, the default,
  `parameters` and their values stay. A table without selectors whose
  rows are chosen by name (`parameters` and no `options`) is always read
  as closed. The file is written in the new form from then on;
  `set_configurations` reads the old form the same way (the new
  parameters and the table are one undo step).

### Configurations: options, rows and rules > Rules

- **Renames and deletes.** Renaming a parameter rewrites the rules'
  conditions and action expressions and `option` names; a parameter that
  a rule uses cannot be deleted (`parameter Wall is used by the rule
  Thick walls`), nor an option or a row's parameter (`configurations:
  option Color of the table does not exist`). The rules are checked
  first: an option that a rule uses is refused with the rule's name. The
  `parameters` query gives each parameter `option` (true for an option of
  the table) and `rules` (the names of the rules that use it).

### Configurations: options, rows and rules > Commands and queries

| Query | Fields | Result |
|---|---|---|
| `configurations` | `rules` (optional: rules to check in place of the table's; the answer is the table's with them, and nothing changes) | `configurations` (the table or null), `selector_values` ({option: the rows' values as texts in natural order: `M2.5`, `M3`, `M10`}), `current` (the row the parameters have, or null), `problems`, `rule_problems` (each rule problem with its place, [Rules](#rules)) |
| `configure` | the design's own options: `values` (optional: values to try, as `configure`'s, without `null`); an inserted component's: `component` with optional `parameters` and `config`; a library's component before it is inserted: `library` with `values` ([Options of inserted components](#options-of-inserted-components)) | the design's: `options` (each option in order, after the cascade of `values`: `name`, `kind` (`number` or `text`), `unit`, `value` (mm or rad, or the text), `text`, `expression`, `driven`, `domain`, `allowed`, `restricted_by` (the rules that narrow it)), `row` (the combination's row, or null), `rows_by_options` (true when the options' values choose the row: a closed table whose rows each give its options, but for open ones, a combination of their own; the Configuration bar then shows the row instead of a chooser), `designation_values` ({option: text} as a designation pattern takes them), `moves`, `refused` (as `configure`'s), `problems`, `warnings`. Nothing changes |
| `check_rules` | `limit` (optional, default 100000) | the report below |

The `configure` query takes one of its three forms: `library` with
`component` or `parameters` is refused, `component` with `values` too
(its values to try are `parameters`), and `config` without `component`
(the design's own rows are applied with `apply_configuration`).

### Configurations: options, rows and rules > Configurations and tables

**Option values from a column.** A parameter's `values` limit
([Allowed values](#allowed-values)) can be a table column instead of a
list: `"values": "Screws.Size"` in `add_parameter`, `set_parameter`, the
`parameters` query and the design file (which also reads the list of that
one entry, `["Screws.Size"]`; a column is a whole list, never mixed with
listed values).

**Combinations in a table.** The rule action `in_table` requires the
values of some options to be a row of a table:

- Renaming an option renames its key; renaming the table or a column
  rewrites the action. `rules` of the `parameters` query names the rule
  for each mapped option.

### Configurations: options, rows and rules > Filling a closed table

**Generated rows with columns.** `generate_configuration_rows` takes
`columns`, other columns of the table:

- Each column sets the parameter of its name in every row, from the first
  row of the table with the row's key (a column of the option's kind and
  dimension, or a unitless one read in the parameter's unit, as for the
  key). A parameter that is an option of the table takes it as the
  option's value; any other becomes a parameter column of the table
  (`parameters`), and the table becomes closed. An empty cell takes the
  row's value of that parameter out.

## Options of inserted components

A library part, a linked design and a BUILD part have options of their
own ([docs/configurations.md](../../../../docs/configurations.md),
"Inserted components", decisions 8 and 11): `parameters`, values of the
source's options (and other user parameters), each an expression of
**this** design's parameters. The model is
`core/model/src/part_options.rs` (the source's rules, the combination,
the choosers' JSON) and `core/model/src/document/component_options.rs`
(the commands).

| Command | Fields | Result |
|---|---|---|
| `set_component_parameters` | `component` (an inserted component with options), or `occurrence` (uid, name or path; `component` may then be left out, and an occurrence of another component than the one given is refused, with nothing changed); `parameters` ({option: expression or number, or `true`/`false` for 1/0; null removes the component's own value, so that the row's holds, and is no error when there is none}); `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s); `modeled_threads` (a library component's threads modeled or not, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component); left out: as they are) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; with its threads modeled `cosmetic_threads` and `cosmetic_threads_message`; with `occurrence` also `occurrence`, `reused`, `removed`. Undo step `Change Options of Shelf board` |
| `set_occurrence_parameters` | `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`: the occurrence moves to the variant of those values |

- **How it is made.** A component inserted with `parameters` (with
  `library` or with `path`, linked; a copy has the design's own
  parameters and is refused) is made by a `derived_part` feature, the
  feature BUILD's parts have: the design keeps the source's design in
  `library_sources` (a linked file's as a source with an empty `library`
  and its `path`), and the part evaluates it in the row `config` (else the
  default row) with the `parameters` at recompute. A change of a parameter
  the values use recomputes that part only; the design needs no library to
  open. The component is linked (read only, `link.feature` is the derived
  part) and has the source's mount frames as joint origins on the part's
  frames (`F7:mount(name)`), so that they follow its options;
  `insert_component` with `parameters: {}` gives a component that can take
  options later. `derived_part.parameters` is the same field: a value may
  be a number (mm or rad), a text (a text option's, `'Black'`) or any
  expression, in the source's parameter's unit.

- **The rows of a closed table** (**Only these rows**; not its open
  options). An option in `parameters` chooses the row as the row's name in
  `config` does: the row sets its other parameters too (a pin's Size
  brings its diameter and length), at the insert, at a later change and
  when a bound value changes. Without `config` the values may name only
  some of the options: when one row alone has them, it gives the others
  (listed in `moves`).
  - Refused in words, with nothing changed: values that no row has
    together (`Pin: no row of its table has Size M9 (its rows have M6, M8,
    M10)`, `… has Length 40 mm with Size M6 (its rows have 20 mm there)`),
    and a value of a parameter that the row sets otherwise, given with the
    option (`D 7 mm does not go with Size M8: that row has D 8 mm`). The
    `configure` and `form` queries refuse neither: they answer the values
    moved to a row, with the `moves`.
  - A change to another row, by its option or its `config`, lets go of the
    component's own constants that go with a row: the parameters the row
    sets, and with `config` also the options. A value given in the same
    command, one bound to this design's parameters, an open option and the
    cut length stay. A `config` that an option bound to this design's
    parameters does not allow is refused (`Size follows a parameter of this
    design, so the row M6 cannot be chosen: …`).
  - A parameter that the row sets may still be given a value of its own in
    a command without an option of the rows.

- **A design with components.** A design with components inserted linked
  with `parameters` or `config` keeps its components, joints and motion
  links and is read in its options; `set_component_parameters` configures
  the kept source again and updates the tree in place ([A design linked
  with its components](linked-designs.md#a-design-linked-with-its-components),
  "Options"). A design without components is a derived part as above.

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

**The `configure` query of a component.** With `component` (an inserted
component, a BUILD part or a design linked with its components and
options) and optional `parameters` (values to try, by option, as
`set_component_parameters` takes them) and `config` (a row to try instead
of its own; an unknown row is refused with the rows), the `configure`
query answers as for the design ([Commands and
queries](#commands-and-queries): `options`, `row`, `rows_by_options`,
`designation_values`, `moves`, `refused`, `problems`, `warnings`) for that
component's source with its values, and `designation`, `parameters` (its
values as written) and `error` (as `library_parts` gives them); its bound
options are `driven` and have `bound` true and `parameter` (the
expression). The tried constants may move; nothing changes. For the edit
panel it also gives the rows a derived part may take: `rows` (the
source's configuration rows' names, in the table's order; empty for a
source without rows), `config` (the part's own row, null when it takes
the source's default), `default_row` (that default, null without rows),
`closed` (whether the source's table is closed, so that the panel offers
an open table's options beside its rows, a part cut to length's L beside
its stock rows, and a closed table's by its rows only) and `open` (a
closed table's open options, which the panel offers beside the rows).
With `rows_by_options` true Edit Options offers no row chooser beside the
options. A BUILD part changes its row with `build_edit`'s `config`,
another component with `set_component_parameters`' `config`.

Tests: `core/model-tests/links/src/component_options_tests.rs` (library
parts bound and constant, the cascade's moves, a bound value that breaks
a rule, two components of one source, the parts list's designation, the
`configure` query, a linked design with options),
`core/model-tests/links/src/insert_row_options_6281_tests.rs` (a closed
table's row by its name and by its option: the same box, volume and
designation, inserted and changed; the refusals; a bound option),
`core/model-tests/build-frames/src/options_tests.rs` (a BUILD part's cut
length through `parameters`) and
`core/model-tests/build-frames/src/row_options_6281_tests.rs` (the same
for `build_place`, `build_edit` and a member by two points).

### Options of inserted components > Which components have options

The `components` query gives `"has_options": true` on a component with
options to change: a library part or a linked design inserted with
options (a derived part made with `parameters`, a BUILD part, or a
design linked with its components and options) whose source design has a
published parameter (a field of its `form`) or a configuration option.
Left out on any other component: one inserted without options, a linked
design whose source has neither, a component of the design's own and the
design itself. These are the components whose `form` query (with
`component`) has fields or whose `configure` query (with `component`)
lists options; the app shows the Browser's gear on their rows only
(docs/ui-conventions.md, "A configurable component's gear"). The source
is read as the design keeps it and nothing is configured: a component
whose values its source cannot be made in still has its options, and its
card says what is wrong.

A library part whose design has options, linked without `parameters`
(placed in its row unchanged: Place Component's card left as it opened),
is linked as its bodies in its row as before (its name, designation and
body names, its version and row with `update_library_parts`), and its
library record says it has options (`"options": true`). It has them all
the same: `"has_options": true`, and the `configure` and `form` queries
with `component` answer its library design's options in its row, with no
values of its own (`parameters` empty). `set_component_parameters` on it
replaces it, in every place (or in the one `occurrence`), by the same
library part inserted with the values and the row given, as
`replace_component` does (its occurrences, the joints on them and its
origins, hidden or shown, stay), in one undo step `Change Options of …`; from
then on it is a component with options. Its stored properties (a typed
`Part number`, `Supplier`, `BOM Structure`) stay too, which
`replace_component` itself does not keep, and so do those of the
components inside it. In every place (its only
`occurrence` is that too) its name follows as **Names** above says:
`ISO 4017 M6x20` with Size M10 is `ISO 4017 M10x20`, a name typed stays.
What is on its faces stays on them in the new size, and what is on one the
new options leave out is marked and named in `link_messages`
([Linked faces followed on a
reread](linked-designs.md#linked-faces-followed-on-a-reread),
"Components with options").
`replace_component` itself keeps the old name, or takes the one it is given.
A copy (`"link": false`) has the design's own parameters and no options.

Code: `Document::component_has_options`, `design_has_options` and
`Document::linked_library_options` in
`core/model/src/document/component_options.rs`, the record in
`Document::insert_library_reusing` and `update_library_parts`
(`library_parts.rs`). Tests: `core/model-tests/links`
(`component_options_tests.rs`,
`a_library_part_inserted_unchanged_keeps_its_options_5555`: the board
inserted without `parameters`, its `configure` answer, a change of its
length, and a copy; `library_names_7601_tests.rs`: a screw's name, record,
body and parts list after each change of its size, by `parameters`, by
`config` and by a parameter of the design).

### Parameters and properties in drawings > Parameters in drawings' texts

- **The reference.** `{param:Name}` in a text stands for the value of the
  parameter `Name` (the `parameters` query's names: user parameters and
  the features' own alike). The prefix may be in any case and spaces
  around the name are left out (`{ PARAM: Length }`); Insert Parameter
  writes `{param:Length}`. It may stand anywhere among other words:
  `L={param:Length} BY {param:Maker}`.

## Ratios in percent

A slot whose name ends in `_ratio` (an airfoil's `thickness_ratio`, its
pivot's `pivot_ratio`) holds a share as an ordinary unitless parameter,
0.12 for 12 %. Commands take `"12 %"`, `"Thick = 12 %"`, `0.12` or a
formula (`"Thick / 2"`) there. The percent sign follows a plain number
only: in a formula `%` is the remainder, and `"Thick %"` is refused with
how to write it. A bare number is never taken for a percentage: 12 is
1200 %. The `parameters` query gives the fraction.

## Sketch commands

Results of editing commands: `entities` (new points and curves),
`constraints`, `dimensions` (new ids), `parameters` (created), `texts`,
`removed` (when anything was removed), `made` (the main curves the tool
made, in order) and `status` (as the `sketch` query: `dof`,
`fully_constrained`, `redundant`, `conflicts`). A drawing command's
result also has `inputs`: each point input field with the
point at it as written (`{"start": "p3", "through": null, "end": "p4"}`;
`null` where the command makes no point of its own; a spline's `points`
as a list, and an open spline's `start` and `end` the points at its own
two ends; a centre-mode arc's `end`, a direction, is the end point the
arc made on its side), and with expression coordinates `coordinates`, see [Point
coordinates as expressions](core.md#point-coordinates-as-expressions).

### Sketch commands > Redefine Sketch Plane

- The result: `uid`, `name`, `plane`, `plane_link`, `placement` (the
  parameters by name, null without one), `plane_changed`, `label`,
  `parameters` (those made), `warnings` (the sketch's), `frame` (the
  sketch's frame after the move, when it evaluated) and `origin` (null without one);
  `failed_features` names the later features the move breaks.

### Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.create` | `plane` (default `xy`; `xz`, `yz`, a construction plane `"F5"`, a planar face `{"face": …, "body": …}` (`body` optional; `placed`, a frame carried with the face, may be given, see [A face sketch on a tilted face](core.md#a-face-sketch-on-a-tilted-face)) or a cylindrical or conical face `{"face": …, "body": …, "developed": {"angle": …}}`, see [Sketches on round faces](#sketches-on-round-faces)), `frame` (its own frame on the plane), `name` (optional; default the next `Sketch<n>`), `occurrence` and `context` (optional: a plane of another component, linked as `plane_link`, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)), `upright` (default false; without `frame`: the frame that shows the design upright, see [An upright sketch frame](#an-upright-sketch-frame)), `origin` (optional: `"face_center"`, a vertex, an edge's centre or middle, or a construction point, see [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane)), `project_face` (default false: on a planar face, its outline projected into the sketch, linked, in the same undo step; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)), `project_face_construction` (default false: with `project_face`, the outline's curves are construction geometry, bounding no profile; see [The face's outline as construction geometry](sketch-projections.md#the-faces-outline-as-construction-geometry)) | adds a planar sketch at the timeline marker; one undo step `Add Sketch2`; result `uid`, `name`; with `project_face`, `projected` (the outline's entities) or `warnings` (why it was not projected); refusals of a plane or an origin as in [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane) and [Sketches on round faces](#sketches-on-round-faces) |
| `sketch.redefine_plane` | `plane` (optional, as `sketch.create`; left out: the sketch keeps its plane), `occurrence`, `context` (as `sketch.create`), `offset`, `x`, `y`, `angle` (values: numbers or expressions, kept as the sketch's own parameters; left out: kept, a plain zero: none), `flip` (left out: kept), `upright` (on a new plane: the upright frame), `origin` (as `sketch.create`, or `"plane"` for the plane's own; left out: kept on the same plane, dropped on another) | the sketch moved to another plane or face and placed there, its 2D coordinates kept; a plane or origin made at or after the sketch, or one the sketch does not find, is refused and the document is unchanged; result `uid`, `name`, `plane`, `plane_link`, `placement`, `plane_changed`, `label`, `parameters`, `warnings`, `frame`, `origin`, and `failed_features`; one undo step `Redefine Plane of Sketch1` (see [Redefine Sketch Plane](#redefine-sketch-plane)) |
| `set_sketch_place` | `sketch` (a sketch of either kind, `sketch` or `spatial_sketch`), `occurrence` (the occurrence path from the root to the sketch's component, `O2`, `O1/O4`; empty or left out: none kept) | keeps the occurrence a sketch of a component placed several times was made at, display state saved with the design; an undo step `Place Sketch4` that recomputes nothing (none when nothing changes); refused for a sketch that is not there, a feature that is no sketch, or a path that is not one or does not lead to the sketch's component; answer `{}` (see [Where a repeated sketch was made](#where-a-repeated-sketch-was-made)) |
| `sketch.add_text` | `text` (may be left out with `value`), `height` (required), `at` (or `frame`; `at` is a position [x, y] only: a text has no point there), `angle`, `spacing` (percent) — `height`, `angle`, `spacing` and each coordinate of `at` a number or a parameter's name or an expression the text follows (see [Text numbers as parameters](#text-numbers-as-parameters)) — `font`, `bold`, `italic`, `align` (`left`, `center`, `right`), `valign` (`baseline`, `bottom`, `middle`, `top`), `frame` (three point ids, or `{"corner": [x, y], "diagonal": [x, y]}`: a new construction rectangle, turned by `angle`), `path` (`{"curve", "valign", "above", "fit"}`, see [Text on a path across the curve](#text-on-a-path-across-the-curve)), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing` (mm), `width_scale` (percent, default 100) and `frame_margin` (mm) — each a number or a parameter or expression the text follows —, `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `glyphs` (stored outlines, see the sketch definition's `texts`), `font_file` (a font file's path instead of `font`: the file's family becomes `font`, its outlines of the text are stored; a file that cannot be read or is not a font is refused), `value` (a text parameter's name or a text expression the text follows, [Text parameters](parameters.md#text-parameters)) | a text whose glyphs bound profiles; result `texts` [its id]; undo step `Add Text to Sketch1`; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |
| `sketch.edit_text` | `id`, and any of `text`, `at`, `height`, `angle`, `spacing` (each a number, or a parameter or expression the text follows; a number replaces one; the `angle` of a text in a frame turns the frame, [Text numbers as parameters](#text-numbers-as-parameters)), `font`, `bold`, `italic`, `align`, `valign`, `path` (the whole path, with its `valign`; a path given drops the place's parameters), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `width_scale`, `frame_margin` (each a number or a parameter or expression the text follows), `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `font_file` (a font file's path; `""` leaves the file for `font`), `value` (a text parameter's name or a text expression the text follows; `""` stops it following one and keeps its string, [Text parameters](parameters.md#text-parameters)) | the fields left out stay; a new `text`, `font`, `bold` or `italic` drops the text's stored `glyphs`; for a text in a font file it stores the file's outlines again (refused when the file is not there, or when its path came with the design and no `font_file` is given), and another `font` leaves the file; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |
| `sketch.add_code` | `text` (the content), `at` (the lower left corner of its modules, default [0, 0]), `module` (the module size, mm, default 1) — `module` and each coordinate of `at` a number or a parameter's name or an expression the code follows — `angle` (radians, a number), `kind` (`qr`), `ecc` (`L`, `M` default, `Q`, `H`) | a text with `code` (see the sketch definition's `texts`), `texts` [its id]; undo step `Add QR Code to Sketch1`; a content no QR code holds (too long for the level) or a module size not greater than zero (with the values the expressions give) is refused in words; see [QR codes](#qr-codes) |
| `sketch.edit_code` | `id` (`t5`), and any of `text`, `at`, `module` (`at` and `module` as in `sketch.add_code`; a number replaces a parameter), `angle`, `ecc` | undo step `Edit QR Code in Sketch1`; refused as `sketch.add_code` |
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained, not construction lines and splines (degree 2 or 3, by their control points) where it is laid out at the command, the pieces of each contour sharing their end points; its frame or path curve stays; later features' names of its pieces rewritten to the new curves (a name that cannot be mapped is a warning); result: the editing commands' fields (`entities`, `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each feature changed), `warnings`; undo step `Explode Text in Sketch1`; refused in words for a text that does not exist or has no outlines; see [Explode Text](#explode-text) |
| `sketch.add_rectangle` | `corner` [x, y] (a position only: the corner is a new fixed point; `sketch.rectangle` takes point ids), `width`, `height` (values) | a dimensioned rectangle: fixed first corner, horizontal and vertical constraints, `width` and `height` dimensions; result also `curves`, `region` |
| `sketch.add_circle` | `center` [x, y] (a position only: the centre is a new fixed point; `sketch.circle` takes a point id), `diameter` (value) | fixed centre and a diameter dimension; result also `curves`, `region` |
| `sketch.add_point` | `at` [x, y] (a position: the new point; its coordinates may be expressions, see [Point coordinates as expressions](core.md#point-coordinates-as-expressions)), `fixed` (default false) | |
| `sketch.add_line` | `start`, `end` (point inputs), `construction`, `centerline`; `mode` (optional): `two_point` (the default: `start`, `end`) or `midpoint` (`center`, `end`: the line runs through `center` to `end` and as far on the other side) | `midpoint` makes a point at `center` (or takes the existing point given) and holds it at the line's middle with a `midpoint` constraint, see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs); `made`: the line |
| `sketch.rectangle` | `mode`: `two_point` (`a`, `b` corners), `three_point` (side `a`–`b`, `c` on the opposite side: a position [x, y] only), `center` (`center`, `corner`); `a`, `b`, `center` and `corner` are point inputs (an existing point is that corner, or the centre point held at the diagonal's middle); `construction`; `radius` (value, optional: rounded corners, [Rounded rectangles and fillets of several corners](#rounded-rectangles-and-fillets-of-several-corners)) | four joined lines (counter-clockwise), horizontal and vertical (perpendicular for `three_point`), a construction diagonal with the centre at its midpoint for `center`; with `radius` also four arcs (`made`: the lines, then the arcs) |
| `sketch.circle` | `mode`: `center` (`center` point input, `radius`), `two_point` (`a`, `b`: a diameter), `three_point` (`a`, `b`, `c`), `two_tangent` (`lines` [2], `radius`, `near`: a position [x, y] only), `three_tangent` (`lines` [3]); `construction`; `a`, `b` and `c` are point inputs: an existing point is held on the circle with a `coincident` | tangent constraints for the tangent modes |
| `sketch.arc` | `mode`: `three_point` (`start`, `through`, `end`), `center` (`center`, `start`, `end`: the direction of the end, a position [x, y] only, `clockwise`; the result's `inputs.end` is the arc's end point on that side, the end as written also for a clockwise arc), `tangent` (`from`: an end point of a curve, or with `curve` a point or a position [x, y] partway along that line, arc, circle or ellipse, see [Tangent arcs from inside a curve](#tangent-arcs-from-inside-a-curve); `end`), `normal` (`from`: an end point of a line or a circular arc, `end`; `toward` (optional, a position [x, y]): the side the arc leaves toward, else the side `end` is on; see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs)); `curve` (optional, `tangent` and `normal`): the curve ending at `from` that the arc continues, by default the one leaving `from` nearest the way to `end` (see [Tangent arcs from a shared point](#tangent-arcs-from-a-shared-point)); `construction`; the other points are point inputs: `start` and `end` are the arc's ends, `center` its centre point, and an existing point as `through` is held on the arc with a `coincident` | `tangent` adds a tangent constraint; `normal` leaves `from` square to its curve: it holds the arc's centre on the line with a `coincident`, or adds a construction line from the circular arc's centre to `from` that the new arc is tangent to; refused from a spline or an ellipse and for an `end` straight across from `from` |
| `sketch.polygon` | `center`, `vertex` (point inputs: an existing point as `center` is the polygon's centre point, no new one is made; as the `vertex` of an inscribed polygon it is the first corner; a circumscribed polygon's `vertex` is a position [x, y] only), `sides` (3–256), `inscribed` (default true; false: `vertex` is a side's middle), `construction` | joined lines that stay a regular polygon (four degrees of freedom: placement, orientation, size): inscribed, equal sides with the corners on a construction circle; circumscribed, the sides tangent to a construction circle and the corners on a second construction circle around the same centre point (the first circle is the one through `vertex`). A polygon in a stored design keeps the constraints it was stored with; `sides` outside 3–256 is refused |
| `sketch.slot` | `mode`: `center_to_center` (`a`, `b`), `center_point` (`center`, `end`: an end's centre), `arc` (`center`, `start`, `end`: the direction of the far end, a position [x, y] only); `width` (a number); the other points are point inputs: an existing point is that end arc's centre, the slot's middle (held at its centre line's middle) or the arc slot's centre; `construction` (default false: true makes the outline construction geometry too) | two end arcs, two tangent sides, a construction centre line or arc with the arc centres at its ends; a straight slot's end arcs held Equal, an arc slot's equal by its tangents alone (no Equal, which would repeat them) |
| `sketch.ellipse` | `center` (point input), `major` (end of the major axis; a point input), `minor_radius` (a number), `start` and `end` (point inputs; an elliptical arc), `construction` | |
| `sketch.spline` | `points` (point inputs), `degree` (optional), `closed` (optional), `tangents` (optional), `construction` | without `degree` a cubic through the points (a `fitted_spline`); with it, a B-spline with these control points; `closed` (fit points only, at least three): the cubic runs on from the last point back to the first and is smooth (C2) through it; `tangents` (fit points only): each point's own tangent `[dx, dy]` or `null` ([Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines)); the result's `inputs` has `points` and, for an open spline, `start` and `end`: the points at the curve's own two ends (its first and last fit or control point), for a closed spline neither |
| `sketch.conic` | `start`, `end`, `apex` (point inputs: the ends and the shoulder), `rho` (optional, 0.5: a number between 0 and 1, a parameter's name or an expression), `construction` | a conic whose end tangents meet at `apex`; `made` is the conic; one undo step `Add Conic to <sketch>`; refused in words for `rho` outside (0, 1), two of the points at one place (or one point given twice) and `apex` on the line through the ends; see [Conic curves in a sketch](#conic-curves-in-a-sketch) |
| `sketch.set_rho` | `curve` (a conic), `rho` (a number, a parameter's name or an expression; `""` stops it following a parameter) | one undo step `Change Rho in <sketch>`; refused for a curve that is no conic and a value outside (0, 1); see [Conic curves in a sketch](#conic-curves-in-a-sketch) |
| `sketch.equation_curve` | `sketch`; `mode` (`explicit`, the default, `parametric` or `polar`); the mode's formulas as texts: `y` (explicit, of `x`), `x` and `y` (parametric, of `t`), `r` (polar, of the angle `t`); `start`, `end` (the range: an expression, or a number as commands give values: an explicit curve's `x` in mm, a polar curve's angle in radians, a parametric curve's `t` plain); `tolerance` (mm, 0.01 when left out, from 0.000001 to 10); `construction` (false); `variable_unit` (`none`, the default, `length` or `angle`: [a variable with a unit](#equation-curve-variables-with-a-unit)) | a fit point spline through points the formulas place, following the parameters; one undo step `Add Equation Curve to <sketch>`; result: the editing commands' fields, `made` (the curve), `curve`, `points` (its points in order), `point_count`, `closed`, `deviation` (the largest distance of the spline from the formulas found, mm), `capped` (the points reached the most a curve takes with the deviation still above the tolerance); see [Equation curves in a sketch](#equation-curves-in-a-sketch) |
| `sketch.edit_equation_curve` | `sketch`, `curve`; any of `mode`, `x`, `y`, `r`, `start`, `end`, `tolerance`, `construction`, `variable_unit` (each left out stays as it is; the formulas a new mode does not use are dropped) | one undo step `Edit Equation Curve in <sketch>`; result as `sketch.equation_curve`'s, without `made`; the start point keeps its id (an open curve's end point too); see [Equation curves in a sketch](#equation-curves-in-a-sketch) |
| `sketch.insert_spline_point` | `curve` (a `spline` or a `fitted_spline`), `at` [x, y] (a place on or near the curve) | a point on the spline where it is nearest `at`: a fit point between its neighbours, or a control point by knot insertion that keeps the shape exactly; one undo step `Insert Spline Point in <sketch>`; result `made`: the new point; see [Insert Point on a spline](#insert-point-on-a-spline) |
| `sketch.remove_spline_point` | `curve` (a `spline` or a `fitted_spline`), `point` (one of its fit or control points) | the point leaves the spline, which stays and keeps its id: a fitted spline is fitted again through the rest, a spline by control points loses the point and one interior knot; constraints and dimensions on the point, and on a tangent handle the spline then no longer has, go with it (unlike `sketch.remove`, which deletes the spline with its point); one undo step `Remove Spline Point in <sketch>`, result `removed`; refused in words where too few points would remain, for a point another curve uses, a projected or derived offset's curve, and the point where a spline by control points closes; see [Remove Point on a spline](#remove-point-on-a-spline) |
| `sketch.set_spline_tangent` | `curve` (a `fitted_spline`), `point` (one of its fit points), and one of `tangent` [dx, dy] (its own tangent), `to` [x, y] with `side` (`after`, the default, or `before`: that handle's tip dragged to the place) or `automatic`: true (automatic again) | one undo step `Change Spline Tangent in <sketch>`; the point stays; refused for an equation curve, a projected or derived offset's spline, a point that is no fit point of the curve, a side without a tip, a tangent of no length, an end a `smooth` constraint holds and a handle whose length and direction its dimensions or relations hold (its `drag` is `fixed`); a `turn` handle keeps its length, a `length` one its direction; see [Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines) |
| `sketch.add_constraint` | `constraint`: as in the definition, without `id` (a point of `coincident`, `horizontal_points`, `vertical_points` and `symmetric` may be a line's or an arc's midpoint `c<n>:mid`, see [Midpoints as constraint points](sketch-constraints.md#midpoints-as-constraint-points)); `auto` (default false); `check` (default false); `near` (`[x, y]`, optional, a position only) | adds the constraint; the result's `constraints` has its id; undo step `Add Constraint to Sketch1`. A curve of a kind the constraint does not take is refused in words before the solve. A `coincident` between the end points of two curves merges them into one point (see [Points that become one](#points-that-become-one)): the result has no new constraint, `removed` lists the removed point (and what the merge dropped), and `merged` is `{"kept": "p3", "removed": "p7"}`. A constraint the others already imply is refused ("the new constraint would over-constrain the sketch: …"); one they imply in part replaces the older geometric constraints it makes redundant: `removed` lists them and `implied_removed` is `[{"constraint": "k1", "type": "horizontal"}]` (see [A constraint replacing a redundant one](sketch-constraints.md#a-constraint-replacing-a-redundant-one)). `auto`: added only when safe, nothing else changes, else refused (see [Automatic drawing constraints](sketch-constraints.md#automatic-drawing-constraints)). `check`: nothing changes; the answer `{"check": true}` (with the `merged` and `implied_removed` the command would give) says it would be added, else it is refused as it would be (see [A constraint only checked](sketch-constraints.md#a-constraint-only-checked)). `near`: where the curves were picked, for a `perpendicular` of a line and a spline or a curve a derived offset computes; ignored for any other constraint (see [Perpendicular to a spline at the picked place](#perpendicular-to-a-spline-at-the-picked-place)) |
| `sketch.add_dimension` | `dimension`: as in the definition, without `id`, `value`, `driven`; `value` (a number, a parameter's name or an expression; default: what it measures), `driven` (default false), `text` [x, y] (a position only: where the value is shown), `scale_sketch` (default false: the first driving dimension scales the sketch to itself, see [Scaling a sketch](#scaling-a-sketch)), `tolerance` (see [Tolerances of dimensions](sketch-constraints.md#tolerances-of-dimensions)) | adds the dimension, driving (with a parameter of its own) or driven; the result's `dimensions` has its id; undo step `Add Dimension to Sketch1`. A driving dimension the others already imply is refused ("the new dimension would over-constrain the sketch: … (it can be added as a driven dimension)"); one that conflicts is refused naming what blocks it (see [Sketch conflict messages as whole messages](#sketch-conflict-messages-as-whole-messages)). The point slots of `distance`, `horizontal_distance`, `vertical_distance` and `point_line_distance` take a line's or an arc's midpoint `c<n>:mid` (see [Sketch dimensions from midpoints](#sketch-dimensions-from-midpoints)) |
| `sketch.set_dimension` | `dimension` (`k3`), `value`, `tolerance` (one of the two at least; `tolerance` `null`: none, left out: kept) | a `tolerance` alone leaves the value, the parameter and a driven dimension as they are (undo step `Change Tolerance in Sketch1`), and an offset's distance label takes none; a number or an expression changes the dimension's own parameter; a parameter name makes the dimension use that parameter; `name = expression` renames its parameter and sets it (see [Values](core.md#values)); a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters`; see [Values](core.md#values)); a driven dimension becomes driving (its reference parameter becomes its parameter, under the same name); a radius or diameter's `switched` mark is cleared (see [Radius and diameter switched in place](sketch-constraints.md#radius-and-diameter-switched-in-place)); an offset's distance label sets that offset's distance (see [One sketch dimension label per offset distance](#one-sketch-dimension-label-per-offset-distance)); a value the others already fix is refused ("the new value would over-constrain the sketch: …"); undo step `Change Dimension in Sketch1` |
| `sketch.set_driven` | `dimension`, `driven` (default true) | driven: it only measures, and its own parameter becomes its reference parameter under the same name; driving again: it takes the value it measures, and a driving dimension that would over-constrain the sketch is refused in words and stays driven; asking for the state it has changes nothing; undo step `Make Driven in Sketch1` (with `driven` true) or `Make Driving in Sketch1` (see [Make Driven and Make Driving](#make-driven-and-make-driving)) |
| `sketch.set_signed` | `dimension` (a `horizontal_distance` or `vertical_distance`), `signed` (default true) | kept for older scripts: every horizontal and vertical distance keeps its stored direction, so the dimension, its value and its point stay as they are; another dimension type is refused (see [Signed point dimensions](sketch-constraints.md#signed-point-dimensions)) |
| `sketch.set_diameter` | `dimension` (a `radius` or `diameter`), `diameter` (default true; false: a radius) | in place: the dimension keeps its id, curve, `text` and whether it drives, the sketch keeps its size; what uses its parameter keeps its value; any other kind of dimension is refused ("the dimension is not a radius or a diameter"); switching to what it is changes nothing; undo step `Make Diameter in Sketch1` / `Make Radius in Sketch1` (see [Radius and diameter switched in place](sketch-constraints.md#radius-and-diameter-switched-in-place)) |
| `sketch.set_dimension_text` | `dimension` (`k3`), `text` [x, y] (a position only) | where the value is shown; undo step `Move Dimension in Sketch1`. A placed value moves with its geometry in drags and moves (see [Placed values follow translated geometry](sketch-constraints.md#placed-values-follow-translated-geometry)) |
| `sketch.set_active` | `items` (constraints and dimensions, `k3`), `active` (default true), `reason` (optional, with `active` false: stored as `inactive_reason`) | inactive ones are kept but left out of the solve; activating is refused, the sketch left as it was, when the sketch then does not solve ("the activated constraints can't hold with other constraints of the sketch (in conflict: 1)") or an activated one is implied by the others; an equal spacing and its spacing dimension go together (activating the dimension activates its equal spacing; deactivating the dimension alone leaves the equal spacing); `made` lists the items whose state changed; undo step `Activate in Sketch1` / `Deactivate in Sketch1` (see [Inactive constraints and dimensions](sketch-constraints.md#inactive-constraints-and-dimensions)) |
| `sketch.remove` | `items`: `p3`, `c4`, `t5`, `k6` | a point takes the curves that use it, a curve its points no other curve uses, except a point a projection made for itself ([A projection's own point stays](#a-projections-own-point-stays)); constraints and dimensions on removed entities go too; a curve or point a derived offset computes (a spline or ellipse chain's) is refused alone (`… follows offset k6; select all of the offset's curves to delete them together, or use Convert to Unlinked Sketch Geometry`), its source goes with the offset; all of a derived offset's curves (its results and round corners) picked, with or without their points, go with its record, so that nothing makes them again ([Deleting a derived offset's whole result](#deleting-a-derived-offsets-whole-result)); an offset (`k8`) removed leaves its curves as plain sketch geometry, not tied to its source (see `offsets` in [the sketch definition](#sketch)); a pattern (`k5`) removed leaves its originals and copies where they are as plain sketch geometry (Free Pattern), and a pattern's copy removed leaves its instance out of the pattern (`skipped`, see `patterns` in [the sketch definition](#sketch)); a projected point that a curve of the sketch's own uses (its end, its centre or another of its points) stays as an ordinary point of that curve, only its projection goes ([Deleting a projected point a curve uses](sketch-projections.md#deleting-a-projected-point-a-curve-uses)) |
| `sketch.set_construction` | `curves`, `construction` (default true) | makes the curves construction curves (not in profiles) or ordinary ones |
| `sketch.set_centerline` | `lines`, `centerline` (default true) | makes the lines centre lines or not |
| `sketch.set_fixed` | `entities` (points and curves), `fixed` (default true) | fixes them where they are, or frees them |
| `sketch.trim` | `curve`, `at` [x, y] (a position only) | removes the piece around `at` between its cuts: where other curves cross it and at every lone point and other curve's end lying on it (not another curve's centre, an ellipse's major point, a conic's shoulder or a spline's inner point; within a millionth of the sketch's size, the diagonal of its curves' bounds taken as at least 1 mm; never its own ends, centre or fit points, and no cut at an open curve's own end), the piece the application's Trim and Break preview; a curve with no cut, a closed one with fewer than two, is deleted; a cut at a point lying on the curve ends there in that point, whose point-on-curve constraint on the curve goes; a cut end on an existing point becomes that point, so that both curves of a crossing trimmed there share one end; a projected or computed point holds it with a point-to-point `coincident` instead, and elsewhere (a T) the end is a new point on the crossing curve ([Points that become one](#points-that-become-one)); a joined end that meets a curve there tangentially gets a `tangent` to it, and a `tangent` that held the cut-off end to a curve the trimmed curve then misses goes; a curve trimmed in the middle falls into two, a line's pieces `collinear` and an arc's or an elliptical arc's `equal`, so that they stay on one line or curve; of a closed spline the rest becomes a spline by control points; the solve starts from the sketch as shown; a `symmetric` of the whole curve (Mirror's) keeps holding the curve as it was; refusals and the curves first freed: see [Trim, Extend and Break](#trim-extend-and-break) |
| `sketch.extend` | `curve`, `at` [x, y] (a position only) | extends the end nearest `at` (a line or an arc) to the next curve; an arc extended all the way round becomes a circle; reaching an existing point joins it (a shared end; a projected or computed point holds the end with a point-to-point `coincident` instead), elsewhere the end lies on the curve; result `joined`: the point reached, when it joined one ([Points that become one](#points-that-become-one)); the solve starts from the sketch as shown, and a `symmetric` of the whole curve keeps holding the curve as it was ([Trim, Extend and Break](#trim-extend-and-break)) |
| `sketch.extend_to_meet` | `a`, `at_a` [x, y], `b`, `at_b` [x, y] (lines and arcs, each picked on the part that stays; the picks are positions only), `result` (an integer, which result, nearest the picks first: 0, the default; counted round) | extends or shortens both curves to a point where their whole lines and circles meet, the two ends becoming one point; constraints and dimensions on the curves keep their meaning (a length or an arc length takes the new value); refused in words where they never meet; result: the editing commands' fields, `joined` (the shared point), `results` (how many there were), `result` (the one taken); one undo step `Extend to Meet in <sketch>`; see [Extend to Meet in a sketch](#extend-to-meet-in-a-sketch) |
| `sketch.break` | `curve`, `at` [x, y] (with `mode` `point` also an existing point id), `mode` (`crossings`, the default, or `point`) | splits a curve into pieces that all stay, sharing one point at each split: `crossings` (Break) at the cuts that bound the piece around `at`, on one side or both, found as `sketch.trim` finds them; `point` (Split at Point) at the curve point nearest `at`, or at the existing point `at` names, which becomes the pieces' shared end; constraints and dimensions of the curve go to the piece they belong to; result: `made` (the pieces in order along the curve, the curve first), `notes`; one undo step `Break` (`Split at Point` for `point`), and a work step `break` (`split`); the pieces, the hand-over and the refusals: see [Break and Split at Point](#break-and-split-at-point) |
| `sketch.fillet` | `a`, `b` (lines, circular arcs, elliptical arcs or conics, ending together when either is curved), or `curves` and/or `points` (corners) for several corners; `radius` (value) | a tangent arc with a radius dimension; the old corner stays as a point on both curves, a length dimension of either line becomes a distance to it, and its Midpoint, midpoint references and Equal length move to the line's full side between the kept corners; a conic or an elliptical arc is trimmed to its exact piece with Coincident and Tangent at the join; several corners: one arc each, one radius dimension and the others Equal to the first; one undo step `Fillet in <sketch>`; see [Sketch Fillet](#sketch-fillet) |
| `sketch.chamfer` | `a`, `b` (lines), or `curves` and/or `points` (corners of lines) for several corners; `distance`, and `distance2` or `angle` (values); `flip` (with `curves` or `points`: corners, each by its two lines, whose lines swap) | a line across each corner and its distance (and distance or angle) dimensions from the kept corner, the corners after the first dimensioned by expressions of the first one's parameters; a trimmed line's Midpoint, midpoint references and Equal length move to its full side between the kept corners; result `made` (the chamfer lines), `parameters`; one undo step `Chamfer in <sketch>`; see [Sketch Chamfer](#sketch-chamfer) |
| `sketch.drag` | `entity`: a point with `to` [x, y], or a curve with `by` [dx, dy], `radius` (a circle's or an arc's target radius, mm), or `from` [x, y] (the grabbed point of it) and `to`; or `entities` (points and curves) with `by` only, not together with `entity` (an empty list is refused) | pulls as far as the constraints allow; a derived offset's curve or point pulls its source chain by as much; `entities` drags a selection together in one solve (see [Dragging a selection](#dragging-a-selection)); an ellipse's rim by `from` and `to` changes the radii its held points leave free (see [Dragging an ellipse's rim](#dragging-an-ellipses-rim)); one undo step `Drag in Sketch1` |
| `sketch.move` | `entities` and/or `texts` (texts and QR codes moved or copied with them; either list may be empty, not both; see [Moving and copying texts](#moving-and-copying-texts)), and one of: `by` [dx, dy], `from` and `to` (point inputs: Point to Point, by `to` − `from`, both read before the move), `rotate` {`center` (point input; left out: the entities' middle), `angle` (radians)}; `copy` (default false); `hold` (constraints added after the move where it was dropped, a moved entity standing for its copy; see [Holding moved geometry where it was dropped](#holding-moved-geometry-where-it-was-dropped)); a move is read once: a coordinate written as an expression in `by`, `from`, `to` or `rotate`'s `center` is refused in words | a move keeps the constraints (the points are dragged); a copy copies the constraints among the entities, not the dimensions, and a turned copy leaves out the horizontal and vertical ones; a derived offset's curves move their source chain, their copies are ordinary curves; `made` lists the copies, then the copied texts; a rotation turns what holds the moved geometry to the axes, see [Rotating sketch geometry](#rotating-sketch-geometry) and [Moving and copying sketch geometry](#moving-and-copying-sketch-geometry) |
| `sketch.mirror` | `entities`, `axis` (a line `c4`, or the sketch's own axis `"x"` or `"y"`, made in the same undo step when the sketch has none, see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities)) | copies tied to their originals by symmetric constraints, each point of the copies held once (see [Mirror holds each point once](#mirror-holds-each-point-once)); an ellipse copy also keeps an equal minor radius, a conic copy its original's Rho; points on the axis are not copied and are held on it; the axis line among `entities` is left out (refused only when nothing else is left), and a point whose curve is mirrored too (a circle's centre picked with the circle) gets no symmetry of its own |
| `sketch.circular_pattern` | `entities`, `center` (point input; a new point is fixed, or, with a coordinate written as an expression, held by signed dimensions from the origin in both coordinates so that it follows the parameters), `count` (originals included), `angle` (value, default a full turn; negative: clockwise), `symmetric` (bool, default false: the originals are the middle instance of an odd `count`, the others turned to both sides, over `angle` in all), `radial_count` (default 1: rows outward along each turned direction, the first row included) and `radial_spacing` (value, positive, needed for more than one row: the distance between rows along the line from `center` through the middle of the originals' points) | a `patterns` record (see [Sketch patterns](#sketch-patterns)); 2 to 1000 instances in all (`count` times `radial_count`); radial rows need the originals' middle away from the centre; result `constraints` [the pattern's id] |
| `sketch.rectangular_pattern` | `entities`, `direction` (default [1, 0]), `direction2` (the second direction, at any angle to the first but not parallel; left out: a quarter turn counter-clockwise from the first), `count` [n1, n2], `spacing` [s1, s2] (values, signed: a negative spacing goes against its direction; not zero), `symmetric` ([bool, bool], default none: per direction the originals are the middle instance, an odd count, and the copies lie on both sides), `guide` and `size_increment` (see [Guided copies and size increments of sketch rectangular patterns](#guided-copies-and-size-increments-of-sketch-rectangular-patterns)), `distance_type` ([t1, t2], each `"spacing"` (default), `"extent"` or `"fit"`) and `gap` ([g1, g2], Fit to Extent's Minimum Gaps) (see [Sketch Rectangular Pattern's Distance Type](#sketch-rectangular-patterns-distance-type)) | a `patterns` record; 2 to 1000 instances in all; result `constraints` [the pattern's id] |
| `sketch.edit_pattern` | `pattern` (`k5`), and any of `count` (n, or [n1, n2]), `angle`, `spacing`, `direction`, `direction2` (`null`: back to a quarter turn from the first; left out: kept), `center` (as `sketch.circular_pattern`'s), `entities` (the originals), `symmetric` (a circular pattern's bool, a rectangular one's [b1, b2]), `radial_count` and `radial_spacing` (a circular pattern's; a spacing stays stored when the rows go back to one), `guide` and `size_increment` (a rectangular pattern's, `null` takes one away, left out: kept; a circular pattern refuses them), `distance_type` and `gap` (a rectangular pattern's; left out: as stored) | the copies follow (the stored record and what a new count keeps: [sketch](#sketch), `patterns`); see [Sketch patterns](#sketch-patterns) |
| `sketch.paste` | `fragment` (a `sketch_fragment` answer's `fragment`), `at` [x, y] (where its base point goes; where it was when left out) | adds the copied geometry with new ids, `made` in the fragment's order; result also `kept`, `left_out`, `values` and `warnings` (dimensions that took their values, constraints dropped); one undo step `Paste into Sketch2`; refuses a 3D sketch's copy, a newer `version`, curves using points the fragment lacks, an empty fragment, a place that is not finite; see [Copy and paste of sketch geometry](#copy-and-paste-of-sketch-geometry) |
| `paste_sketch` | `sketch` (the planar sketch's uid) | a copy of the sketch as a sketch feature of its own at the timeline marker, with parameters of its own; result `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name); see [Paste a sketch as a new sketch](#paste-a-sketch-as-a-new-sketch) |
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value, not zero; its sign picks the side), `corners` (`"sharp"`, default, or `"round"`), `direction` (`"one_side"`, default, `"two_sides"` or `"symmetric"`), `distance2` (with `two_sides` only, and required there: the other side's distance, above zero), `keep_construction` (default `false`), `constrained` (default `true`), `construction` (default `false`) | offsets the chain to the right of its direction (a closed curve: a positive distance is out), held to the source by constraints on one parameter for the distance, as an `offsets` record of the sketch (derived, computed after every solve, when the chain has an ellipse, an elliptical arc or a spline); result `made` (the curves, the first side's then the second's), `constraints` [the offset's id; both sides' with `direction`], `warnings` and `notes`; a curve the same as another counts once; curves that vanish at the distance are left out and their neighbours trimmed to meet, named in the record's `dropped` and the result's `notes`; lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`); curves that are no chain are refused with the reason and its places; `constrained: false` makes the same curves as plain sketch geometry, `construction: true` makes them construction curves; `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry; one undo step; see [Sketch offsets](#sketch-offsets) |
| `sketch.edit_offset` | `offset` (`k8`), `distance` (value; a negative number is refused: flip the side instead), `flip`, `corners` (`"sharp"` or `"round"`; left out, as they are), `direction` (`"one_side"`, `"two_sides"` or `"symmetric"`; left out, as it is), `distance2` (the other side's distance, Two Sides) | the distance changes, `flip` moves the offset to the other side, other `corners` make it again with them; of an offset with a pair, both sides; `direction` turns an offset to one side into a pair and a pair into an offset to one side; the curves keep their ids; when curves vanish or come back at the new distance the offset is made again, kept curves keeping their ids and a curve that comes back getting a new one; result `made` (the picked side's curves, then the other side's); one undo step; see [Sketch offsets to both sides](#sketch-offsets-to-both-sides) and [Edit Offset between One Side and a pair](#edit-offset-between-one-side-and-a-pair) |
| `sketch.blend_curve` | `curve1`, `at1`; `curve2`, `at2` (each a curve of the sketch, `"c3"`, with `at` [x, y] in sketch coordinates; or a model edge, named `{"body", "edge"}` or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}`, with `at` [x, y, z] where it was picked, in its component's coordinates; the end of each curve nearest its pick is joined; `curve2` may be `curve1`, its two ends then joined across the gap), `continuity` (`tangent`, the default, or `curvature`), `occurrence1` / `occurrence2` (another component's edge: the occurrence path that shows it), `linked` (default true: a model edge's projection follows the edge; false: a fixed copy whose source is remembered) | Blend Curve: a spline from one curve end to the other, its ends the curves' end points, held by a `tangent` (degree 3) or `smooth` (degree 5) constraint at each end; a model edge is projected into the sketch first, as `sketch.project` makes it; refused for closed curves, a curve a derived offset computes, one end picked twice and ends that already meet; the editing commands' fields, `made` (the spline) and `constraints`; undo step `Blend Curve in <sketch>`; see [Blend Curve in a sketch](#blend-curve-in-a-sketch) |
| `sketch.convert_to_curve` | `curves` (two or more joined pieces, any order), `tolerance` (mm, default 5 % of the median nonzero piece length), `keep_originals` (default false), `linked` (default false; needs `keep_originals`), `max_control_points` (a whole number 4–60), `keep_corners` (default false), `corner_angle` (degrees 0–180, default 30), `endpoint_conditions` (`[{"point", "condition": "position" or "tangent"}]`) | Convert to Curve: one open path or simple closed loop of lines, arcs, elliptical arcs, open splines and conics replaced by (or, with Keep Originals, drawn beside) smooth cubic splines within the tolerance; refused with nothing changed when the path forks or does not join, a piece is kept or computed by something else, or the fit misses the tolerance; the editing commands' fields, `made`, `replaced`, `removed_points`, `dropped`, `moved`, `closed`, `tolerance`, `deviation`, `control_points`, `kept_originals`, `end_conditions`, `stretches` and `fit` (the linked record, else null); undo step `Convert to Curve in <sketch>`; see [Convert to Curve](#convert-to-curve) |
| `sketch.edit_convert_to_curve` | `fit` (`k<n>`, a linked conversion's record), and any of `tolerance` (mm or `"auto"`), `max_control_points` (4–60 or `"auto"`), `keep_corners`, `corner_angle` (degrees 0–180, or null: 30), `start`, `end` (`"position"` or `"tangent"`) | Edit Convert to Curve: the record takes the settings given (the others as stored) and its splines are fitted again, keeping their ids; an out-of-date record becomes current; refused with nothing changed as [Linked and edited Convert to Curve](#linked-and-edited-convert-to-curve) says; result `fit`, `made`, `splines`, `tolerance`, `deviation`, `control_points`, `settings`; undo step `Edit Convert to Curve in <sketch>` |
| `sketch.convert_projected` | `entities`: curves and points; `profiles` (optional, region keys of the sketch: the projected curves of their boundaries, and the face's edges that bound them projected first; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)) | Convert to Unlinked Sketch Geometry: the projected ones become ordinary free sketch geometry; a curve an offset made frees all of that offset's curves from its source; a spline that follows its original pieces drops its record; an [airfoil](#airfoils-in-a-sketch) drops its values; as other edits, and `converted` (the entities converted, an offset's curves and a record's splines too), `kept` (their points that stay projected), `offsets` (the offsets freed, when any; a note says `the offset is no longer linked to its source`), `curve_fits` (the records dropped), `airfoils` (the airfoils made ordinary) and `warnings`; undo step `Convert to Unlinked Sketch Geometry in Sketch1`; see [Convert to Unlinked Sketch Geometry](#convert-to-unlinked-sketch-geometry) |
| `sketch.project` | `source`: an edge, a face (its outline seen along the sketch's normal: its boundary edges without the seams off the outline, and its silhouettes; see [Projecting a curved face](sketch-projections.md#projecting-a-curved-face)) or a vertex of the bodies before the sketch (left out for a whole `body`: its outline seen along the sketch's normal, see [Projecting a whole body](sketch-projections.md#projecting-a-whole-body), or its section), or a curve or point of an earlier sketch, `{"sketch": "F1", "curve": "c4"}` / `{"point": "p3"}`, or `{"sketch": "F1"}` for all its curves (see [Projecting another sketch](sketch-projections.md#projecting-another-sketch)), or a curve feature's curve `{"feature": "F5"}`, or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}` (see [Project and Blend Curve take open edges of surface bodies](sketch-projections.md#projecting-an-open-edge-of-a-surface-body)), or a construction plane, axis or point or an origin datum, `{"datum": "F5"}` / `{"datum": "z"}` (a guide line or a point, see [Construction planes, axes and points as sketch references](construction-measure.md#construction-planes-axes-and-points-as-sketch-references)); `body` (optional; none for a sketch's geometry or a datum); `linked` (default false); `occurrence` and `context` (optional: geometry of another component, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)); `section` (default false: a face's or a body's section curves, or the crossing points of an edge or of another sketch's curves, instead; see [Section curves in sketches](sketch-projections.md#section-curves-in-sketches)); `construction` (default false: the new curves are construction geometry, see [Projected curves as construction geometry](sketch-projections.md#projected-curves-as-construction-geometry)); `keep_source` (default false: without `linked`, the source is remembered so that the projection can be linked later; not for a section; see [Projection Link of projected geometry](sketch-projections.md#projection-link-and-reused-geometry)); `unlink_if_moved` (default false: with `linked`, geometry that a later feature moves relative to the sketch's component is projected where a sketch edit shows it, without the link, instead of refused; see [Geometry a later feature moves](sketch-projections.md#geometry-a-later-feature-moves)); `assembly_link` (default false: while the design is edited in place, a pick of the assembly around it stays linked to the assembly's file; implies `linked`; see [Assembly projections and Freeze Projection](sketch-projections.md#assembly-projections-and-freeze-projection)); `position` (a saved assembly Position, by name or id: another component's geometry picked with `occurrence` is seen where that Position puts it; implies `linked`; see [Positions of an assembly](assemblies.md#positions-of-an-assembly)) | fixed reference entities, a curve or point the same as another of the source once; a planar B-spline seen edge on is the line between its extreme points, as a conic is; a linked projection follows its source when the model changes, each entity the fresh curve of its kind most like it (`by_geometry` in its record); a projection without `by_geometry` (imports, files written before it was kept) follows only a source whose curves come back of the same kinds, in the same order and joined the same way, or the same curves listed in another order or from another start, only moved or resized (each pairs with one of its kind, none is left over and nothing tears), and otherwise keeps its geometry and warns; one that cannot follow is repaired by [Project Again](sketch-projections.md#project-again); joined to the projected geometry already in the sketch, see [Projected outlines and their offsets](sketch-projections.md#projected-outlines-and-their-offsets) |
| `sketch.project_again` | `projection` (optional: its index in the sketch's `projections`, an entity of it such as `"c4"`, or its source's name; all the sketch's linked projections that do not follow when left out), `successor` (optional: for one whose source edge is gone, one of its `candidates`, the edge on its curve that took its place, which becomes its source; the projection with that candidate when `projection` is left out) | as other edits, and `again` (one per projection: `{"source", "carried": [{"from", "to"}], "kept": [{"entity", "held_by"}], "left": [constraints and dimensions]}`: the old entities and the new ones that took their place, the old ones kept as construction references with the constraints, dimensions, patterns, offsets, texts and curves that hold them, and the constraints and dimensions that stay on them) and `warnings` (what was kept and why, curves the same as another projection's, regions later features use that change their names); undo step `Project Again in Sketch1`; refused for a projection that follows its source and for one whose source is gone (one with `candidates` asks for a `successor`); see [Project Again](sketch-projections.md#project-again) |
| `sketch.clean_up_projections` | `merge` (default true: also lines on or overlapping a collinear one) | as other edits, and `cleaned` (`[{"curve", "kept", "how", "link"}]`; `how`: `same`, `on` or `joined`; `link`: the source the removed curve followed when the kept one does not) and `warnings` (what it removed, links lost, regions later features use that change their names); undo step `Clean Up Projections in Sketch1`; see [Clean Up Projections](sketch-projections.md#clean-up-projections) |
| `sketch.clean_up_stale_projections` | none | as other edits, and `stale` (`{"removed": [curves], "trimmed": [lines], "unlinked": [sources], "kept": [{"curve", "why"}], "preview": {"removed": [{"curve", "type", "geometry"}], "cut": [{"line", "start", "end"}]}}`; `why`: `region`, `user_curve`, `constrained` or `used`; `preview`: the removed curves as they were, geometry as the `sketch` query gives it, and the pieces trimmed off lines, from the old end to the new one, for a preview to draw) and `warnings` (the same in words, and regions later features use that change their names); undo step `Clean Up Stale Projections in Sketch1`; see [Clean Up Stale Projections](sketch-projections.md#clean-up-stale-projections) |
| `sketch.insert_block` | `block` (a name or a number), `at` ([x, y] or a point, default the origin), `angle` (radians, default 0) | Insert Block: an instance, its base point at `at`; refused into the block being edited or a block that holds it; the editing commands' fields, `block`, `name`, `instance`; see [Sketch blocks](#sketch-blocks) |
| `sketch.explode_block` | `instance` (`k9`) | Explode Block: the instance becomes plain sketch geometry with its block's constraints and dimensions; see [Sketch blocks](#sketch-blocks) |
| `add_sketch_block` | `sketch`, `items` (points and curves), `name` (default `Block<n>`), `base` [x, y] (default the first item's first point), `angle` (radians, default 0) | Create Block: the selection becomes block `name` and an instance of it in place, keeping its ids and the sketch's constraints that place it (dropped when the sketch would not solve with them); undo step `Create Block Slot`; result as a sketch edit, with `block`, `name`, `sketch`, `instance`; see [Sketch blocks](#sketch-blocks) |
| `edit_sketch_block` | `block`, `sketch` and `instance` (in place) | Edit Block: opens it; result with the `sketch` it is open in and the `instance` |
| `finish_sketch_block` | `cancel` (default false) | Finish Block: the open block taken (every instance follows; `warnings` count lost constraints) or left as it was |
| `remove_sketch_block` | `block` | refused in words while it has instances in sketches or blocks |
| `rename_sketch_block` | `block` (a name or a number), `name` | a name another block has is refused |
| `sketch.axis` | `axis`: `"x"`, `"y"` or `"origin"` (anything else is refused: `unknown axis “z” (x, y or origin)`) | the entity that stands for the sketch's own axis or origin, made on demand: `entity` (its id) and `new`; one that is there is returned with `"new": false` and nothing changes (no undo step); a new one is one undo step `Axis in Sketch1` and the result also has the editing commands' fields (`entities`, `status`, …); see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities) |
| `sketch.import_dxf` | `path` (.dxf), `unit` (of a drawing that names none: `mm` default, `cm`, `m`, `in`, `ft`), `at` (the sketch point the drawing's origin goes to, default [0, 0]), `layers` (only the entities on these layers; all when left out; a layer with nothing on it is refused) | as other edits, and `curves`, `points` (shared points made), `text_count`, `warnings`, `region_count` (the profiles the sketch has after the import); one work step `import_dxf`; undo step `Insert DXF into Sketch1`; see [DXF](import-export.md#dxf-into-sketches) |
| `sketch.import_svg` | `path` (.svg), `scale`, `at`, `angle`, `flip_x`, `flip_y`, `stroke_outline` | one work step `import_svg`; see [SVG](import-export.md#svg-into-sketches) |

#### Sketch commands > Sketch Chamfer > Sketch Chamfer at several corners at once

- Each corner is bevelled as with `a` and `b` (the corner stays as a point
  on both lines; a length dimension of a line becomes the distance from its
  other end to the corner; its Midpoint, midpoint references and Equal
  length move to its full side; two held ends stay, each a point on its
  own line). The first corner gets the dimensions `a` and `b` give
  (comments `chamfer distance`, `chamfer angle`). Each other corner gets
  the same dimensions with parameters of its own whose expressions name
  the first corner's (`d4`, and for the second size its parameter),
  ordinary expressions that can be edited; with Equal Distance one
  parameter of the corner drives both of its distances. `made`: the
  chamfer lines in the order of the corners; `parameters`: the first
  corner's, then the others'. One command, one undo step (`Chamfer in
  <sketch>`).

### Sketch commands > Copy and paste of sketch geometry

- **Values.** A driving dimension keeps its value (`value`, mm or
  radians) and, when its parameter uses other parameters (or it uses a
  parameter of the design as it is), its `expression` and the
  `parameters` it uses. A paste takes the expression where every one of
  those parameters exists in the target design, else the value, and lists
  the dimension in the answer's `values` with a warning. A text that
  follows a text parameter keeps it the same way, else its text.

#### Sketch commands > Sketch offsets > Offset's Constrain to Source and Geometry Type

- `constrained` (default `true`, Constrain to Source): `false` makes the
  same curves as the linked offset would (every `direction`, `corners`,
  exact and derived chains) and turns them into plain sketch geometry in
  the same step and undo step (`SketchEdit::unlink_new_offsets` in
  `core/sketch/src/offset.rs`): no `offsets` record, none of its
  dimensions or parallels, no helper line across an arc with its points,
  and no `tangent` at round corners (where `sketch.convert_projected` adds
  one). The curves of each chain keep the points they share; a result arc
  or circle about its source's centre, a round corner's arc included, gets
  a centre point of its own. The result's `made` lists the curves; its
  `constraints`, `dimensions`, `parameters` and `removed` list nothing of
  the offset, and the distance's parameter is gone. The curves do not
  follow the source; a drag or a dimension edits them as any curve. With
  `keep_construction` the curves keep the flags it gave them.

## Airfoils in a sketch

| Command | Fields | Result |
|---|---|---|
| `sketch.airfoil` | `sketch`; `designation` (`NACA 2412`, `0012`, `23012`, `63-212`), `profile` (`type` and the type's values) or both (the designation first, then the values given); `trailing_edge` (`{"type": "standard"}`, the default, `{"type": "sharp"}` or `{"type": "custom", "thickness": 1}`); `chord` (default 100 mm), `incidence_angle` (0), `pivot_ratio` (0: the leading edge), `x`, `y` (0: where the pivot lies) | `made`: the curves; `airfoil`: `id` (`k<n>`) and by name `upper`, `lower`, `trailing_edge` (null when sharp), `chord`, `leading_edge`, `upper_end`, `lower_end`, `chord_end`, `pivot`, `quarter_chord`, `deviation` (mm); `parameters`: those made |
| `sketch.edit_airfoil` | `sketch`, `airfoil` (`k<n>`); any of the fields above, `profile` with only the values that change, or with another `type` for [another family](#an-airfoils-profile-values); `replace_formulas` (default false: the designation's numbers, or with another `type` alone the numbers they give now, in place of formulas) | `airfoil` as above; `kept`: the formulas the designation left although they give another value, `dropped`: the formulas of values that the new family, or an airfoil file, does not have, also with `replace_formulas`; both as `airfoil_profile` lists them and left out when there are none |

- **`sketch` query**: `airfoils`, each with the ids above, `section` (the
  definition, each value its parameter's name), `values` (the same in mm,
  radians and shares), `parameters` (by field: `parameter`, `value`,
  `expression`) and `designation` (null for a profile that is no code's).
  The inner control points are marked `fitted`.

### Kinds of sketch dimensions > Radius and diameter switched in place

- What uses the dimension's parameter keeps the value it had, at its own
  scale. When anything else uses the parameter (another parameter's
  expression, another dimension or feature, a binding, the form, CAM, a
  drawing's sketch dimension or dimensional constraint, the
  configurations; `DocState::parameter_used_besides_slot`), the dimension
  takes a new parameter of its own with the new value (result
  `parameters`), and the old one becomes `0.5 * d2` (or `2 * d2`) of it, so
  that it follows the dimension: with `d1 = base + 2 mm` (10 mm) and
  `dep = d1 + 5 mm`, the diameter is `d2 = 2 * (base + 2 mm)` (20 mm),
  `d1 = 0.5 * d2` and `dep` stays 15 mm, and after `base` changes to 10 mm
  the diameter is 24 mm and `dep` 17 mm. Switching back finds that
  parameter (the sketch's, not in a slot, its expression exactly `0.5 *
  d2`), gives it the expression again (`d1 = base + 2 mm`) and makes it the
  dimension's; the new one goes when nothing uses it. Otherwise the
  dimension keeps its parameter and name, and a comment such as `Sketch1
  radius` follows the kind.

## 3D sketch commands

- **Results.** A command's result gives the ids it made: `entities` (new
  points and curves in the order they were made), `points`, `curves`,
  `constraints`, `dimensions`, `parameters` (created for new driving
  dimensions), `removed` (when anything was removed), `made` (the main
  item: the line, arc, circle, spline, point, relation or dimension) and
  `status` (as the `sketch3d` query's); take ids from there or from the
  query.

#### 3D sketch commands > Drawing in a 3D sketch > Coordinates written as expressions

- **Result:** as other edits (the dimensions in `dimensions`, new
  parameters in `parameters`, the origin point among `entities` when it
  was made), and, when a coordinate was written as an expression,
  `inputs` (the point at each point input; `null` where none, a spline's
  `points` as a list) and `coordinates` (`[{"point": "p2", "axis": "x",
  "dimension": "k3", "expression": "w", "parameter": "w"}]`). A command
  with numbers only answers without `inputs` and `coordinates`.

### 3D sketch commands > Editing 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.remove` | `items` (`p3`, `c4`, `t5`, `k5`), `dependents` (default false) | relations and dimensions, then curves (with their own relations; their points stay where another curve or relation uses them), then points; a point that a curve or relation not listed uses is refused naming them, unless `dependents`; a relation that only lists a point in a plane (`on_sketch_plane`, `on_plane`, a plane-bound shape's) is no use of it: the point leaves its list and the others stay. A text goes by its id (its frame stays); a pattern's `k<n>` removes the pattern and leaves its copies, unbound; deleting a pattern's original deletes its copies ([Mirrors and patterns](#mirrors-and-patterns-in-a-3d-sketch)); deleting a curve a later feature's path lists is refused (`Pipe1 would no longer work: ...`); `Delete` |
| `sketch3d.drag` | `points` [{`point`, `to` [x, y, z]}], `tangents` [{`curve` (an open fit-point spline), `end` (`start` or `end`), `to` [x, y, z]: the wanted end tangent C'(t), the spline's parameter running from 0 to 1}] (a tangent handle's drag, at an end that is free or held by a tangency; a natural end is refused), at least one of the two; `preview` (default false; the command's own field, also inside a script step) | pulls the points and the end tangents toward the targets as far as the relations allow (soft goals: no relation is stored; a tangent reached is kept with the spline as its `tangents`), one undo step `Drag in 3DSketch1`; `preview`: only `points` (every point where it would go), `curves` (each curve's `geometry` as the query gives it, where the drag would take it) and `status`, nothing changes and no step is left |
| `sketch3d.fillet` | `sketch`; `a`, `b` (two lines that share an end: their corner) and/or `points` (corners: points where exactly two ordinary lines end; construction lines are rounded by naming them); `radius` (value: a number, a parameter's name or an expression) | one undo step `Fillet in 3DSketch1` for all the corners; `made` the arcs, `fillets` [{`corner`, `lines` [first, second], `arc`, `center`, `tangent_points` [on the first line, on the second], `corner_lines` (the two construction lines to the corner), `full_lines` (construction lines that took the lines' segment relations)}], `dimension` (the radius dimension), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |
| `sketch3d.trim` | `sketch`; `curve` and `at` ([x, y, z], a place on or near the piece), or `pieces` [{`curve`, `at`}]; `preview` | removes each piece up to the nearest cuts on either side, one undo step `Trim in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.extend` | `sketch`, `curve`, `at` (nearest to the end); `to` (`{"construction": "F3"}`, `{"face": {"body", "face"}}`, `{"sketch": "F4"}` or `{"frame": "z"}`; the next curve when left out); `preview` | `Extend in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.break` | `sketch`, `curve`, `at` ([x, y, z] or a point `p3`); `mode` (`crossings`, the default, or `point`); `preview` | splits it and keeps every piece, `Break in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.offset` | `sketch`, `curves`, `distance` (value); `toward` ([x, y, z]), `corners` (`sharp`, the default, or `round`); `preview` | a copy of a chain in its plane, `Offset in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |

### 3D sketch commands > Mirrors and patterns in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.mirror` | `sketch`; `entities` (points and lines, arcs, circles and splines, `p<n>`, `c<n>`: a curve's points go with it); `plane` (below; the sketch's YZ plane, `{"frame": "x"}`, when left out) | one undo step `Mirror in 3DSketch1`; `pattern` (its id `k<n>`), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |
| `sketch3d.rectangular_pattern` | `sketch`; `entities`; `directions`: one to three of {`along` (below; the sketch's X, Y and Z axis for the first, second and third when left out), `count` (instances along it, the originals' included), `distance` (value: the spacing, or with `extent` true the distance from the first instance to the last; negative against the direction), `extent`, `symmetric` (the originals in the middle of an odd count)} | as `sketch3d.mirror`'s, `Rectangular Pattern in 3DSketch1` |
| `sketch3d.circular_pattern` | `sketch`; `entities`; `axes`: one or two of {`axis` (below; the sketch's Z axis for the first when left out; the second is needed), `count`, `angle` (value: the total angle; a full turn spreads the instances evenly, a smaller one puts the last at the angle; a full turn when left out), `symmetric`} | as `sketch3d.mirror`'s, `Circular Pattern in 3DSketch1` |
| `sketch3d.edit_pattern` | `sketch`; `pattern` (`k<n>`); a Mirror's `plane`, or a rectangular pattern's `directions`, or a circular pattern's `axes`, as they are to be (a `distance` or `angle` left out keeps its parameter; nothing given changes nothing) | one undo step `Edit Pattern in 3DSketch1`: instances that stay keep their copies and ids (a deleted copy stays out, below), new ones get theirs, those gone take theirs with them |

### 3D sketch commands > Copy and paste of 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.paste` | `sketch`; `fragment` (a `sketch_fragment` answer's, of a 3D or a planar sketch); `at` [x, y, z] (where the base point goes: where it was for a 3D sketch's copy, the origin for a planar one); `plane` (`xy`, `yz` or `zx`: a planar copy's plane through `at`, `xy` by default) | one undo step `Paste in 3DSketch2`; `made` (new points, curves and texts in the fragment's order), `kept`, `left_out`, `dropped` (linked references left out), `values`, `warnings` (in words), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

## Moving and copying 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.move` | `sketch`; `entities` (points and lines, arcs, circles and splines, `p<n>`, `c<n>`: a curve's points go with it); one of `by` ([dx, dy, dz] in the sketch's frame, mm), `from` and `to` (Point to Point: each `"p3"` or [x, y, z]) or `rotate` {`axis` (below; the sketch's Z axis when left out), `angle` (radians, right-handed about the axis)}; `copy` (default false) | one undo step `Move in 3DSketch1`, with `copy` `Copy in 3DSketch1`; the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status`; `made` (with `copy`: the copy of each entity, in order); `held` and a warning when a relation kept geometry from where the move takes it (below) |

## Editing curves in a 3D sketch

| Edit | Result besides the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters`, `notes` and `status` | With `preview` |
|---|---|---|
| Trim | `trimmed`: for each pick `pieces` (the curves left, none for a deleted one) and `ends` (the points at its cuts) | `paths`: each piece that would go, as points along it |
| Extend | `extended`, `end` (the point it ends at now; null when an arc closed into its circle), `reached` (the curve it met) | `paths`: what would be added |
| Break | `pieces` in order along the curve, the curve itself first, and `ends` | `places`: where it would split |
| Offset | `made` and `normal` (the unit normal of the chain's plane) | `paths` of the copies, and `normal` |

### Bodies > A copy of chosen parts of a design

`insert_component` with `link: false` and `parts` copies the design with
its history as a whole copy does, then keeps only the chosen parts, in the
insert's undo step. Every occurrence of the copy that is neither chosen,
nor inside a chosen one, nor holds one is deleted as Delete on its row does
(its joints go with it, what they placed stays where it is); the root's
bodies not chosen are taken out by a [`remove_body`](#remove_body) feature
at the end of the copy's timeline. The chosen parts keep the features that
make them. The [Notebook](app-and-agents.md#notebook) of a component left
out goes with it, its pages' to-dos and Named Places too; a page of a chosen
part that is pinned to one left out comes without the pin. A copy has a component's contents once for all its placements,
so a component placed more than once whose placements are ticked
differently is refused before anything changes: `a component placed more
than once in the design is ticked differently in its places; a copy has
what is in it once for all of them: tick it alike in each place`. A chosen
root body the design does not have at the end of its timeline is refused
and the insert taken back. `config` and `parameters` are refused for a
copy. In the application: Insert Component's Whole design / Choose parts…

### Bodies > Linked designs without bodies

`insert_component` linked whole (no `parts`, `parameters` or `config`) of a
design whose features before its marker make no bodies (only sketches, 3D
sketches, Curve Through Points curves and construction planes, axes and
points; a linked design of that kind inside it too) and that has at least
one of them takes it as a skeleton:

- The linked component is read only like any linked design, its link's
  feature a base feature without bodies (`linked_tree: true`). After it,
  each sketch and construction feature of the design (the root's and those
  of every shown occurrence of its components, in timeline order) is a
  feature of the linked component with the design's name and light bulb: a
  sketch on `xy` with its own `frame` where the design solved it, its
  curves and points with the design's ids and `fixed`, without
  constraints, dimensions, projections, patterns, offsets, blocks or
  equations (texts stay); a construction plane, axis or point as a `fixed`
  one. A 3D sketch (`spatial_sketch`) the design solved comes on `xy` with
  its own `frame` where the design solved it, its points and curves with
  the design's ids and solved values (normals, radii, spline end tangents),
  without constraints, dimensions, reference curves, patterns or planar
  records (texts stay); one the design could not solve is not brought. A
  Curve Through Points (`curve_through_points`) comes as a curve through
  fixed points (`{"point": […]}`) in the same order, with its `form` and
  each point's corner radius (a parameter owned by the linked feature), a
  spline's `start` and `end` against a fixed plane (`{"origin", "normal"}`)
  touching the support where the end met it, so its end directions are
  the design's; the places are read from the design's evaluation. Points
  made by Points from Coordinates come as fixed construction points, and
  the linked lines and curves end on them. Coordinates are the design's
  root's, or its one component's when the design is inserted as that
  component. The design's mount frames come as for any link. No new
  feature type or field is stored for them.

- The link records them in `references`: `{"top": bool, "items":
  [{"occurrences": ["O2"], "source": "F1", "feature": "F9", "gone":
  bool}]}` (`occurrences` the design's path to the feature's component,
  empty for the root's or the one component's own). Other features pick
  them through the rules for geometry of other components (`sketch.create`
  and `sketch.project` with `occurrence`, intersections, policies).

- `update_links`, `update_link` and Edit in Place read the file again as
  for other links: each recorded feature takes its new definition, name
  and light bulb in place (same uid); a feature the design gained is added
  after the linked component's last feature; one it lost is removed unless
  a feature outside the linked component refers to it, when it keeps its
  definition and `gone`; a sketch or 3D sketch so referred to keeps the
  curves and points the design lost (a curve only with its points), `gone`
  too. Each
  such feature gives the line `<component>: <feature> is not in <path> as
  this design uses it; it keeps its last geometry until the features that
  use it are given other geometry` at every read, also of an unchanged
  file. A file that cannot be read keeps everything (`… it keeps the
  sketches and construction geometry saved with the project`). Bodies the
  design gains come into the base feature.

- A design with bodies (also one that shows sketches or construction
  geometry), chosen parts, options and a copy (`link: false`, its history)
  are linked as other designs are; a design with nothing to link is
  refused (`has no bodies to show`). `link_check` finds a skeleton link
  back as any link. A copy keeps the 3D sketch's attachments, naming the
  copy's own features (and mapping an attachment's link as other links).

- Built on in this design: a 3D sketch's points attached to linked
  construction points or linked 3D sketch points (`{"datum": …}` or
  `{"sketch": …, "point": …}` with `link`), a Pipe or Sweep along that 3D
  sketch's curves, `sketch.project` of a linked curve with `occurrence`, and
  a joint's origin on a linked point follow the skeleton. Its user
  parameters come too ([A linked skeleton's
  parameters](linked-designs.md#a-linked-skeletons-parameters)).
  A Pipe, a Sweep
  or a Loft also runs along a linked curve or 3D sketch itself through its
  `datum_links` ([Paths on another
  component](linked-designs.md#paths-on-another-component)).

### Wing: a solid panel from two airfoils > A wing of several sections

The answer has `section`, the one to go on with (the new one of `add`,
`insert`, `split` and `duplicate`, the neighbor of a removed one, else the one
edited), and `parameters`, `user_parameters`, `notes` and `warnings` as
`edit_feature` has them. An edit that the wing cannot have (the last section
removed, a split at 0 %, a field the edit does not take) is refused in words,
and the design stays as it was.

### Propeller: a hub and equal blades > Station commands

| Command | Fields | Result |
|---|---|---|
| `add_propeller_station` | `station` as in the definition; what it leaves out of `section` (with its `sweep` and `lean`) and `blade_angle` is what the blade has at its radius, or what the station `like` has, as values of its own | `station` (its id), `index`, `parameters` |
| `edit_propeller_station` | `station` (an id), `changes`: `name`, `radius` or `radius_ratio` (one takes the other's place), `section` (its fields that change, or a whole one of another type), `blade_angle`, `sweep`, `lean`; null takes a field away | `parameters` |
| `remove_propeller_stations` | `stations`, ids | `parameters` |

## Insert Sheet Parts

Insert Sheet Parts (the Sheet Parts tab's **Insert Sheet Parts…**) makes
sheet parts, each in a component of its own, from a 2D drawing (DXF, DWG or
SVG) of flat parts: a cut sheet of a laser, a router's or a boat builder's
panels. It is two commands, so that the closed profiles can be chosen by
hand in between, as Extrude's profiles are picked in a sketch:

| Command | Fields | Result |
| --- | --- | --- |
| `sheet.insert_source` | `path` (a `.dxf`, `.dwg` or `.svg` file), `plane`, `occurrence`, `context` (as `sketch.create`'s), `unit` (of a DXF or DWG drawing that names none: `mm` by default, `cm`, `m`, `in`, `ft`), `scale` (an SVG drawing's, 1 by default), `at` (where the drawing's origin goes in the sketch, [0, 0] by default), `layers` (the layers read; all when left out), `bend_layers` (layers of bend lines: read as construction lines), `gap_tolerance` (mm, 0 to 10, 0.01 by default), `name` (the sketch's; `<file> Sheet` by default) | `sketch`, `name`, `format`, `unitless`, `curves`, `record`, `layers`, `regions`, `automatic`, `bend_lines`, `texts`, `open_ends`, `duplicates_removed`, `gaps_closed`, `warnings`; undo step `Insert Sheet Parts from <file>` |
| `sheet.parts_from_sketch` | `sketch` (the source sketch), `profiles`, `layers`, `thickness`, `material`, `process`, `bend_radius`, `bend_lines`, `texts`, `keep_layout` (false), `layout_margin` (mm, 10), `same_shapes` (true), `with_source_step` (false) | `components`, `parts`, `parameters`, `layout`, `source`, `warnings`; undo step `Insert Sheet Parts` (with `with_source_step` the source step's) |

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional; default the next `Component<n>`), `transform` (optional; default the identity), `activate` (default true), `policy` (optional: a preset name, built in (`hybrid`, `part`, `assembly`), stored by the project's design policy or the user's own, or an object of settings over the general defaults; the general defaults when left out; [Design policy](core.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](core.md#design-policy)); `first` (true) when it is the only occurrence of the component it went into ([The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) |
| `components_from_bodies` | `bodies` (body uids) | `components`, one per body: `feature` (its `component_from_bodies`), `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, with no undo step and no new revision, see [Activating and renaming components](#activating-and-renaming-components)) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component` (uid or name), `name` (unique); or `formula` instead of `name` (not both): a text formula the name follows ([Names by formulas](core.md#names-by-formulas)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true; false frees it) | none |
| `set_occurrence_visible` | `occurrence`, and `visible` or `expression` (one of the two): `expression` is a condition the occurrence is shown while it holds (`Holes == 'Yes'`, `w > 40 mm`), `""` removes it ([Bindings](core.md#bindings-values-from-expressions)) | none; undo step `Hide Plate:1` / `Show Plate:1`, with `expression` `Show Board:1 When` |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false: its own placement; true: a `capture_position` feature at the marker) | `feature`: the capture, or null |
| `fold_occurrence_move` | `feature` (a `move_occurrence` feature) | `deleted`: the Move; `occurrences`: each component it moved, `occurrence`, `name`, `transform` (its own placement now, rows); undo step `Keep as Placement: Move1` |
| `copy_occurrence` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is, with what is joined to it, a move of it on the timeline taken into account ([What stays when a joint goes](#occurrences-and-placements-in-commands)) |
| `insert_component` | `path` (a design file) or `library` (a library's component: `id`, `url` (left out: any installed library of that id), `rev` (a tag or a commit; left out: the newest installed), `component`, `config` (the row to start from; left out: the design's default row), `standard` (the standard it is named by when its row names several); [Library parts](linked-designs.md#library-parts)), `link` (default true: linked, read only; false: a copy of its design with its history), `transform` (default at the origin), `name` (default, linked: the design's component name, else the file's name, [The names of linked components](linked-designs.md#the-names-of-linked-components); a copy: the file's name; a library's component: its designation), `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](linked-designs.md#mount-frames)), `modeled_threads` (default false; a library's component: its threads modeled, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component)), `parameters` (linked with options: {option: a number (mm or rad), `true`/`false` for a boolean option (1/0), a text option's text, or an expression of this design's parameters}; `{}` still makes a component whose options can be set later; [Options of inserted components](parameters.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone (as `parameters: {}`) or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `parts` (chosen parts of a design file: `occurrences`, paths from the design's root, and `bodies`, uids of its root's bodies; [Linked parts of a design](linked-designs.md#linked-parts-of-a-design); with `"link": false` a copy of those parts, [Copy and Paste of bodies between designs](solid-features.md#paste_bodies)), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](linked-designs.md#linked-designs-from-outside-the-project)), `show_origins` (the new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's), `ground_first` (default false; the application's interactive inserts: a free placement into an active component with no occurrences yet is grounded as the base, [The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); for a component with options (`parameters` or `config`) also `moves`, `refused` and `reused`; a link to chosen parts also `parts` (`occurrences`, `bodies`, `names`, as [Linked parts of a design](linked-designs.md#linked-parts-of-a-design) gives them); with `copy_into_project` also `copied`; `first` (true) when it is a free placement into an active component that had no occurrences; `grounded` (`occurrence`, `name`) when `ground_first` grounded it; with `modeled_threads` `cosmetic_threads` (how many of its threads stay cosmetic) and, with any, `cosmetic_threads_message` |

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Presets of new and closed designs](core.md#presets-of-new-and-closed-designs)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](core.md#design-policy)), and where they apply `color` (the chosen palette slot, left out for the automatic color, [A component's chosen color](#a-components-chosen-color)), `has_options` (true: options to change, [Options of inserted components in the components query](#options-of-inserted-components-in-the-components-query)), `per_occurrence` ({parameter: text}: a component with options whose source keeps values per occurrence), `variants` (a component with variants: `name`, the Browser entry's; `components`, the family in the design's order), `link_options` (`config`, `parameters`, `row`, `closed`, `error`: [Rows of a design without components](#rows-of-a-design-without-components)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; where they apply `folder` ([Folders of a component's occurrences](#folders-of-a-components-occurrences)), `machined` ([Assembly cuts](#assembly-cuts)), `visible_when`, `dependencies` and `warnings` (a visibility that follows a condition, [Bindings](core.md#bindings-values-from-expressions)); a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies)) |
| `instances` | `properties` (default false), `hidden` (default false: hidden placements are left out), `shown` (default false: only the placements the view shows, visible and, while something is isolated, in the isolation; not with `hidden`) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); a piece of a machined occurrence also `machined_from` ([Assembly cuts](#assembly-cuts)); with `properties` the placed body's `volume`, `area`, `center`, `bbox` (`min`, `max`) |

#### Components and occurrences > Component commands and queries > Inserting with options, and through MCP

- **Refused:** `path` and `library` both or neither (`insert_component
  needs a path or a library part, not both`); `config` with `library` (``a
  library part's row is its `library.config`; `config` is a linked design
  file's row``); `parts` with `library` (`` `parts` chooses parts of a
  linked design file; one part of a library design of several parts is
  `library.part` ``); `parameters` or `config` with `"link": false` (`a copy has
  the design's own parameters: insert it linked to give it options, or
  change the copy's parameters`).

#### Components and occurrences > Component commands and queries > Options of inserted components in the components query

- `has_options` is true on a component with options to change: a library
  part or a linked design inserted with options (a derived part made with
  `parameters`, a BUILD part, or a design linked with its components and
  options) whose source design has a published parameter (a field of its
  `form`) or a configuration option; left out on any other component
  ([Which components have
  options](parameters.md#which-components-have-options)).

### Inserting designs as components > Inserting a design file

- **The configuration of a copy** is the one active in the inserted
  design's file: a copy has the parameters as the file has them, whatever
  the table's `default` row, and without the table no other row can be
  chosen in it. `config` and `parameters` are refused with
  `"link": false`; a library's component is copied in the row asked for.

### Inserting designs as components > Rows of a design without components

`insert_component` with `path` and `config` links a design file without
components as a derived part of the file made in that row; with
`copy_into_project` the copy is linked in it. The `components` query
gives such a component `link_options` as it gives a design linked with
its components ([A design linked with its
components](linked-designs.md#a-design-linked-with-its-components)):
`config` (the row it starts from), `parameters`, `row` (the row its values
match, null when none), `closed` (whether the source's rows are its only
combinations) and `error`. It is given when the component was linked in a
row (`config`) or its source has rows; a design file linked with options
but without rows, a library part and a BUILD part give none. Update Link
reads the changed file (the copy in the project for a copy) in the same
row. Its sketches: [A design without components linked in a row keeps its
sketches](linked-designs.md#linked-sketches-and-construction).

### Joints > Joint commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_joint` | `kind`, `slide_axis`, `a`, `b` ([origins](#joint-origins): `occurrence` by uids or names from the component, `geometry`, `direction`, `frame_override`), `x_offset`, `y_offset`, `offset`, `angle`, `flip`, `limits`, `position`, `start` (numbers: where the free motions start, as the definition's; `{"tz": 0, "rz": 0}` puts a cylindrical joint's origins together as the Joint command does), `offset_from` (per offset `{"a", "b"}`, origins as `a` and `b` take them: [Offsets measured from faces](#offsets-measured-from-faces)), `gap` (between two threaded ends: [Gap: joints of threaded ends](#gap-joints-of-threaded-ends)), `name` (default the next `Joint<n>`), `component` (uid or name; the active one when left out) | `uid`, `name`, `parameters` (created), `state`, `solved` |
| `add_as_built_joint` | `kind`, `slide_axis`, `a`, `b` (occurrence paths from the component, uids or names), `origin` (an origin, with `direction` when on a point), `limits`, `position`, `slide_direction` (occurrence by uids or names), `slide_reverse` (default false), `name`, `component` | the same; `relative` recorded from the placements at the marker |
| `drive_joint` | `joint` (uid or name; of a shared name the only joint, [Feature names are not unique](core.md#feature-names-are-not-unique)), `values` (per motion a [value](core.md#values), or null to take the position away), `occurrence` (optional: a flexible occurrence of the joint's component, or one the joint moves inside through flexible occurrences nested in it; [Flexible subassemblies](#flexible-subassemblies)) | `uid`, `parameters` (created), `state`, `values`; with `occurrence`: `uid`, `occurrence`, `parameters` (empty), `values` (its values there), no `state`; where a contact set stopped it also `contact` (the two bodies, `message` `stopped at contact: …`, `fraction`: how far it went, 0 to 1) and `warnings` (that message); one undo step `Drive Joint1` (`Drive Joint1 in Hinge:1`) |

#### Joints > Joints in library designs > Joints of library designs with options

- **Inserted.** A linked `insert_component` with `library` and
  `parameters` of a design whose components are joined (components in
  its root and a joint or as-built joint that is not suppressed) comes in
  as a design file with components linked with options does ([A design
  linked with its components](linked-designs.md#a-design-linked-with-its-components)):
  the library's component is kept as a library source of the design,
  configured in the row (`library.config`) and the values, and read with
  its components, joints, as-built joints, rigid groups, constraint sets
  and motion links, read only, at rest. A limit given by a parameter
  (`"limits": {"rz": {"max": "Open"}}`) is the options' value. No derived
  part makes it: its base feature holds the root's own bodies (often
  none). Its component is named and recorded as a library part with
  options is (its designation and row in those options; the record's
  `rev` the version read). Each insert makes a component of its own.

### Assembly constraints > Constraint set commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_constraint_set` | `rows` (as the definition's, [The constraint_set feature](#the-constraint_set-feature-constraint_set); occurrences also by names from the component, `Pin:1`), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters`, `state`, `solved`; a new warning of the set (a row a later feature moves off) with the result |

### Assembly poses and positions > Positions of an assembly

| Command | Fields | Result |
|---|---|---|
| `capture_assembly_position` | `name` (`Position1`, `Position2`, … when left out; a name another Position has is refused), `parameters` (the parameters it keeps, by name; the configuration's options when left out; `[]` for none) | the Position (below); Capture Position (the Assemble group): a new Position of the joints' values and the parameters; one undo step `Capture Low` that recomputes nothing |
| `recapture_assembly_position` | `position` (required), `parameters` (those it kept when left out) | the Position; captured again where the design stands, its id and name kept, so the projections made in it follow; one undo step `Capture Low Again` |
| `rename_assembly_position` | `position`, `new_name` (both required; not empty, not another Position's) | the Position; the projections keep it (they name its id); one undo step `Rename Low` |
| `delete_assembly_position` | `position` | `deleted` (its id), `users` (the sketches that still name it); their projections keep their last geometry and warn that the saved position is gone; one undo step `Delete Low` |
| `show_assembly_position` | `position` | the Position; Show Position: the design's joints driven to the Position's values (within their limits, the motions linked to them following, as Play Study keeps a step) and its parameters set; one undo step `Show Low`. Projections made in Positions do not move |
| `set_projection_position` | `sketch` (F<n>), `projection` (the index in the `sketch` query's `projections`, from 0) (both required), `position` (null or left out: the design as it is) | `sketch`, `projection`, `position`, `warnings`; the Position a linked projection of another component's body sees its source in, picked again; one undo step, the projected curves follow |

- **The Position in an answer:** `id`, `name`, `joints` (each `joint`
  (uid), its `name`, `motion`, `value`; `occurrence` and
  `occurrence_name` for a [flexible occurrence's own value](#positions-with-flexible-occurrences)),
  `parameters` (`name`, `value` or `text`) and `users` (the sketches that
  use it).

- **What a Position keeps:** the value of every free motion of the
  joints before the marker (mm, radians; `joint_value`), but a motion
  that a motion link couples to one it keeps already, and a motion
  driven by an expression of other parameters: that one follows its
  parameters (parameter-driven kinematics), and the Position keeps those
  it is told to. A parameter is kept as a number in mm or radians, a
  text as its text. A parameter renamed later (`rename_parameter`, a
  value slot's `name = expression`, Remove Name) keeps its value in every
  Position that sets it, under its new name, in the rename's undo step;
  the rename alone recomputes nothing. `parameters` naming no parameter
  of the design is refused (`there is no parameter …`). A design with
  nothing to keep is
  refused (`there is nothing to capture: the design has no joint that
  moves and no parameter was chosen`).

- **File:** `assembly_positions` (`id`, `name`, `joints`: `{"joint",
  "motion", "value"}`, `parameters`: `{"name", "value"}` or `{"name",
  "text"}`), left out without Positions.

### Motion links > Motion link commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_motion_link` | `a`, `b` (required; each `joint` by uid or name, `motion`, `occurrence`: a flexible occurrence placed in the link's component, uid or name), `coupling` (required; occurrences of picked geometry by uids or names), `reverse` (default false), `offset` (b's value where a's is zero), `as_built` (default: true but for a cam), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters`, `state`, `solved`; without `offset` and with `as_built`, the offset that keeps the joints where they are at the marker (b's value less what the relation gives for a's); undo step `Add MotionLink1` |

## Linked designs

A component inserted with `insert_component` and `link` (its default) is
a **linked component**: it shows a design file (or a library's design) and
changes only with it. `insert_component` itself, its fields and the
occurrences it places are in
[Components and occurrences](assemblies.md#components-and-occurrences). A
link holds its design in one of these forms:

- **With options** (`parameters`, `config`): a derived part of the design,
  or the tree with options, read in a row and values
  ([Options of inserted components](parameters.md#options-of-inserted-components)).

## Names and ids of a linked design's bodies

- **Names with options or in a row.** A design linked with `parameters`
  or `config` gives its bodies the same names as one linked without them.
  They follow the evaluated design: another row or value
  (`set_component_parameters`), a change of a parameter that a value uses
  and an update of the link give each body the name it has in the design
  then, in the same undo step. The link records the names given
  (`LinkLook::name`), so that a name given here stays. A component saved
  before takes the names with the next edit that recomputes the design. A
  library part does the same, with options or without; one of a single
  body is named by its designation. Tests:
  `core/model-tests/links/src/option_body_names_6286_tests.rs`.

## Linked sketches and construction

A link brings the sketches and construction features a design shows, as
linked features recorded in the link's `references`, in these cases:

- **A flat design with bodies, linked whole.** `insert_component` linked
  whole (no `parts`, `parameters` or `config`) of a design that has
  bodies, comes in flat (no component placed in its root, or in its one
  component when read as that) and shows at least one sketch, 3D sketch,
  Curve Through Points curve or construction feature (its light bulb on,
  set or by default: construction features, sketches no feature uses)
  makes the same link as a skeleton
  without bodies: its bodies in the base feature (`linked_tree: true`),
  then every sketch and construction feature of it, recorded in
  `references`, so that a fresh insert and a link made before the design
  had bodies and read again give the same linked features. The bodies of
  such links record their sources (`reference_reread`), so their face
  names are followed as other links' are.

- **A design without components linked in a row.** `insert_component`
  with `path`, `link` and `config` or `parameters` of a design without
  components (made by a derived part, which brings its bodies) that shows
  a sketch or construction feature links every sketch and construction
  feature of it as linked whole does: read in the row and values given
  (the derived part's design), after the derived part and its mount
  frames, recorded in the link's `references`.

**Read again in place** (the same feature uids, as `update_link` reads a
link with `references`): `update_link` / `update_links` (and opening) of a
changed file; for a link in a row also `set_component_parameters` with
another `config` or `parameters` (in its undo step) and an edit of this
design's parameters that changes a value bound to them (in the edit's undo
step). A sketch the row or the values no longer have that a feature of
this design uses keeps its last geometry, its line (`… is not in <path> as
this design uses it; …`) in the update's `messages`, or in `link_messages`
of the command that changed the options or the parameter ([Linked lines
read again in an edit](#linked-lines-read-again-in-an-edit)); an unchanged file
read on `update_links` says it again. A value the source's rules refuse
leaves them as they were (the part fails with the rule). The bodies (the
derived part) and `link_options` of a link in a row are read as any
derived part's.

## A design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or `config`
too, [Options](#options-of-a-linked-tree)) keeps the design's structure,
read only, so that its occurrence can be made Flexible
([Flexible subassemblies](assemblies.md#flexible-subassemblies))
and moves as a flexible copy does:

- **The linked component** holds the bodies of the design's root as its
  base feature (the link's `feature`; it may hold none, as the root of an
  assembly often has no bodies of its own: the base feature's
  `linked_tree` is then true), and the design's mount frames (below).

- **Each component of the design** becomes a component of its own, named
  as in the design (made unique), holding the component's own visible
  bodies as a base feature (`linked_tree`, in its own coordinates), with
  the materials and appearances the design gives them. Each occurrence of
  the design is placed where the design places it at its marker (in the
  linked component, or in another of these components), grounded,
  shown and see-through as there; a flexible one keeps its values.

- **The design's joints, as-built joints and rigid groups** come along as
  features of the components they belong to (a joint of the design's root
  is one of the linked component), named as in the design where the name
  is free. A joint's origins are fixed planes at the frames the design
  gives them (`{"origin", "normal", "x_axis"}` on the same occurrence
  path), its offset, angle, limits and position numbers: nothing of it
  depends on the design's history. Relationships that do not hold in the
  design and suppressed or rolled-back ones are left out.

- **More read-only relationships.** Constraint sets are copied when each
  reference can be represented by a fixed point, axis or plane. Sets that
  require cylinders, spheres or circles are left out because the fixed
  references carry no radii or curve kinds. Motion links with numeric
  coupling sizes whose both joints come along are copied and follow the
  remapped joints (their uids kept on update, read only, removed when
  gone), so that they move with them, also in a flexible occurrence.
  Picked sizes and cam profiles depend on source topology and are left
  out. Machined occurrences are shown with their component's plain bodies.

- **Mount frames ride on their parts.** Each mount frame of one of the
  design's components goes on the component made for that one: a joint
  origin there, on a fixed plane at the frame in that component's
  coordinates, with its `mount` ([Mount frames](#mount-frames)). The
  insert's `frames` name it with its occurrence through the part
  (`Cylinder:1/Rod:1`), and a placement by such a frame joins that path.
  So what is joined to the frame follows the part when the design's joints
  move it in a flexible occurrence (Drive Joint, a drag, Animate, a motion
  study): a rod clevis on a cylinder's rod end frame moves with the rod.
  The frames of the design's root stay the linked component's own; the
  order of the frames is the design's (Place Component's default is the
  first). Reading the design again (Update Link, other options, another
  version or row) moves each frame where it is: on the part made for its
  component, or, for a link whose frames are on the linked component, on
  the linked component at the root's frame. A frame whose part is not
  made (a part not chosen) stays the linked component's. Another insert
  of the same source in the same values (`reused`) lists the frames on its
  parts too. A flat link (a design without components, or linked as one
  body) keeps every frame on its component. This holds with options or
  without, for a file or a library part.

- **Read only.** Every one of these components is refused as the linked
  component is ("Key is part of Slider, which is linked from
  slider.mitcad; it changes only with that file"): activating it, adding
  or editing its features, `drive_joint` of their joints,
  `set_occurrence_transform`, `set_occurrence_grounded`, deleting an
  occurrence in it, and making an occurrence in it flexible. A drag moves
  a part of it only inside a flexible occurrence of the linked component,
  for that occurrence alone; otherwise it is refused. Shown and
  see-through stay this design's own. A sub-assembly of it is edited in
  place through its design ([Edit in Place](#edit-in-place)).

- **Flexible.** The linked component has components in it, so its
  occurrence can be made flexible (`set_occurrence_flexible`): the
  design's joints then move in the parent for it alone (`drive_joint` with
  `occurrence`, drags, Animate, motion study keys with `occurrence`:
  [Motion study keys for a flexible
  occurrence](#motion-study-keys-for-a-flexible-occurrence)), and the
  parent's joints may join the design's parts (`"occurrence": "O1/O3"`).
  A new occurrence starts Flexible when its mechanism can move
  ([below](#a-new-linked-subassembly-starts-flexible)).

- **Read again** (`update_link`, `update_links`, opening the design):
  everything is updated in place: the bodies, the occurrences'
  placements and grounding, the joints (whose uids stay, so that a
  flexible occurrence keeps its own values of them, within their new
  limits), and a component renamed in the design is renamed. New
  components, occurrences and joints come in. Those the design no longer
  has go, with the features that depend on them, but a part that a
  feature of this design uses (a joint of the parent on it) stays where
  it was with its saved bodies and the line "Key:1 is no longer in
  slider.mitcad; it stays where it was, as this design uses it". A
  flexible occurrence's own values of a joint gone are dropped with the
  line "Slider:1: its own value of Joint1 is dropped, as slider.mitcad no
  longer has the joint". The lines are `update_link`'s `messages` (load
  warnings for `update_links`).

- **At rest.** The design is read with its joints at rest: each free
  motion at its rest value, else at 0 within its limits (the lower limit
  when 0 is below it, the upper when above), the joint's drive
  (`position`) left out and the value written as `start`; an as-built
  joint is held at its rest value or that limit. The placements, frames
  and motion link values read are those of that pose, so that a drive or
  a drag saved in the file moves no link. A flexible occurrence's own
  values still place it. A mechanism of the design (relationships joined
  through the occurrences they join, other than grounded ones and those a
  rigid group joins to one, and through motion links) with a joint,
  as-built joint, constraint set or motion link that does not hold at rest
  but holds as the file has it keeps its joints' drives and drags as the
  file has them: rest values that cannot hold together, such as a closed
  loop that cannot close with every free motion at rest, would otherwise
  leave those relationships out and the parts they place loose. The other
  mechanisms stay at rest. The read then has the line "Some joints of
  slider.mitcad do not hold together at their rest values, so they keep
  the positions the file was saved with; give them rest values at which
  they hold together to bring them in at rest" (`update_link`'s
  `messages`). A display envelope is made of the same pose.

- **Order.** Read again, the joints, rigid groups, constraint sets and
  motion links made for the design keep the order of the design's
  timeline: one the design added goes just after the one before it
  (before the features this design added after the link), and one that
  stands after the next one here (moved earlier in the design) goes just
  before that one, unless it would pass a feature it uses. A rigid group
  joins its members for the joints after it only, so a group the design
  added before its joints holds its members for them here too. (A group
  with its members' placements recorded also puts them back together
  where the joints before it moved them apart; the read keeps that
  record.)

- **Visibility by condition.** An occurrence the design shows by a
  condition (`visible_when`) takes the condition's visibility each time
  the design is read; the others keep the visibility this design gives
  them.

- **The flat form.** A design without components, chosen parts
  ([Linked parts of a design](#linked-parts-of-a-design)), designs without
  components linked with options, library parts (but those whose
  components are joined, [Joints inside a library
  design](assemblies.md#joints-in-library-designs)) and
  a link whose design file records no `tree` keep the design's bodies as
  one base feature, also when they are read again; chosen parts made whole
  again by `set_link_parts` with `null` stay flat too.

### A design linked with its components > Options of a linked tree

With `parameters` (values of the design's user parameters, expressions of
**this** design's parameters or constants) or `config` (a row; alone it is
`parameters: {}`) the design is kept as a source in `library_sources` (as
a design linked with options without components is) and read configured:
its row, the values, the cascade of its rules (constants move, `moves`), a
closed table's row setting its other parameters, its bindings settled;
then read as above. The link's `tree.options` records `source`, `config`
(null: the default row), `parameters` (option → expression text, after
the cascade's moves; a number given is written in the parameter's unit,
`450 mm`), `values` (the values they had, numbers as mm or rad, texts as
they are) and `error` (null, or why the design is not read in the values
now). The first component of a file is named after it (`slide`); an
insert of the same file (the same link path) in the same `config` and
`parameters` texts places another occurrence of that component; other
options make a new component named after the row (`slide (L450)`, made
unique). A copy with options is refused. Chosen parts with options, and
`set_link_parts` of a design linked with options, are read in the options
([Chosen parts in a preset](#chosen-parts-in-a-preset)).

- `set_component_parameters` (`component`, `parameters` with null
  dropping a value, so that the row's holds, no error when there is
  none; `config`) configures the kept source again (a design linked
  without options reads its file and keeps it) and updates the tree in
  place as Update Link does: uids stay, so a flexible occurrence's own
  values stay within the new limits and joints of this design on its parts
  hold. One undo step, `Change Options of slide`; the answer as for a
  derived part, `part` being the linked component's base feature. Values
  that no row of a closed table has together are refused ([Options of
  inserted components](parameters.md#options-of-inserted-components), "The
  rows of a closed table").

- **Cut to length.** A library design whose components are joined by
  joints (a piano hinge, a rail with its carriage) and that the manifest
  cuts to length (`build.length`) has its length as an option even when
  the design at its version has none, with the manifest's `min` and `max`
  as its limits, as a single part has ([Parts cut to
  length](#parts-cut-to-length)): for `insert_component` with `library`
  and `parameters`, `set_component_parameters` (Edit Options),
  `update_library_parts` (another version or row), an edit of a parameter
  the options are bound to, `set_occurrence_parameters`, the component's
  options (`component_options`) and the `configure` query, and Show as
  Envelope in its options. So a hinge inserted with `L` = 360 mm is named
  and designated by its length (`Piano hinge L=360`), its options offer `L`
  from the shortest to the longest, and another option changed keeps the
  length. A design with the option, a design not cut to length and a
  design file linked with options (which has no manifest) are read as they
  are. The parts library has no design with components up to 2.13.0, and
  the butt hinge after it is not cut to length; a library of one's own may
  have one that is. Code:
  `core/model/src/document/link_tree_options.rs`,
  `core/model/src/document/component_options.rs` (`insert_library_read`),
  `core/model/src/document/component_reuse.rs`. Test:
  `core/model-tests/links/src/cut_length_trees_5168_tests.rs`.

- **Queries.** The `components` query gives the linked component of a
  tree `link_options`: `config`, `parameters`, `row` (the row its values
  match, null when none), `closed` (whether the source's rows are its only
  combinations; an open table's rows are presets) and `error`; null for a
  tree without options. A design file without components linked with
  options gives the same `link_options` when it was linked in a row or its
  source has rows ([Rows of a design without
  components](assemblies.md#rows-of-a-design-without-components)).
  `configure` with `component` (and an optional `config` to try),
  `library_parts`' and `parts_list`'s `options` give its options as a
  derived part's (`part` its base feature). `link_parts` gives a file's
  `rows` and `default_row`. `links` gives it `options` true.

### A design linked with its components > A new linked subassembly starts Flexible

`insert_component` with `link` (its default) of a design with
components, with or without `config` and `parameters`, and another
placement of a linked component the design already has in the same
options (`reused`), make the new occurrence Flexible when the mechanism it
keeps can move: a joint or as-built joint of the linked component, or of a
placement nested in it that the design makes flexible, that is not
suppressed (a row's suppression leaves it out of the link), has a free
motion that is not driven and whose limits leave it travel, and does not
join two parts the design holds fixed (grounded, the component's own
bodies, or tied to those or to each other by a rigid group). Otherwise,
and for a copy, a flat link (chosen parts, a design without components)
and a library part, the occurrence is rigid. The default is part of the
insert's undo step (`Insert <file>`), so one undo takes the occurrence and
its state away; nested placements keep the states the design gives them.
Nothing sets it later: existing occurrences, opening a design,
`update_link`, `replace_component` (whose inserted occurrence goes) and
copies keep their own state, and `set_occurrence_flexible` with `false`
keeps a new placement rigid through saving, reopening and updating the
link. The answer of `insert_component` does not say it; the `components`
query's `flexible` of the occurrence and the `joints` query's `flexible`
entry show it.

## Convert to Features

**What it makes**, at the part's place in the timeline:

- The source's features copied as Paste New copies them (new uids, the
  source's names as they are, as every history copy keeps them; the
  sketches keep their curve ids), evaluated with the part's row: the
  section sketch and its extrusion. The part's `parameters` stand for the
  source's parameters of the same names: the extrusion's distance is the
  very parameter the part's length was (a parameter a
  [`bound_length`](build.md#bound_length) drives keeps driving it). A
  copied feature's own parameter whose expression only names one of the
  part's own parameters gives its slot to that parameter; the part's other
  own parameters go to the first new feature that uses them. The row's
  other parameters come along as user parameters, as Paste New brings a
  design's.

## Replace Component

| Command | Fields | Result |
|---|---|---|
| `replace_component` | `occurrence` (uid or path) or `component` (uid or name: its first occurrence); the replacement: `path` (a design file; or a STEP or IGES file, `.step`, `.stp`, `.iges`, `.igs` in any case, with `structure` for a STEP assembly; or a circuit board's `.kicad_pcb`), `library` (a library part, as `insert_component`'s, its row in `config`) or `with` (another component of the design, uid or name); `link` (a design file or library part: default true, linked, else copied with its history; a STEP or IGES file: false only; a board: true only); `parameters` (a design file or library part inserted with options, as `insert_component`'s: an open table's options); `modeled_threads` (a library part's, default false, [Modeled Threads](#modeled-threads-of-a-library-component)); `structure` (a STEP or IGES file only: `components`, the default, or `base`, as `import_file`'s); `all` (default true: every occurrence of the component; false: the one picked); `base` (the folder of relative paths; left out: the design file's); `name` (the inserted replacement's, checked as `insert_component`'s: in all occurrences it keeps its own instead of taking the old one's); `mount_setup` (a mounted component's replacement without a mount setup, [Replacing Build and mounted parts](#replacing-build-and-mounted-parts)) | `component` (the replacement), `name` (its name now), `replaced` (the old component), `removed` (true: it went, no occurrence of it was left), `occurrences` (those that place the replacement now), `references` (each origin or pick that named the old component's geometry, in timeline order: `feature`, `feature_name`, `slot` (a joint's `a`, `b`, `origin`, `from`, `to`, `row 2 (insert): a`, `origin 1`; a joint origin's direction `a: direction`; another feature's field, `projections 1`, `plane`, `bodies 2`), `matched` (`name`, `geometry`, `order`: a mount frame [paired by order](#how-mount-frames-are-paired), to be checked, or null: unmatched) and `message`, in words), `unmatched` (how many found no match), `inserted_name` (the replacement took the old component's name: the name it was inserted with, which `name` gives it; null otherwise, and when that name is only the old one numbered, `Bracket (1)`), `mount_setup_needed` (with `mount_setup: "later"`), `warnings`; with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message` |

- **The replacement.** A design file or library part is inserted as
  `insert_component` inserts it (a library part in its `config` row, with
  `parameters` an open table's options), its features moved before the
  old component's first feature, so that what joins to it comes after it.
  Another component of the design is used as it is, and must be made
  before the features that join to the old one (`New is made after Joint1
  on the timeline; move it before Joint1 first`).
  - **A STEP or IGES file** comes in as `import_file` with `wrap` brings
    it in (Import's New Component): a copy in a new component named after
    the file, placed in the active component, then put in the old one's
    places as a design is. `structure` says how a STEP assembly comes in.
    A STEP or IGES file is never linked: `link` left out or false; `link:
    true` is refused ("a STEP or IGES file comes in as a copy; it cannot
    be linked"). A changed file is not followed: replace the component
    again.
  - **A board** (`.kicad_pcb`) is linked as `insert_board` links it, read
    with the replaced component's board options (`board_options`) when it
    was a board, else with `insert_board`'s defaults; the link records the
    new path (relative to `base` as `insert_board` records it), so a board
    whose file moved is linked to it again. `link` left out or true;
    `link: false` is refused ("a circuit board stays linked to its file;
    it cannot come in as a copy").
  - What used the old component's geometry is re-pointed as for a design
    file (the old base feature read as the new one's, its faces by their
    names, else by place, else marked), with the same answer.

- **Refused**, with nothing changed: an occurrence of a linked design
  (it changes only with that file); a copy a Pattern at Points makes,
  with This one (`Bracket:3 is a copy a Pattern at Points makes; replace
  its source, or all its occurrences`); the component itself, the
  design's root, or a component of a linked design as the replacement; a
  replacement that holds the parent it would be placed in, or one inside
  the component it replaces in all its places; `parameters` with `with`,
  or with a STEP, IGES or board file (`options are for a design file or a
  library part, not for a STEP, IGES or circuit board file`); `structure`
  with any file but a STEP or IGES one; a pick without a counterpart that
  has to be marked while the replacement has no bodies, as the mark is on
  one of them (`Bracket_v2 has no bodies of its own for the joints on
  Bracket to stay on, marked, where it has nothing to match them`; the
  pattern a pattern of components follows needs none); a pick of a sketch or
  construction geometry without a counterpart in a field that takes none of
  the marks above (`Sweep3 uses a sketch or construction geometry of Bracket
  that Bracket_v2 has no counterpart for, where it cannot stay marked; edit
  it to use other geometry first`), which no profile, boundary, curve, path,
  line, plane or point is; and, in all occurrences, while a feature
  still uses the old component's geometry in a way none of the above
  re-points (`Bracket cannot be replaced in all its places while … use
  its geometry; edit them to use other geometry first`).

### Component libraries > Library parts

| Query | Fields | Result |
|---|---|---|
| `library_parts` | none | `parts`: per library component of the design, `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`); a component with options adds `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). Each BUILD source is an entry too ([Sources](build.md#sources)): `source`, `component` (null), `name`, `library` (the record: `library`, `url`, `rev`, `component`, `label`, ...), `url`, `rev`, `label`, `designation` (the pattern), `build`, `supplier`, `part_number`, `supplier_url`, `config` (null), `version` and `uses` (the derived parts) |
| `installed_libraries` | none, or any of `search` (words: each is in the component's name, id or category or its library's name or id, in any case), `library` (id or name), `category`, `offset`, `limit` (default 50), `detail` | `libraries`: each library on this computer at its newest version, never fetched: `id`, `name`, `url`, `rev`, `label`, `license`, `access` ([Libraries for subscribers](#libraries-for-subscribers)). Without fields each has `component_count` and `categories` (`{category: number of components}`), no components. With any field, the libraries that have some of the components asked for, each with those `components` (`id`, `name`, `category`, `configurable`; with `detail` true also `options`, `published`, `rows`, `default_row`, `threads`). `total`: all the components that match; `offset`; `hint`: how to ask for more, in words |

### Component libraries > Parts cut to length

A library component cut to length (its manifest's `build.length`,
`docs/libraries.md`) has its length as an option of its design's
configuration table (the parts library writes it so from 2.12.0 on). A
version without it (2.11.0 and older: a rod or profile with no table, a
timber board or steel tube with a closed table of sizes without the
length) is read with the length an option all the same, as the later
versions write it:

- The option is `build.length.parameter` (`L` when left out), when it is a
  user length parameter of the design that the table neither has as an
  option nor sets in its rows or other `parameters` (a rail's stock rows
  choose the length already). An open table, or none, takes it as one more
  option; a closed table of sizes as an open option (`open`) beside its
  rows.

### Component libraries > Library designs of several parts

- **One component per part.** A linked `insert_component` of such a
  design makes a component of each part, or of the one `library.part`
  names (its id): Insert from Library offers every part or one part alone
  (app/COMMANDS.md, "A design of several parts"). Each component is made
  by a derived part of the one library source the design keeps, with the
  part's bodies only (`derived_part`'s `bodies`), the same row and the
  same options (the insert's `parameters`, none when left out). Each is
  named after the whole and the part (`Carry case Lid`); its designation
  likewise. A part the design does not have is refused with the parts it
  has; so is a `part` of a design without parts.

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked with options** (`parameters`, [Options of inserted
  components](parameters.md#options-of-inserted-components)): the derived
  part's bodies take what the source design, in the part's row and
  values, gives them, by the same rules: when it is inserted, when its
  source is read again (`update_library_parts` with another version or
  row, `update_links` and `update_link` for a linked file that changed)
  and when `set_component_parameters` changes its row. To know which
  bodies the source shows, its design is evaluated once more then, unless
  it gives no body a material, an appearance or a grain direction. What it gave each body is
  recorded on the component's link (`given`); a body whose material or
  appearance was set by hand, or by a binding, keeps it. Changed values
  alone, given with `set_component_parameters` or by a parameter of this
  design that a value uses, read them again in the edit's undo step when
  the source then shows other bodies, when it binds a body's
  appearance or material, or a face's appearance, to an expression of its
  parameters (a library screw's Finish) or paints faces, or when a body of
  it has a grain direction and it places components, which a value may turn. A copy has the
  design's own parameters and takes no options (`"link": false` with
  `parameters` is refused); it brings its materials as every copy does.

- **Linked in a row** (a library part with `config`, no `parameters`):
  the design is read with the row's values and its bindings settled, as
  a part with options is: a body's appearance or
  material bound to an option shows the row's (a screw's row of another
  finish), and a feature suppressed by a condition of an option follows
  the row (a pan head screw's other drives). The same when
  `update_library_parts` takes it to another row or version.

### Component libraries > Library rows' standards, suppliers

- **`insert_component`** takes the library's `standard` (`{"id", "url",
  "rev", "component", "config", "standard": "DIN 912"}`): the part is
  named by it when its row has it. The component's `library` records
  `standard` (the standard it is named by) and `supplier_parts` (its
  row's articles, with the suppliers' names); `update_library_parts`
  keeps the standard where the new row has it. A part with options
  (inserted with `parameters`, or changed by `set_component_parameters`)
  records the standard and the articles of the row its values match; no
  articles when they match no row.

## Mount frames

  `standard` is one of the feature's; `size` (the ring's or the key's
  size) and `length` (a key's only) are optional. A part placed `at` any
  face of a groove, an edge of one or its frame `groove` is placed on that
  frame: a ring against the far wall, on the axis; a key on the keyway's
  bottom, x along the axis. Inserted with `link`, the options named are
  bound to the groove's own parameters (`"Size": "ring_size1"`), so the
  part follows the groove when the shaft changes; an option given in
  `parameters` stays as given, and a copy keeps the design's own values.
  Without `frame`, the frame made for the groove's standard is taken.
  `size` `by_diameter` ([Placing on a hole
  frame](#placing-on-a-hole-frame)) changes nothing there: the groove
  gives the size. A groove of another standard is refused in words, so is
  `flip`. A part without such a frame, and a groove without a standard
  (`custom`), are placed as on any other face. The plan (`mount_preview`,
  `insert_component`'s `mount`) gives `groove`: `feature`, `name`,
  `standard`, `size` and `length` (mm; null without that option), or null
  elsewhere; the preview shows the part in the groove's size.

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `system` (a grid's) or `systems` (a foot's), as the names they are now, `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design; inside a flexible occurrence where its joints stand now, [Frames in flexible occurrences](#frames-in-flexible-occurrences)) |
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `show_origins` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options); `looks` (true: also what its bodies show, [What a placed part shows](#what-a-placed-part-shows)); `sizes` (true: also `sizes`, the frames whose size a hole can choose, [Placing on a hole frame](#placing-on-a-hole-frame)); `modeled_threads` (a library's component: as the insert has it, [Modeled Threads](#modeled-threads-of-a-library-component)); `properties` (true: also `volume`, of its bodies together, mm³) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options; a grid's `system` and a foot's `systems`); with `mount` what the placement would do: `frame` (with `frame_choice`, why it was taken, when that was asked for: [The frame that fits](#the-frame-that-fits)), `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), `edge` (an edge placement, [Edge to edge](#edge-to-edge); null for any other), `zones` (a foot aimed at a grid, also when refused: [A foot's cells and the grid's zones](#a-foots-cells-and-the-grids-zones)), or `problems` with the refusal (a part too tall for the grid's `height` too); with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message`; nothing changes |

## Linked parameter of a driven dimension

A design linked for its sketches (a design of common parameters,
[skeletons](solid-features.md#linked-designs-without-bodies)) brings its
sketches in as fixed geometry, without their dimensions. A driven dimension
that measures a circle or an arc projected from one of them with Projection
Link on names the parameter that drives that curve in the linked design:
the `parameters` query gives its row
`source_parameter` (the parameter's exact name there) and
`source_component` (the linked component's name), and Edit Parameters
shows `from <name>` beside the local name, in TextSecondary, with the
whole text in the Name cell's tooltip (`d1 measures Tube_Diameter of the
linked component Common`). The local name stays the parameter's; only it
is renamed, and the dimension's value, expression and comment are as
before.

```json
{"query": "parameters"}
```

- **While a formula is built.** The
  formula fields read the same two fields: an expression field's
  suggestions and fx list, Edit Formula's completions and the view's
  dimension labels show `from <name>` after the local name, and the help of
  a reference already in a formula (the field's tooltip, Edit Formula's
  inspected part) adds the sentence. A reference is the `formula_help`
  answer's `selection` when that is exactly one of its `tokens` of kind
  `name` (a `LET`'s own name is `local`), looked up by that name in the
  `parameters` answer, never by value. Only the local name is put into the
  formula ([app/COMMANDS.md](../../../../app/COMMANDS.md#linked-parameters-while-a-formula-is-typed-mitcad5898)).

Code: `core/model/src/document/link_parameter_names.rs`
(`source_dimensions`, `Document::linked_source_parameters`,
`read_link_source_dimensions`), `document/link_references.rs`
(`reference_read`, `plan_reference_update`), `assembly.rs`
(`SourceDimension`), the `parameters` query in `core/model-api/src/lib.rs`,
`app/browser/ParametersDialog.cpp` (`NameDelegate::paint`, `addRow`) and
`app/browser/ParameterColumns.cpp` (`widestCellText` counts the text in).
Tests: `core/model-tests/links/src/skeleton_links_3537_tests.rs`
(`a_skeleton_drives_a_part_and_an_assembly_through_updates_and_reopening`:
two parameters of equal values each by its own name, a local circle of the
same size by nothing, a rename and Update Link with its undo, save and
reopen, Projection Link off and on, a circle the design lost), the app.unit test `parameterColumnsTests`
(`sourceTextTests`) and the UI test
`tools/ui-parameter-linked-source-reported-test.sh` (both layouts).

## Placing on a hole frame

**The size by the hole.** `size` chooses the size of the component from the
hole it goes into. Left out, nothing is chosen. The two values choose the
same size and differ where there is none:

| `size` | When no size fits |
|---|---|
| `"by_diameter"` | the placement is refused in words |
| `"by_hole"` | the size stays as `config` and `parameters` say, the placement goes on, and the answer's `size_problem` says why. A component whose size no hole can choose is placed as without `size` |

Only the option that sets the size changes: the length and the material
asked for in `config` or `parameters` stay. In a closed table that is a row,
in an open one a listed value of the option. The words, of the refusal and
of `size_problem`:

| Message | When |
|---|---|
| `no size of Pin fits the hole, which is 7 mm in diameter` | no size has such a diameter |
| `no size of Screw fits the hole's thread M6x0.75` | no size has that thread, its pitch included |
| `no size of Elbow fits the round end, which is 30 mm in diameter`, `no size of Elbow fits the round end's thread G 2` | the same of a component that goes onto a round end (the two below say `round end` there too) |
| `Pin has a size for this hole, but not with the other options chosen: change them or choose the size` | the size is there, not in the length asked for (or a rule forbids it) |
| `more than one size of Pin fits this hole: choose the size` | several rows with the size and the other options asked for; of a screw the table's first is taken |
| `the hole's diameter is not known, so By Diameter cannot choose a size: click the hole's rim or choose the size` | the frame gives no `diameter` and no wall or rim was picked; as `size_problem`: `The hole's diameter is not known, so the size stays: click the hole's rim or choose the size.` |
| `Pin does not give its diameter, so By Diameter cannot choose its size: choose the size` | the component's own frame has no `diameter` and no thread; a refusal only |
| `By Diameter sizes a component that goes into a hole, and Hub does not go into one by this mount frame` | the frame it is placed by is no `shaft` and has no thread and no `diameter`; a refusal only |

## A linked skeleton's parameters

A design linked as a
[skeleton](solid-features.md#linked-designs-without-bodies)
(linked whole for its sketches and construction geometry, with bodies or
without) gives its user parameters to the design that links it: one set of
values for every design made around it. They are parameters of the kind
`linked`, used by name as the design's own are: in features, sketch
dimensions, user parameters, options of other components (`parameters` of
`insert_component`) and `{param:Width}` in properties and drawing texts.

```json
{"query": "parameters"}
```

Code: `core/model/src/document/linked_parameters.rs`; the reads in
`link_updates.rs`, `components.rs`, `edit_in_place.rs` and
`replace_component.rs`; the numbers saved files have had
(`document/parameter_numbers.rs`) and those of a file another version
replaces (`file/parameter_numbers.rs`); `Parameters::follow_linked`
(`core/model-base/src/parameters.rs`); the `parameters` query in
`core/model-api/src/lib.rs`; Edit Parameters
([app/COMMANDS.md](../../../../app/COMMANDS.md#edit-parameters-a-linked-skeletons-parameters-mitcad6566)).
Tests: `core/model-tests/links/src/skeleton_parameters_6566_tests.rs`,
`skeleton_parameter_renames_6874_tests.rs` beside it (names given to other
parameters), `skeleton_parameter_undo_6876_tests.rs` (undo after a save) and
`skeleton_parameter_restore_6878_tests.rs` (an older version) there,
`core/vcs/src/tests/parameter_numbers_6878.rs`,
`core/model-tests/cam/src/pattern_parameters_6686_tests.rs`
(toolpaths kept over a swap), the app.unit tests of the suggestions and the sort, and
`tools/ui-parameters-linked-group-test.sh` (both layouts).

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

## Parameter tables on drawings

- `parameter_table`: which parameters it lists; what is given changes.
  - `rows`: `user` (default: the user parameters, a linked design's among
    them, as Edit Parameters lists them), `published` (those published in
    Edit Parameters; `favorites` is read as its other name), `all` (the
    model's own, `d1`, …, too) or `chosen`.
  - `parameters`: the chosen parameters' names, all of them. A name the
    design does not have is refused. Given to `add_drawing_annotation`
    without `rows`, they are the rows. Kept while `rows` is another one.

The `drawing` query lists it with `view` null, `parameter_table` (`rows`,
`parameters`), `table`, `columns`, `available` (each `column`, `header`,
`default_header`), `sort`, `rows` (how many), `cells` (a row each),
`shown_title`, `default_title`, `grid`, `table_box` and `box`; its `label`
is its rows, `no parameters` for none. A sheet template's `table_formats`
keeps its look as `parameter_table` ([Table formats kept in the sheet
template](#table-formats-kept-in-the-sheet-template)); which parameters are
listed stays each table's own.

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`), the
`verdict` of all its designs ([Import reports](#import-reports)) and
`report`, per design (`report.designs[]`):

- `parameters` (imported, as values, renamed, skipped, mismatched);

#### Import and export > FreeCAD import (.FCStd) > The FreeCAD import's result

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `parameters`: per parameter `name`, `source`, `object` and its `cell`,
  `property` or `constraint`, `describe`, FreeCAD's expression
  `freecad`, MitCad's `expression`, `value`, `freecad_value`, `outcome`
  (`parameter`, `value`, `mismatched`, `skipped`) and `note`;

#### Import and export > .ipt import > Options and result of the .ipt import

With the history the report adds `history` (true), `parameters` (the
definitions segment's parameter records: `records`, `model`, `user`,
`outside` (not the part's: annotations, reference dimensions, features'
own tables), `internal` (`RDxVar<n>`), `unread`), `expressions`
(`translated`, `agree`: evaluated to the stored value, `differ`,
`not_translated`, `computed` (parameters whose value the model computes,
not their expression: the stored value comes in), each `name: why`),
`features` (items with a history state), `features_with_states` (of
them, those whose state the history has), `counts` (items per outcome),
`design` (the importer's report: `items`, `parameters`, `history`,
`bodies`, `warnings`, as for `import_f3d`), `design_text` (its text),
`replayed` (false when the hang watchdog gave up on the replay outside
its items, so that the stored bodies came in without the timeline) and
`seconds` {`read`, `import`}.

### Import and export > .iam import

The command's result: `file`, `occurrences` (placed) and `report`:
`format` (`iam`), `release`, `units`, `unit_code`; `occurrences` (counts:
`placed`, `suppressed`, `hidden`, `of_missing_files`, `not_placed`,
`without_file`, `without_placement`, `copied`, `not_rigid`: a placement
that is not finite or flattens space, placed at the origin); `parts`
(part files: `files`, `imported`, `missing`, `failed`,
`identity_confirmed`, `identity_differs`, `replayed`, `as_bodies`,
`copied_after_replay` (members of `as_bodies` whose only placements are
copies of replayed bodies); `without_geometry`: parts whose files hold
no bodies, `without_geometry_reported`: of them those an assembly's
translation report says something of, `bodies_not_found`: parts whose
result lists bodies not found); `history` (the option); `light_bulbs`
(totals over the replayed part definitions, each counted once regardless
of the number of occurrences; `sketches_shown` / `sketches_shown_in_file`
and `construction_shown` / `construction_shown_in_file`: of the items
whose light bulb the file tells, those shown after the import and those
the file shows, `differ_from_file`: those that differ; `copied` and
`copies_differ`: the parts' sketches and construction features copied
into the assembly's components, and of them those shown or hidden
otherwise than in the part); `assemblies` (sub-assembly files);
`resolution` (files per way they were found); `files` (each: `saved`,
`path`, `found` (`as saved`, `relative to the assembly`, `by the saved
path's tail`, `by name`, `as chosen`, `in a searched folder`,
`missing`), `found_by` (the same as a key: `saved`, `relative`, `tail`,
`folder_tree`, `chosen`, `searched`, `missing`), `search_path` (the
folder of `search_paths` it was found in), `kind`, `status`,
`identity`, `occurrences`, `component`, `translation` (what the
translation report of an assembly converted from another format says of
a part without geometry), and for parts `part`: the part import's
`bodies`, `solids`, `valid`, `not_built`, `history` (the part's design
was read), `outcome` (`replayed`: its design replayed and copied into
the component; `bodies`: placed without its design history),
`copied_after_replay` (true when only mirrored or scaled copies of
replayed geometry were placed, omitted otherwise), `reason` (why
`bodies`: the placements mirror or scale the part, `the stored bodies
chosen` without `history`, `the part has no design history`, `the replay
failed: <error>`, `the replay hung: <notes>`; null when replayed),
`items` (the replay's timeline items), `verified` (of them, those
checked against the part's history), `parameters` (made), `counts`
(items per outcome), `features`, `hangs` (the watchdog's notes),
`warnings` (how many), `units`, `material`, `geometry` (as
`import_ipt`'s), `light_bulbs` (as `import_ipt`'s, for replayed part
definitions), `seconds`); `display`, `boxes`, `centers` (each
`compared`, `agree`, `worst` in mm, `failures`); `pass` (every display
and range box check agrees); `occurrence_list` (each placed or
suppressed occurrence with its path name, `file` index, `occurrence`
uid, `grounded`, `hidden`, `copied`, `checks`); `warnings`; `seconds`.

### BUILD: profile assemblies > Sources

The parts list (`parts_list`) has `supplier`, `part_number` and
`supplier_url` in every row: a BUILD part's from its source (the row's
own `part_number` first) and its designation with its values. Its
`supplier_parts` are the articles of the row its values match, whether the
row was chosen by `config` or by an option in `parameters`, also after
`build_edit`; none when they match no row (a length that is no row's). An
inserted library part's are as the library gave them when it was inserted
(a component's `library` record keeps them). A configuration row may
have its own `part_number` and `supplier_url`.

### BUILD: profile assemblies > derived_part

The first body of a placed part's component (named `Part<n>`). To make
it, the model:

1. evaluates the source's design with the configuration row `config`
   (the source's default when left out) and `parameters` set ({the
   source's user parameter: a [value](core.md#values)}; a cut-to-length part
   always lists its length parameter); in a closed table an option in
   `parameters` chooses the row, with the row's other parameters ([Options
   of inserted components](parameters.md#options-of-inserted-components),
   "The rows of a closed table");

A library part or a linked design inserted with options
(`insert_component` with `parameters`) is a derived part too: its
component is linked, `link.feature` the derived part, and the source's
rules hold for its values ([Options of inserted
components](parameters.md#options-of-inserted-components)).

- **Values** (`parameters`): each a number in the source parameter's
  unit (a length in mm, an angle in rad), a text (a text option's,
  `'Black'`) or any expression of the design's parameters. A value bound
  to the design's parameters is never moved by the source's rules; a
  constant the rules do not allow is moved, with a warning. A length
  outside the `build` block's limits is a warning of the feature (the
  BUILD commands refuse it).

- **Editing.**
  - The component can be activated and given features like any other
    component: a sketch on `F7:part(...)` and a hole, a cut.
  - Paste New copies the derived part with its own `parameters`. Move to
    Component, of its bodies and of its occurrence (another parent), keeps
    it.
  - Convert to Features (`convert_derived_part`) replaces it
    with its source's own features, every reference to it rewritten
    ([Convert to Features](linked-designs.md#convert-to-features)).
  - Results are cached by the source's digest, the row, the parameters'
    values and the ends; they are not kept in the result store (the
    source is evaluated again when the design opens).

### BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config", "parameters"}`, or `{"source": "S1", "config", "parameters"}` to reuse a source, or `{"section": {"sketch", "region"}}`, a sketch's closed region as the section, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section); `part.parameters`, {option: expression}, beside `part.config`: the command's own `parameters` win for a name in both, and the cut length is `length`'s; an option of a closed table in either chooses its row as `config` does, and values no row has together are refused), `at` (below: where it goes; `at.place` `parallel`: [Profiles in parallel](#profiles-in-parallel)), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, [Length to a face](#length-to-a-face), or `{"match": "target"}` in parallel; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none on a square corner, `shared` on a corner at another angle at offset 0; every cut keeps the lengths as long points and a shared one makes the outer corners meet; *Mitres* below), `tilt` (on a side: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt* below), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; [Drags and travel limits](#drags-and-travel-limits)), `to` and `lie` (a member by two points, [Members by two points](#members-by-two-points)), `along` (a member along an edge, [Members along an edge](#members-along-an-edge)), `lines` (a member along each sketch line, [Along sketch lines](#along-sketch-lines)), `spacing` (a set of members, with `spacing.fastener` and `spacing.fastener_count`: [Spacing sets](#spacing-sets), [BUILD: choosing and swapping fasteners](#build-choosing-and-swapping-fasteners)), `grade` (a member's own grade, [Lists](#lists)), `connection` and `both_ends` (how it is joined to the profile it meets, [Connections](#connections)) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `part` and `mounts` (its derived part and that part's mount frames), `axis` and for a lying part `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge` or `lines`); a set adds `set`, `count` and `fasteners`, sketch lines `members`, `count` and `frame` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Place <designation>` (a set's `Place <designation> x<count>`, sketch lines' `Place <part> along sketch lines: <n>`) |
| `build_edit` | `part` with `component` or `components` (placed profiles made from another part, [Another part for placed profiles](#another-part-for-placed-profiles)); or `component`, and any of `at.offset`, `at.from` (on a side or a rail: `a`, `b` or `middle`, on a side `gap`; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `at.across` (in parallel, [Profiles in parallel](#profiles-in-parallel)), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets; a slot connector: its legs swapped, [A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)), `slot` (a slot connector's slot, on its own with `flip`), `fasteners` (a connector's, on its own: [A connector's fasteners off and on](#a-connectors-fasteners-off-and-on)), `length` (a value detaches, a `bind` binds, `{"match": "target"}` in parallel), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point), `tilt` (a part on a side: its tilt again, its ends recut; 0 squares it), `config`, `parameters` (an option of a closed table chooses its row as `config` does: the part's own values that go with the row it leaves are the new row's), `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, *Ends that meet* below), `limits` (a part that slides on another: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, [Joint conditions](#joint-conditions)), `to`, `at.point` and `lie` (a member by two points, placed anew from them, [Members by two points](#members-by-two-points)), `along` and `lie` (a member along an edge or a sketch line, [Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `spacing` (a whole set laid out anew, [Spacing sets](#spacing-sets)), `frame` (a whole timber frame laid out anew, [BUILD: timber frames](#build-timber-frames)), `set`, `part` and `corners` (every member of a frame along sketch lines at once, `corners` every joint of it treated anew; another part for a member along a sketch line or an edge, [A frame along sketch lines](#a-frame-along-sketch-lines)), `connection` (with `set`: how every joint of such a frame is joined, null for none, [Connections](#connections)), `cuts` (`"refit"`: its joinery cut anew, [Joinery](#joinery)), `grade` (text; null clears), `grain` (a panel's: `width`, `height` or null, [Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` (a panel's, [A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)) | `changed` (`offset`, `from`, `rotate`, `flip`, `slot`, `fasteners`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`, `along`, `lie`, `across`, `spacing`, `frame`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); a set's edit adds `set` and `count`, a frame's answers as `build_frame`, a frame along sketch lines' adds `frame` and, when its `corners` could not make a joint as asked, `warnings` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step ([A part's automatic name](#a-parts-automatic-name)) |
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name`; a slot connector's `flip` and `slot` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); a wood fastener's `count` ([Wood fasteners](#wood-fasteners)); an outer connector's `side` and, for a post base instead of `junction`, `end` ([Brackets, hangers and post bases](#brackets-hangers-and-post-bases)); `joint` instead of `part` ([Joinery](#joinery)); `connection` instead of `part`, `junctions`, `replace` and `disconnect` ([Connections](#connections)) | `component`, `occurrence`, `part`, `mounts`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); fasteners that still touch each other: `clashes` ([Connector fasteners kept clear](#connector-fasteners-kept-clear)); with `slot` `each` also `members` and `count`; with `joint` `component` null, `features` and `cuts`; undo step `Connect <designation>` (joinery's `Connect <kind>`) |
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles, *Panels* below; a member's face for a sheet), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name`, `faces` (a sheet's further faces, [Sheets on a face](#sheets-on-a-face)) | `component`, `occurrence`, `part`, `mounts`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |
| `build_remove` | `component`, `set` (true: every member of its spacing set, timber frame or frame along sketch lines, [A frame along sketch lines](#a-frame-along-sketch-lines), with their fasteners) | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, with what is joined to it, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped; the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each ([Joint conditions](#joint-conditions)); the cuts `with` it go out of the other members ([Joinery](#joinery)); an inward end cap removed alone gives its member its length back ([End caps](#end-caps)); undo step `Remove <name>`, which brings all back |
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed (records without `rule: 2`), placed by the current one (*Where a connector goes* below), and the fasteners of the current rule held by a mount frame the wrong way round, set right; undo step `Place connectors by the current rule`, none when nothing changes. Then the fasteners of a connector of the current rule that sit on a face frame its source lists hole frames for go into the holes ([A connector's fasteners in its holes](#a-connectors-fasteners-in-its-holes); undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning |

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **Kept**: each end's condition is its edge frame's `start_meets` or
  `end_meets` (*edge_frame*, below): the other member's sketch line and
  both sections across their lines. The edge frame works the end out
  from the lines at every recompute, so an end follows when the member
  it meets moves with its line, and each member keeps following its own
  line (its edge frame's offset, not a detached length). A member edited
  with `build_edit` (any edit but `joint` and `shared_mitre`: `along`,
  `rotate`, `flip`, and a size swap by `config` or `parameters` among
  them) gets its sections kept anew in the joints it is in, the others'
  included, in the edit's undo step: a T's stem at the
  near side of a member swapped to a wider size stops at its new near
  side, and one undo takes both back. Editing the derived part with
  `edit_feature` also refreshes the stored sections in the same undo
  step, and so does an edit of the sketch a member's section is a region
  of (*A sketch's region as a profile's section*). If an edit elsewhere
  leaves a stored section out of date, `build_end_meets` describes it in
  `joint.warning`.

### BUILD: profile assemblies > Profiles in parallel

**Editing.** `build_edit` of such a part takes `at.offset`, `at.from` (a
new From alone keeps it where it is), `at.across` (`middle`, `slot`),
`rotate` (quarter turns), `length` (a value, or `{"match": "target"}`),
`config` and `parameters`: the part is placed anew on the same side with
what changed (its joint and its derived part edited), in one undo step
(`Edit <name>`; `changed` lists `offset`, `from`, `across`, `rotate`,
`length`, `config`, `parameters`). `flip`, `tilt`, `to`, `lie`,
`at.point` and a bound length are refused; `ends`, `machining`, `cuts`,
`grade` and `limits` go in a `build_edit` of their own (as for any part).
`at.across` and `{"match": "target"}` on a part that is not placed in
parallel are refused.

### BUILD: profile assemblies > A part's automatic name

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

### BUILD: timber construction > Members along an edge

`build_place` takes `along`: a member laid along a straight edge, lying
on a face beside it (a batten along a plate's edge, flush with it):

- **Editing** (`build_edit`): `along` (`{"occurrence", "edge", "face",
  "inset", "start", "end", "lift"}`, each left out kept) changes the edge
  frame; `lie` turns the member; `config` changes its row. With any of
  them the joint's turn and the shift that keeps the member flush and on
  the face are worked out again for the lie and the row's section, and
  `parameters` and `ends` may come along; one undo step (`Edit <name>`),
  `changed` lists `along`, `lie`, `config`, `parameters`, `ends`. The
  edge, the face and the offsets are checked as when placing. `length`,
  `rotate`, `flip`, `at`, `tilt`, `machining`, `cuts`, `to` and `grade`
  are refused with them (edit them apart); `along` on a member not placed
  along an edge is refused.

## Casework

| Command | Fields | Result |
| --- | --- | --- |
| `add_casework` | `type` (`cabinet`, `box` or `drawer`), `width`, `depth`, `height` (outside; along x, y front to back, z), `thickness` (the panels'; default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's), `joint_depth` (the dados', rabbets' and grooves'; default a third of the thickness), `name` (its component's; default `Cabinet`, `Box` or `Drawer`, made free with ` (2)`), `component` (default true: in a component of its own, placed in the active one; false: in the active component), `material` (every panel's, as `set_body_material` takes it: `plywood_birch`, `wood_oak`, `mdf_raw`, ...), and the type's fields below; each size a number in mm or an expression | `type`, `component`, `occurrence` (null without a component of its own), `name`, `group`, `parameters` (field: the parameter's name), `panels` (`[{name, feature, body}]`), `joints` (`[{feature, kind, panel, into}]`), `grooves` (`[{feature, name}]`), `pins` (a cabinet's shelf-pin pattern), `slides` (a drawer's slide planes), `features` (every feature made, in order); undo step `Casework Cabinet` (`Box`, `Drawer`) |

### Casework > A cabinet's drawers

`add_casework`'s cabinet takes `drawers` (0 by default, at most 20),
drawers stacked in its opening instead of shelves and doors:

- **Parametric.** Changing the cabinet's size or the slide room sizes and
  moves every drawer and its joints again. The drawers' own parameters
  are not listed under the result's `parameters` (they follow the
  cabinet's).

## A frame along sketch lines

- **One edit.** `build_edit` with `set: true` on any member, or on the
  frame's own component (no `set` needed), gives every member `config`
  (another row), `part` (another part: `{source}` or a library reference
  as `build_place`'s, its row `config`) or `parameters`, in one undo step
  `Edit <frame>`. Each member is edited as one member's `part` or
  `config` edits it, below: it stays along its line with its alignment,
  turn and direction, its bound length and its joint's conditions
  (`start_meets`, `end_meets`, a shared miter's angles); once all of them
  changed, the joints keep their sections anew (a miter's outer corners
  meet at the new size, a T's stem stops at the new near side). A source
  no part uses any more goes in the same step, so no component, parts
  list row or source is left over. The answer: `changed` (`frame`, then
  `part`, `config`, `parameters`, `corners` as given) and `frame` (`name`,
  `lead`, `component`, `members`, `count`, `corners`). Refused in words,
  nothing changed: another field (edited on one member), no `part`,
  `config`, `parameters` or `corners`, a part that is no profile cut to
  length, a row a member's source does not have; `set` on a part in no
  such frame; a timber frame's `frame` on it.

- **Another part for one member.** `build_edit` with `part` on a member
  along a sketch line or an edge, alone, gives it that part: the derived
  part's source, row (`config`, else the one `part` names, else the
  source's default) and option values (the new part's defaults, then
  `parameters`), its length the bound length's under the new part's own
  name for it, its section's alignment and turn worked out anew; its
  automatic name follows the new designation. A part that is no profile
  cut to length is refused; another part is refused for a part not
  placed along a line or an edge. Derived Component's Row still changes
  one member's row.

## A sketch's region as a profile's section

- **The section.** One closed region of a sketch on a plane, with its
  holes (a hollow section stays hollow), as it is now: a key the sketch
  does not have (an open outline has no region), a region bounded by a
  face's edges, a sketch on a curved face and a 3D sketch are refused in
  words; `section` beside `library`, `component`, `source`, `config` or
  `parameters` is refused. Its bounding box is centred on the member's
  axis and the sketch's own x and y axes are the member's X and Y: zero
  rotation is the sketch's. `rotate`, `flip`, the offsets, Along sketch
  lines' `align` and every other placement field work from there as for
  a library's profile.

### A sketch's region as a profile's section > Connector fasteners kept clear

Which commands check, and what:

- all fasteners of the connector when one of them gets another size:
  `build_edit` of the fastener with `config` or `parameters`, and
  `build_swap_fasteners`;

## Text options of a placed part

A library part can have text options (Size `HEB 200`, Material
`Steel S355J2`; [parameters.md](parameters.md)). `build_place` takes them
in `part.parameters`, `build_edit` in `parameters`; everything that
depends on them follows, as in a component inserted with options
([Options of inserted
components](parameters.md#options-of-inserted-components)).

## Piping

- `build_piping_choices` with the fields of `build_piping`, or with
  `occurrence` and those of `build_piping_edit`: what can be chosen and
  what the choices come to; nothing changes and no library's design is
  read for it but the one placed on an ordinary body. `materials`;
  `joints` and `shapes` (`{"name", "possible"}`); `other_ends` (both, or
  empty when there is nothing to choose); `sizes`; `components`,
  `suppliers`, `standards` (a choice when there are several); `options`
  (`{"name", "values", "value"}`, in the order of the component's table,
  without those whose value follows from the others, such as the insertion
  depth of a reducer's small end); `connected_ends`; `choice` (the choices
  now, its `options` those given that hold) and `moved` (those that were not
  possible, `options` among them); a `component` in `by_hand` that does not
  fit the picked end stays in `choice` and is the first of `components`,
  before those that fit, with `picked` null and the reason in `problem` (one
  that is not in `by_hand` gives way to one that fits, as the panel goes on
  from end to end; one that other choices exclude is in `moved` and no
  longer in `by_hand`); `rotate` (`value`, its
  `step` and `fine` step, and `base`, where 0 is from the target's x axis
  about its z, radians); `depth` (`kind`: `gap`,
  `insertion_depth`, `root_gap`, `gasket`; `default`, `value`); `length`
  (`min`, `max`, `value`, `run`: it has a `to`, `from`: where along the
  target's z it counts from, and laid to an end that may be aside `aside`, mm
  off the axis, and `angles`, in its two joints); `allowed_angle` (`value` and
  `default`, for a pipe on a target); `modeled_threads` (on or off; null for a
  component without threads to model); `picked` (the component: `library`, `url`,
  `rev`, `component`, `name`, `access`, `config`, `shape`, `material`,
  `connected_end`, `options`: the values of all its options, `offered`: the
  version of its library that MitCad Cloud
  offers while the library is not on this computer, which
  `community_library_fetch` gets before it can be placed); `target` (`kind`: `end`, `round`, `flat`; an end as
  `build_piping_ends` gives it); `at` (the target's frame in the design);
  `insert` (the component as `mount_preview` and `insert_component` take
  it: `library`, `parameters`, `mount`; null when its library is not here);
  `problem` (why it cannot be placed, in words) and `notes`
  (`{"level", "message"}`: walls that differ as `warning`, a taper `R`
  thread in a parallel `G` one, which needs sealant, as `info`; only
  the warnings come in the `warnings` of the placing).

## Another part for placed profiles

`build_edit` with `part` makes placed profiles from another library part in
their places, one (`component`) or several at once (`components`), whatever
way they were placed:

- **Fields.** `part` is as `build_place`'s. `components` stands beside
  `component`, never with it, and takes `part`, `config` and `parameters`
  for all of them (without `part`: another row or other values of the parts
  they are made from). Any other field goes on one `component`; there it is
  edited after the part, in the same step.

- **What stays.** The components, their occurrences, their places in the
  timeline and their joints with their offsets, `from`, `rotate`, `flip`,
  `tilt` and `limits`; end cuts and shared miters, joint conditions,
  machining, end caps, `grade`; the length with the parameter or the
  expression that drives it; the component's own properties and a name you
  gave. An automatic name follows the new designation. The other options
  start from the new part's defaults, then take `parameters`.

The answer:

| Field | |
|---|---|
| `changed` | `part`, `config`, `parameters`, and what the other fields changed |
| `components` | each component: `component`, `name`, `changed`, `warnings` (a length outside the new part's limits, an option its rules moved) |
| `unmatched` | what has no counterpart: `feature`, `name`, `field` (which of its references; `length` for a bound length that no longer ends on anything) and `reason`, in words. The feature stays and fails until it is given other geometry; it is never moved to another face unasked |
| `warnings` | about what is on the profiles: a connector, a fastener or a cap whose `build` block does not list the new part's system stays where it is and is named here |

## Simulation: parameters and kept results

| Command | Fields | Result |
|---|---|---|
| `set_simulation_parameters` | `name`, `parameters` (names, at most 20, in place of those listed) | `parameters` |
| `change_simulation_parameters` | `name`, `values` (`{"Pitch": "160 mm"}`: a number in mm, radians or without a unit, or a text with units) | `changed` |
| `keep_simulation_result` | `name`, `result` (its name; the next free `Result 1` when left out) | `result` |
| `rename_simulation_result` | `name`, `result`, `new_name` | `result` |
| `delete_simulation_result` | `name`, `result` | |
| `use_simulation_values` | `name`, and either `result` or `step` (of the last range, from 1) | `changed` |
| `solve_simulation_range` | `name`, `parameters` (one or two of `{parameter, first, last, steps}`), `cache`, `gpu` (true) | as `simulation_range` |

| Query | Fields | Result |
|---|---|---|
| `simulation_parameters` | `study` | `parameters`: `name`, `value`, `text`, `min`, `max`, `problem` |
| `simulation_comparison` | `study` | `present`, `rows` and the columns below |
| `simulation_range_estimate` | `study`, `parameters`, `gpu` | `steps`, `seconds`, `note` |
| `simulation_range` | `study`, `best_by`, `goal` (`highest`, `lowest`) | `solved`, `current`, `ended`, `steps`, `range`, `rows`, `best` and the columns below |

- **The columns** of a comparison and of a range have one value for each row,
  null where a row has none: `parameters` (`name`, `values` in mm, radians or
  plain, `texts`, `differs`), `settings` (`name`, `unit`, `values`,
  `differs`), `settings_differ`, `numbers` (`name`, `unit`, `values`) and
  `curves` (`name`, `unit`, `over`, `over_unit`, `lines` of `{x, y}`).

#### 2D drafting > Dynamic blocks and external references > `drafting_dynamic_blocks`

- `blocks`: each dynamic block (its block record's extension dictionary
  has `ACAD_ENHANCEDBLOCK`, an `ACAD_EVALUATION_GRAPH`): `block`, `name`
  (its `AcDbDynamicBlockTrueName`, else the block's), `guid`, `graph`,
  `read` (false: the nodes known by class only, for a DXF file or a
  drawing before R2010, whose layout no sample shows), `nodes` (the
  graph's, in its order: `handle`, `class`, `kind` `parameter`, `action`,
  `grip` or `other` by the class's ending, `name` (the first string),
  `strings`, the block's `entities` and the graph's other `nodes` it
  names), `visibility` (its visibility parameter: `node`, `name`,
  `label`, `description`, the `entities` it governs and its `states`,
  each with its `name`, `entities` and `nodes`), `parameters` and
  `actions` (those decoded: "Dynamic block
  values"), `kept` (the classes whose own data stays as stored, with
  counts).
