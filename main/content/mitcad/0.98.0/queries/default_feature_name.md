{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "default_feature_name",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/default_feature_name.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/default_feature_name.json)

The name a feature takes by default

## Native reference text

## The name a feature takes by default

`add_feature` without a `name` gives the feature its default name: the word
of its type and a number (`Extrude3`), or by its type with `name_by_kind`
([Joints and motion links named after their
type](assemblies.md#joints-and-motion-links-named-after-their-type)). Sheet
rules copied from a library are named after the library's rules
(`Shop 1.5`, or `Shop 1.5 (2)` when the design has that name;
[The Sheet Rules Library](sheet-metal.md#the-sheet-rules-library)). The
query `default_feature_name` says which name that is before the feature is
added; the application shows it in the name field of a command's panel.

```json
{"query": "default_feature_name", "def": {"type": "extrude"}}
→ {"name": "Extrude3"}
{"query": "default_feature_name", "def": {"type": "joint", "kind": "slider"},
 "uid": "F12", "follow_kind": true}
→ {"name": "Slider1", "after_edit": "Slider1"}
{"query": "default_feature_name", "def": {"type": "sheet_rules",
 "library_rules": {"library": "built_in", "id": "mitcad-aluminum-20"}}}
→ {"name": "Aluminum 2 mm"}
```

- `def`: the definition, or as much of it as is known: its `type`, a
  joint's `kind`, a motion link's `coupling` with its `type`, sheet rules'
  `library_rules` (`library`, `id` and the `project`, as `add_feature` takes
  them). A type the model does not know is refused, and so are library rules
  that are not there. With `library_rules` the query is of the file IO class,
  else of the model's.
- `uid`: an existing feature instead of a new one. `name` is then the name
  it takes when its own is taken away: its own when that is a default name
  already (`Extrude1` stays `Extrude1`), else the next one, itself not
  counted; for sheet rules that still come from a library, one after the
  library's rules. `after_edit` is the name it has after `edit_feature` with this
  `def` and no `name`: its own, or with `follow_kind` the one after its new
  type while its name is automatic.
- `name_by_kind`, `follow_kind`: as the command's. Either names a joint and
  a motion link by its type.

`edit_feature` with **`name`** renames the feature in the edit's undo step
(`Edit Base plate`), also when the definition stays as it was; a name given
wins over `follow_kind`. The rules are `rename_feature`'s ([Feature names
are not unique](#feature-names-are-not-unique)).

Code: `core/model/src/document/default_names.rs`,
`core/model-api/src/default_feature_name.rs`,
`Document::edit_feature_naming`. Tests: `panel_names_6699_tests`,
`library_rules_names_7174_tests` (`core/model-tests/api`).


### Insert Sheet Parts > The Sheet Rules Library

Such a command is of the file IO class. The model adds a `sheet_rules`
feature with a full copy before the feature, in its undo step, named as the
library's rules (`Shop 1.5 (2)` when the design has that name); for a
`sheet_rules` definition the query `default_feature_name` says that name
beforehand ([The name a feature takes by
default](core.md#the-name-a-feature-takes-by-default)). `library_rules` gives every value, so other fields
beside it are refused; `project` is needed only for `project`. The copy
keeps where it came from:

```json
"origin": {"library": "user", "id": "t0123456789ab", "name": "Shop 1.5",
           "version": 1}
```
