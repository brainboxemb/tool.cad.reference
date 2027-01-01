{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "insert_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/insert_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/insert_component.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/insert_component.json)

## Native command JSON Schema

Inserts a library's component into the active component, linked (read only, default) or as an editable copy, with its options set by parameters and placed by transform or on a mount frame. One undo step, Insert \<name\>. The installed\_libraries query lists the libraries and components it can name. Result: component, occurrence, name, bodies, frames, joint and joint\_name (a mount placement's), mount; with parameters also moves and refused. The configure query with library reads its options before; after it, set\_component\_parameters changes them and configure with component reads them. Its reference: model\_reference \{"command": "insert\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "insert_component" ` | Yes |  |  |
| ` base ` | ` string ` | No | The folder of a relative path (refused through MCP) |  |
| ` config ` | ` string ` | No | The configuration row of a linked design file (path) to start from (refused through MCP); a library's row is library.config |  |
| ` copy_into_project ` | ` boolean ` | No | A design file copied into the project first (refused through MCP) | default: ` false ` |
| ` ground_first ` | ` boolean ` | No | As the application's own inserts: a free placement (no mount) into an active component with no occurrences yet is grounded as the base, in the insert's undo step; the answer's grounded names it | default: ` false ` |
| ` library ` | ` object ` | No | The library's component: the library's id, its version and the component's id (as the library lists them), and a configuration row |  |
| ` link ` | ` boolean ` | No | Linked (read only, its bodies read again from the version recorded); false: a copy of its design with its history | default: ` true ` |
| ` modeled_threads ` | ` boolean ` | No | A library component's threads modeled in its bodies instead of thread data only (Modeled Threads); refused for a component without a cosmetic thread, which configure's modeled\_threads: null says. A thread that cannot be modeled stays cosmetic: the answer's cosmetic\_threads counts them, cosmetic\_threads\_message says it | default: ` false ` |
| ` mount ` | ` object ` | No | Placed by one of its mount frames instead of transform: \{"frame" (one of its mount frames by its name; left out: its first), "frame\_choice": "fit" (instead of frame, and the way to ask when you do not know which end goes there: the end whose thread goes with the one at the place, else the one that fits by its diameter, else the first of a kind that goes there, also when the outside of a collar with a hole is picked; the answer's mount.frame says which it took and mount.frame\_choice why: by is thread, diameter, kind or first), "at": \{"occurrence", "geometry" or "frame" (the name of a mount frame there, a hole's for a pin), "point", "toward"\}, "rotate", "offset", "flip", "size": "by\_hole" (the size of a pin, a pipe's end or a screw follows the hole: its thread, else its diameter; no size that fits leaves the size and says why in size\_problem) or "by\_diameter" (the same, refused when no size fits); left out: the size the options give, "size\_kept" (with frame\_choice and size: the names of its frames whose size stays as the options give it). The answer's mount.size says by what it was chosen (by: thread or diameter) and which hole gave it (from)\}; model\_reference \{"section": "Mount frames"\} and \{"section": "Placing on a hole frame"\} and \{"section": "The frame that fits"\}. The mount\_preview query with the same fields shows the placement first |  |
| ` name ` | ` string ` | No | The component's name; default its designation |  |
| ` parameters ` | ` object ` | No | Its options by name: a number (mm or rad), true or false for a boolean, a text option's text, or an expression of this design's parameters, so that the component follows them; \{\} still makes a component whose options can be set later |  |
| ` parts ` | ` object ` | No | Chosen parts of a linked design file (refused through MCP) |  |
| ` path ` | ` string ` | No | A design file instead of library (refused through MCP) |  |
| ` show_origins ` | ` boolean ` | No | The new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | No | Where it is placed; default at the origin: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": a number in radians or a text with an angle unit ("90 deg"), right-handed\}\} (the rotation about an axis through the origin, applied first) |  |


### Structure: ` library `

- ` component ` — ` string ` (required in this object): The component's id in the library
- ` config ` — ` string `: The configuration row to start from; left out: the design's default row
- ` id ` — ` string ` (required in this object): The library's id
- ` rev ` — ` string `: A version: a tag or a commit; left out: the newest installed
- ` standard ` — ` string `: The standard the part is named by when its row names several
- ` url ` — ` string `: The library's address; left out: any installed library of that id

### Structure: ` transform `

- ` oneOf 1 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `
- ` oneOf 2 ` — ` object `
    - ` rotation ` — ` object `
        - ` angle ` — ` number \| string ` (required in this object): Radians, or a text with an angle unit ("90 deg", "1.5 rad"), read once
        - ` axis ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` translation ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "insert_component",
    "library": {
      "component": "cable-box",
      "id": "example-boxes",
      "rev": "v1.0.0"
    },
    "parameters": {
      "Lid": true,
      "Width": "120 mm"
    }
  },
  {
    "cmd": "insert_component",
    "library": {
      "component": "cable-box",
      "config": "Small",
      "id": "example-boxes"
    },
    "link": false,
    "name": "Spare box",
    "transform": {
      "translation": [
        0,
        0,
        100
      ]
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Inserts a library's component into the active component, linked (read only, default) or as an editable copy, with its options set by parameters and placed by transform or on a mount frame. One undo step, Insert <name>. The installed_libraries query lists the libraries and components it can name. Result: component, occurrence, name, bodies, frames, joint and joint_name (a mount placement's), mount; with parameters also moves and refused. The configure query with library reads its options before; after it, set_component_parameters changes them and configure with component reads them. Its reference: model_reference {\"command\": \"insert_component\"}.",
  "examples": [
    {
      "cmd": "insert_component",
      "library": {
        "component": "cable-box",
        "id": "example-boxes",
        "rev": "v1.0.0"
      },
      "parameters": {
        "Lid": true,
        "Width": "120 mm"
      }
    },
    {
      "cmd": "insert_component",
      "library": {
        "component": "cable-box",
        "config": "Small",
        "id": "example-boxes"
      },
      "link": false,
      "name": "Spare box",
      "transform": {
        "translation": [
          0,
          0,
          100
        ]
      }
    }
  ],
  "properties": {
    "base": {
      "description": "The folder of a relative path (refused through MCP)",
      "type": "string"
    },
    "cmd": {
      "const": "insert_component"
    },
    "config": {
      "description": "The configuration row of a linked design file (path) to start from (refused through MCP); a library's row is library.config",
      "type": "string"
    },
    "copy_into_project": {
      "default": false,
      "description": "A design file copied into the project first (refused through MCP)",
      "type": "boolean"
    },
    "ground_first": {
      "default": false,
      "description": "As the application's own inserts: a free placement (no mount) into an active component with no occurrences yet is grounded as the base, in the insert's undo step; the answer's grounded names it",
      "type": "boolean"
    },
    "library": {
      "additionalProperties": false,
      "description": "The library's component: the library's id, its version and the component's id (as the library lists them), and a configuration row",
      "properties": {
        "component": {
          "description": "The component's id in the library",
          "type": "string"
        },
        "config": {
          "description": "The configuration row to start from; left out: the design's default row",
          "type": "string"
        },
        "id": {
          "description": "The library's id",
          "type": "string"
        },
        "rev": {
          "description": "A version: a tag or a commit; left out: the newest installed",
          "type": "string"
        },
        "standard": {
          "description": "The standard the part is named by when its row names several",
          "type": "string"
        },
        "url": {
          "description": "The library's address; left out: any installed library of that id",
          "type": "string"
        }
      },
      "required": [
        "id",
        "component"
      ],
      "type": "object"
    },
    "link": {
      "default": true,
      "description": "Linked (read only, its bodies read again from the version recorded); false: a copy of its design with its history",
      "type": "boolean"
    },
    "modeled_threads": {
      "default": false,
      "description": "A library component's threads modeled in its bodies instead of thread data only (Modeled Threads); refused for a component without a cosmetic thread, which configure's modeled_threads: null says. A thread that cannot be modeled stays cosmetic: the answer's cosmetic_threads counts them, cosmetic_threads_message says it",
      "type": "boolean"
    },
    "mount": {
      "description": "Placed by one of its mount frames instead of transform: {\"frame\" (one of its mount frames by its name; left out: its first), \"frame_choice\": \"fit\" (instead of frame, and the way to ask when you do not know which end goes there: the end whose thread goes with the one at the place, else the one that fits by its diameter, else the first of a kind that goes there, also when the outside of a collar with a hole is picked; the answer's mount.frame says which it took and mount.frame_choice why: by is thread, diameter, kind or first), \"at\": {\"occurrence\", \"geometry\" or \"frame\" (the name of a mount frame there, a hole's for a pin), \"point\", \"toward\"}, \"rotate\", \"offset\", \"flip\", \"size\": \"by_hole\" (the size of a pin, a pipe's end or a screw follows the hole: its thread, else its diameter; no size that fits leaves the size and says why in size_problem) or \"by_diameter\" (the same, refused when no size fits); left out: the size the options give, \"size_kept\" (with frame_choice and size: the names of its frames whose size stays as the options give it). The answer's mount.size says by what it was chosen (by: thread or diameter) and which hole gave it (from)}; model_reference {\"section\": \"Mount frames\"} and {\"section\": \"Placing on a hole frame\"} and {\"section\": \"The frame that fits\"}. The mount_preview query with the same fields shows the placement first",
      "type": "object"
    },
    "name": {
      "description": "The component's name; default its designation",
      "type": "string"
    },
    "parameters": {
      "additionalProperties": {
        "type": [
          "number",
          "string",
          "boolean"
        ]
      },
      "description": "Its options by name: a number (mm or rad), true or false for a boolean, a text option's text, or an expression of this design's parameters, so that the component follows them; {} still makes a component whose options can be set later",
      "type": "object"
    },
    "parts": {
      "description": "Chosen parts of a linked design file (refused through MCP)",
      "type": "object"
    },
    "path": {
      "description": "A design file instead of library (refused through MCP)",
      "type": "string"
    },
    "show_origins": {
      "description": "The new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's",
      "type": "boolean"
    },
    "transform": {
      "description": "Where it is placed; default at the origin: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": a number in radians or a text with an angle unit (\"90 deg\"), right-handed}} (the rotation about an axis through the origin, applied first)",
      "oneOf": [
        {
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 3,
          "type": "array"
        },
        {
          "additionalProperties": false,
          "properties": {
            "rotation": {
              "additionalProperties": false,
              "properties": {
                "angle": {
                  "description": "Radians, or a text with an angle unit (\"90 deg\", \"1.5 rad\"), read once",
                  "type": [
                    "number",
                    "string"
                  ]
                },
                "axis": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "required": [
                "axis",
                "angle"
              ],
              "type": "object"
            },
            "translation": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "type": "object"
        }
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "insert_component",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP runs it only with library, a component of a library installed in MitCad (read from this computer, never fetched); path, base, copy_into_project and parts read a design file and are refused, and a library that is not installed is refused: install it in MitCad first.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `path` (a design file) or `library` (a library's component: `id`, `url` (left out: any installed library of that id), `rev` (a tag or a commit; left out: the newest installed), `component`, `config` (the row to start from; left out: the design's default row), `standard` (the standard it is named by when its row names several); [Library parts](linked-designs.md#library-parts)), `link` (default true: linked, read only; false: a copy of its design with its history), `transform` (default at the origin), `name` (default, linked: the design's component name, else the file's name, [The names of linked components](linked-designs.md#the-names-of-linked-components); a copy: the file's name; a library's component: its designation), `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](linked-designs.md#mount-frames)), `modeled_threads` (default false; a library's component: its threads modeled, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component)), `parameters` (linked with options: {option: a number (mm or rad), `true`/`false` for a boolean option (1/0), a text option's text, or an expression of this design's parameters}; `{}` still makes a component whose options can be set later; [Options of inserted components](parameters.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone (as `parameters: {}`) or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `parts` (chosen parts of a design file: `occurrences`, paths from the design's root, and `bodies`, uids of its root's bodies; [Linked parts of a design](linked-designs.md#linked-parts-of-a-design); with `"link": false` a copy of those parts, [Copy and Paste of bodies between designs](solid-features.md#paste_bodies)), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](linked-designs.md#linked-designs-from-outside-the-project)), `show_origins` (the new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's), `ground_first` (default false; the application's interactive inserts: a free placement into an active component with no occurrences yet is grounded as the base, [The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); for a component with options (`parameters` or `config`) also `moves`, `refused` and `reused`; a link to chosen parts also `parts` (`occurrences`, `bodies`, `names`, as [Linked parts of a design](linked-designs.md#linked-parts-of-a-design) gives them); with `copy_into_project` also `copied`; `first` (true) when it is a free placement into an active component that had no occurrences; `grounded` (`occurrence`, `name`) when `ground_first` grounded it; with `modeled_threads` `cosmetic_threads` (how many of its threads stay cosmetic) and, with any, `cosmetic_threads_message` |

## Copied features keep their names

A component copied with its history gives each copied feature its
source's name as it is, a chosen name (`ex_cut_dovetail`) and a generated
one (`Extrude3`) alike: a feature's name carries no mark of having been
chosen, so the copier takes it verbatim instead of numbering the copy
afresh. This holds for every caller of the shared history copier:
`paste_new`, `make_unique`, `insert_component` and Insert from Library
with `"link": false` (a design copied with its history), and the imports'
component copies (`add_component_copy`, `fill_component_copy`). Convert
to Features (`convert_derived_part`) copies the same way.

## Queries

| Query | Fields | Result |
|---|---|---|
| `document` | | `features`, `marker`, `bodies` (count), `undo`, `redo` (labels or null), `redo_revision` (the revision of the state Redo brings back, which no other state had, or null), `undo_depth`, `pose_undo` and `pose_redo` (a drag's pose that comes first, only while there is one: [The history of drag poses](assemblies.md#the-history-of-drag-poses)), `units` {`length`, `angle`, `length_display` ([Fractional inch display and input](#fractional-inch-display-and-input)), `sketch_length_decimals` (the places of sketch lengths in the design's unit), `sketch_length_decimals_by_unit` (the places of every length unit by its symbol, 4 for one without a choice), `sketch_length_trim`, `sketch_angle_decimals`, `sketch_angle_trim` (`set_units`)}, `warnings` (what loading the file changed, such as renamed parameters), `revision`, `modified` (not the state last marked saved), `names_replaced` (true, only while the design is modified by nothing but its opening: [`mark_saved`](documents.md#undo-revisions-and-the-saved-state)), `display` {`origin`, `isolated`}, `export_on_save` (the formats a save writes too, only while any is ticked: [Export on Save](import-export.md#export-on-save)); with components `components`, `occurrences` (counts), `active_component` |
| `timeline` | | `marker`, `entries` and `marker_entries` (when any: when components were made and copied, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)), `groups` (when any: `name`, `features` in timeline order, `folded` true for one the timeline shows folded at first, a frame along sketch lines' ([A frame along sketch lines](build.md#a-frame-along-sketch-lines))) and `features`: `uid`, `name`, `type`, `suppressed`, `status` (`ok`, `warning`, `error`, `suppressed`, `rolled_back`, `pending` before the first recompute), `error` (only the error of a failed feature; null otherwise), `level` (`error`, `warning`, `info` for an import note alone, or null), `acknowledged` (true for a warning the user acknowledged, left out otherwise; see [Acknowledged warnings](app-and-agents.md#acknowledged-warnings)) and `notices` (when any: the error, the warnings and the import note with their levels; see [Notices](#notices)), `import` (what the importer said about it, when it did: a fallback, a partial item, a placeholder; see [The import's outcomes on the timeline](import-export.md#the-imports-outcomes-on-the-timeline)), `component` (when not the root), `made_component` (for a feature that makes a component, a new-component operation or Component from Bodies: that component, which its bodies are in; the timeline marks the feature in its colour; see [Features that follow an operation change](#features-that-follow-an-operation-change)), `made_components` (all the components the feature makes, a list also of one; `made_component` is left out when there are several, [New Bodies and New Components](solid-features.md#new-bodies-and-new-components)), for a sketch before the marker `dof` (0 when fully constrained) and `project_again` (how many of its linked projections [Project Again](sketch-projections.md#project-again) repairs; left out when none), for a sketch or construction feature `visible` and `visible_set` (its light bulb was set) and `folder` (when [in one](app-and-agents.md#folders-of-sketches-and-construction)), for a feature that uses sketches `sketches` (their uids in timeline order: profiles, paths, guides, curves or points it refers to, also while it is suppressed or after the marker; the browser lists the feature under each), for a [curve feature](sketch-3d.md#curve-features) `curve_feature` (true; left out otherwise) |
| `feature` | `uid`, `brief` (optional, false: a sketch's `def` without what it draws, see [A sketch's brief definition](#a-sketchs-brief-definition); a base feature's without its bodies' geometry data and control cages, see [A base feature's brief definition](#a-base-features-brief-definition)) | `uid`, `name`, `type`, `suppressed`, `status`, `error` (only a failure), `level`, `notices` (when any), `visible`, `visible_set`, `folder` (a sketch's or construction feature's, when [in one](app-and-agents.md#folders-of-sketches-and-construction)), `warnings` (when any; also as notices), `import` (the import note, when any), `missing_profiles` (when any: the `profiles` references of its definition that no region of their sketch shares a curve with any more, `{"sketch", "region"}`; an edit panel leaves them out), `def` (parameters by name) |
| `parameters` | | `name`, `expression`, `unit` (`""` for unitless), `value` (mm or rad), `text` (the value in its unit, `"12.5 mm"`), `number_text` (the same without the unit, `"12.5"`; a text parameter's text), `shown_expression` (the expression as the parameters table shows it: the number alone when the expression is one literal in the parameter's own unit, `"10"` for `10 mm` in a millimeter parameter, else the expression as written), `comment`, `kind` (`user`, `model`, `reference`: a driven dimension's, read-only, `linked`: a linked skeleton's, read-only), `owner` (the feature of a model or reference parameter), `dependencies` (names its expression and its limits use), `favorite` and `published`, `type`, and when set `published_own`, `type_set`, the form fields, `overridden` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)), `group` (a user parameter's group, only when it is in one; [Parameter groups](parameters.md#parameter-groups)); for a user parameter something uses `used_by` (what keeps `delete_parameter` from deleting it, in words: features, bindings, CAM setups and operations, `a sketch dimension of the drawing <name>` and `a dimensional constraint of the drawing <name>` (of a component's drawing with ` in <component>`), `the rule <name>`, `the configurations`, and the parameters whose expressions use it, a feature's as `d1 of the feature Extrude1`); with limits also `limits`, `unclamped`, `unclamped_text`, `unclamped_number_text` (without the unit), `limited`, `limit_message`, `limit_references`, and `intrinsic` for a feature's own limits ([Parameter limits](parameters.md#parameter-limits)); for a driven dimension of a linked projection of a linked design's circle or arc `source_parameter` and `source_component` (the parameter that drives that curve there and the linked component's name; [Linked parameter of a driven dimension](linked-designs.md#linked-parameter-of-a-driven-dimension)); for a `linked` one `source_parameter`, `source_component` and `source_gone`, and `group` under the component's name ([A linked skeleton's parameters](linked-designs.md#a-linked-skeletons-parameters)) |
| `parameter_groups` | | `groups`: every group of user parameters, a parent before its subgroups, in the order they were made: `path`, `name` (its own), `parent` (`""` at the top), `parameters` (the names in it, not in its subgroups), its form fields ([Parameter groups](parameters.md#parameter-groups)); `order`: the top level's |
| `form` | none: the design's own form; or `values` alone: the design's own form with these values tried, as the `configure` command takes them (`null`: the formula back); or `component` (or `occurrence`): an inserted component's, with optional `parameters` (values to try, as `set_component_parameters` takes them; null: the row's value) and `config` (a row of its source to try instead of its own); or `library` and `values` (as `insert_component`'s `parameters`): a library part's before it is inserted ([Options of inserted components](parameters.md#options-of-inserted-components)) | the design's form: `fields`, `sections`, `rows`, `row`, `problems` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)); with `values` the form they would give, with the cascade's `moves` and `refused` (the rule that refuses them, or null) as `configure` answers them, without computing the design; a component's: the source's form in the component's values, a bound field `driven` with `bound` and `parameter`, and `parameters`, `config`, `row`, `designation`, `error`, `variants`; a library part's: the form with `moves`, `refused`, `library`, `rev`, `component`. Nothing changes |
| `evaluate` | `expression`, `kind`: `length` (default), `angle` or `unitless`; `parameter` (optional, [Parameter limits](parameters.md#parameter-limits)) | `value` (mm or rad), `text` (in the document's unit, `"40 mm"`), `references` (parameter names used), `expression` (with decimal points: `"d1 * 1,5"` gives `"d1 * 1.5"`); with `parameter` also `limited`, `limited_value`, `limited_text` |
| [appearances](app-and-agents.md#appearances) | | the library's and the document's appearances: its entry in [Appearances](app-and-agents.md#appearances) |
| `appearance_image` | `id`, `map` (`base_color` default, `normal`, `roughness`, `metalness`, `occlusion`) | an embedded image of an appearance's texture set: `data` (base64), `format`, `sha256` ([Textures](app-and-agents.md#textures), [Texture map sets](app-and-agents.md#texture-map-sets)) |
| `render_settings` | | the document's render settings, every section and field ([Render settings](app-and-agents.md#render-settings)) |
| `bodies` | `properties`, `volumes`, `versions`, `bbox`, `bbox_known` | `uid`, `name`, `component` (when not the root's), `visible`, `material`, `appearance`, `face_appearances` ([Appearances of faces](app-and-agents.md#appearances-of-faces)) (when set), `print_appearance` ([Print appearances](printing.md#print-appearances)) (when it has one), `kind` (`solid`, `sheet`: a surface body, faces or open shells without a closed solid, `mesh`, `empty`; for every body, by which the Browser draws a body's icon; none from a kernel that cannot tell), `mesh`: true for a mesh body ([Mesh bodies in surface operations](import-export.md#mesh-bodies-in-surface-operations)); with `"properties": true` also `volume`, `area`, `center`, `bbox` {`min`, `max`} (in the component's coordinates), `faces`, `edges` (counts); with `"volumes": true` only `volume` (cheaper); with `"versions": true` also `version`, the shape's version as 32 hexadecimal digits, which changes whenever the body's shape does (MCP's command results list the bodies a command changed); with `"bbox": true` also `bbox` without the other properties (the boxes in MCP's `changes`), measured beside each other, except for the bodies `bbox_known` names ({uid: version}) at their current versions (MCP's snapshot after a command measures only the bodies it added or changed) |
| `profiles` | `hashes`, `sketch` (optional: a sketch's uid or name, as [Feature names are not unique](#feature-names-are-not-unique) reads it; only that sketch's regions; a name or uid no sketch has is refused), `measures` (optional: each region's `area`, `center` and `box`; MCP asks for them), `point` (optional, `[u, v]` in sketch coordinates: only the region that holds it), `texts` (optional, false: which regions are the letters of a sketch text) | `sketch`, `sketch_name`, `component` (the sketch's component, `C0` for the root's; the profile commands take a region by themselves only of the active component), `region`, `consumed` (an extrude uses it), `face_bounded`: true when an implicit supporting-face boundary participates; `outline` (whether the region is in its sketch's outline set, false for a hole's disc; left out for a face-bounded region and for a sketch whose closed curves cross) and `curves_cross` (true on every region of a sketch whose closed curves cross, see [The outline set](sketch-projections.md#the-outline-set)); with `"hashes": true` also `hash` (16 hex digits of the region's geometry and sketch frame: the same while the profile's face would be the same); with `"measures": true` also `area` (mm², the outer loop less the holes, exact on its curves: lines, arcs, circles, ellipses, elliptical arcs and splines) and `center` (its centre of area, `[u, v]`, exact too) and `box` (`[[u, v], [u, v]]`, its least and greatest corner; a curved edge's from points along it); with `"texts": true` also `text_ink` (the ids of the texts, `["t5"]`, whose letters' strokes the region is or is a piece of) and `text_openings` (those in whose letters it is an opening), each left out when there is none and for a QR code, see [A whole sketch text as one profile](sketch-projections.md#a-whole-sketch-text-as-one-profile); `point` decides on the curves themselves (a point 1e-6 mm inside a curved edge is found), see [Exact profile measures](sketch-projections.md#exact-profile-measures) |
| `faces` | `body`; `geometry`, filters `surface`, `min_area`, `max_area`, `normal`, `normal_tolerance`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per face: `names`, `surface` (`plane`, `cylinder`, …), `area`; with `"geometry": true` also its surface's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `faces` (each also with `index`) |
| `edges` | `body`; `geometry`, filters `curve`, `min_length`, `max_length`, `radius`, `between`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per edge: `name`, `curve` (`line`, `circle`, …), `length`; with `"geometry": true` also its curve's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `edges` (each also with `index`) |
| `dependents` | `uid` | `dependents`: `uid`, `name` of the features that refer to it, directly or through others, in timeline order (what `delete_feature` with `dependents` deletes too); a cut-scope exclusion is no reference, so a cut that only excludes the feature's component or body is not listed; `cam` (left out when there is none): the CAM's nests, setups and operations that pick the feature or one of those, `{"cam_nest"\|"cam_setup"\|"cam_operation": id, name}`, an operation also with `setup` and `setup_name`: they stay when the features are deleted, without what they picked |
| `can_reorder` | `uid`, `index` | `ok`, and `error` (the reason `reorder_feature` would give) when not |
| `threads` | `cosmetic` (optional, false: only the cosmetic threads, the ones the view draws; a modelled thread is in the geometry, and its faces are not measured then); `linked` (optional, false: the cosmetic threads of linked bodies and library components instead of the design's own, [The threads of linked bodies](linked-designs.md#the-threads-of-linked-bodies)) with `bodies` (optional: of these bodies only) | threads on the bodies (thread features and tapped holes): `feature`, `name`, `body`, `face`, `standard`, `designation`, `class`, `right_handed`, `modeled`, `major_diameter`, `minor_diameter`, `pitch`, a multi-start thread's `starts` and `lead`, a tapped hole's thread along part of its wall its `depth` (mm from the hole's start: its offset and length, as the hole's callout gives it; the drawing sheet's hole callouts write it), and from the face `internal`, `radius`, `start`, `end` (points on the axis where the thread begins and ends; a cosmetic thread's end chamfers move them to where their cones meet the cylinder). A modelled thread whose crest lies on its face leaves pieces of the face between its grooves, and the face at the marker is measured. A modelled thread feature whose crest lies off its face (a class's diameters, a radial clearance) takes or covers all of the face along its part, leaving nothing of it (over the whole face) or only what lies outside the part, which does not show where the thread runs: it is listed with the face measured on the body before the feature, as long as the faces it made from it are on the body, and its end chamfers move `start` and `end` to where their cones meet the crest. A tapped hole's modelled thread whose crest lies off its wall (a radial clearance) is listed on the wall as the hole measured it before cutting the thread, as long as the thread's faces made from it are on the body. A tapped hole's cosmetic thread is listed on every copy of its wall too, whatever feature made the copy: a mirror or a pattern (of the hole, of faces or of bodies), a `move` with `copy` or a `derive` (so on a mirrored component's body too), through copies of copies (`F7:inst1(F3:hole0.wall)`): under the hole's `feature` with the copy's `body` and `face`, its size, class, hand and part as the hole's, measured on the copy's wall from the copy's start; a modelled one's copies are in the geometry and are not listed. A copy a pattern scales (a Size per Step's) is listed at the size it is built with: the size of the thread's series at or below its major diameter times the copy's factor (an M10 hole's copies at 90 %: M9x1.25, M8x1.25, M7x1), with that size's `designation`, diameters and `pitch`, a custom thread's major diameter times the factor at its pitch, named `<major>x<pitch>`; a thread with no size that small is not listed on that copy (the pattern makes no such copy of a hole). Copies that are not scaled are listed at the hole's size. Where a pattern steps the thread's length, its offset, its starts or a custom thread's major diameter or pitch for a copy of the hole, or a table pattern's row sets them, the copy is listed with those values, as its hole callout writes them. Every thread is listed where its body is after later moves and scales, at the size it has there ([The thread of a body scaled after it](#the-thread-of-a-body-scaled-after-it)). A cosmetic thread feature is listed on the copies of its faces the same way (`F6:inst1(F4:side(c1))`): under the thread's `feature` with the copy's `body` and `face`, its size, class, hand, part and end chamfers as the thread's, measured on the copy from the copy's own end, for the copies of a mirror or pattern (a table pattern too, but for a row that leaves the thread out) whose features include the thread (or a mirror or pattern that does), of a mirror or pattern of bodies or faces after the thread, and of a `move` with `copy` or a `derive` after it (so on a mirrored component's body too), through copies of copies; a copy made without the thread (its feature mirrored alone, the body mirrored, moved or derived before the thread) is listed under no thread. A cosmetic thread feature that a pattern or mirror repeats alone is listed on each face it puts the thread on, a face at the place of the thread's own moved there (another hole of an earlier pattern of the plain hole), under the thread's `feature` with that face's `body` and `face`, and on the copies of those that a later mirror or pattern of bodies or faces makes. A copy that a thread feature threads itself (a hole's wall's too) is listed under that feature only, and so are the copies made of it after that feature. Copies are listed in the order of their names |
| `thread_sizes` | `standard` (`iso_metric`, `unified`, `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper`, `iso_parallel` or `custom`; all when left out) | `standards`, ISO metric first, then Unified, Whitworth (bolt sizes, then the pipe sizes `G 1/4`), NPT, tyre valve, forming screw and trapezoidal threads (`Tr8x1.5`, the preferred pitch first), ISO 7-1's taper threads (`R`, `Rc`) and its parallel internal ones (`Rp`, `"internal_only": true`: for holes only), and last `custom` (`"custom": true`, no sizes and no classes; its size is given): `standard`, `title` (the thread type's name), `default` (true for ISO metric), `sizes` (smallest first: `size` as the table names it, `10`, `1/4`, `#10`; `major_diameter` mm; `designations`, the coarse pitch or UNC first, each one `thread` and `hole` accept; `"pitch_required": true` where the standard has no coarse pitch, so that the size alone, `M65`, is no designation), `classes_external`, `classes_internal`, `default_class_external` (6g, 2A, Medium, Standard, 7e), `default_class_internal` (6H, 2B, Medium, Standard, 7H); a taper pipe thread's size also `tap_drill` (mm: the minor diameter of the internal thread its effective length into it, NPT's L2 and ISO 7-1's gauge length); a size whose designations name the side (ISO 7-1's taper threads) also `designations_external` (a shaft's: `R 1/4`) and `designations_internal` (a hole's: `Rc 1/4`) |
| `thread_chamfer` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out); for `custom` `major` and `pitch` instead of `designation`, and optionally the `diameters` of [a profile of its own](holes-machine-elements.md#a-custom-threads-own-profile-diameters) | the size's default end chamfer ([thread](holes-machine-elements.md#thread)): `diameter` (mm, from the size table), `angle` (45, degrees to the axis) |
| `named_views` | | in the order added: `name`, `eye`, `target`, `up`, `perspective` (when true), `orthographic_faces` (when true), `height`, `display_state` (the [Display State](app-and-agents.md#display-states) the view brings, when set) |
| `recompute_times` | | the features the last recompute evaluated (cache hits left out), in timeline order: `uid`, `name`, `type`, `ms` (wall time of its evaluation); and `ms`, their sum |
| `changes_since_saved` | | `known` (the state last marked saved is on the undo or redo stack, or is this one), `steps`: oldest first, the labels of the undo steps made since (`Change d3`), or `Undo <label>` for those undone since, leaving out those that changed only what is isolated; empty when nothing else changed or not known (never saved, a step dropped by a new command after undo) |
| `report` | | `timeline` and `bodies` with properties; with components also `components` and `instances` (with properties) |

## Drawing Only designs

**Linked into an assembly.** `insert_component` with `link` takes a
Drawing Only design with no component placed in it and no feature that
makes a body, although it has nothing to show: a linked component like
any other, read only, with an empty base feature, the design's policy
and its purchased items, and its link marked as a design without bodies
(`references`), so that opening the assembly, `update_link` and
`update_all_links` read the design again, its purchased items too. A
design of another preset with nothing to link is refused as before ("…
has no bodies to show"). Placed several times, it is one component with
several occurrences; nothing in the design links back to the assembly, so
cycle protection is unchanged.

## Options of inserted components

```json
{"cmd": "insert_component",
 "library": {"id": "shelves", "url": "...", "rev": "v1.0.0", "component": "shelf-board", "config": "Standard"},
 "parameters": {"Length": "Shelf_W - 2 * Wall", "Color": "Color"}}
```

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

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

With `library` (as `insert_component`'s) and `values` (to try), the
`configure` query answers as `library_configure` does, read from the
library on this computer; nothing changes.

### Properties > Values that refer to other values

- **Copies.** A component copied into another design (`insert_component`
  with `link` false, `save_component_as_design`) brings the parameters
  that its properties, its occurrences' and its bodies' refer to, also
  those nothing else reads. One whose name that design has for another
  parameter takes a free name (`Length_1`), and the copied values refer to
  it. In a copy within the design (`paste_new`, making an occurrence
  unique) a reference to a dimension of the component names the copy's
  own dimension, and a user parameter is shared as before; the
  occurrence made unique follows with its own values too.

### Properties > Linked designs' properties

A component inserted as Linked (`insert_component` with `link`, the whole
design, not chosen parts) takes the stored properties of its component in
the linked design: its root's, or its one component's when the design
comes in as that component (`single_component`). Every set but the print
settings' comes along; each property's source is `linked`, an own type's
value under its base type (a number keeping its type's unit label), a
value that refers to the design's parameters or stored properties filled
in as the design shows it, one that refers to a computed value (`{Mass}`)
kept as written, so that the linked component fills it in from its own
bodies. A `Part number` and `Description` among them fill the linked
component's Identity rows, so the assembly's `parts_list` (`part_number`
and its property columns) and a drawing's parts list show them.

### Parameters and properties in drawings > Parameters in drawings' texts

- **Copied** with the drawing's component into another design
  (`insert_component` with `link` false, `save_component_as_design`): the
  parameters the texts name come along. One whose name that design has for
  another takes a free name (`Length_1`), and the copied texts name it. In
  a copy within the design (`paste_new`, `make_unique`) they name the
  copied features' own parameters, and the shared ones as before.

### Sketch commands > Sketch blocks

- **Copy and paste:** a copy of a whole instance (`sketch_fragment`)
  keeps it as an instance (the fragment's `instances`) and brings the
  blocks it uses (`blocks`, with those they hold). A paste into the same
  design makes instances of the same block; into another design, a block
  of the same name (or a numbered name of it, `Slot (2)`) and content is
  that block, another of the name takes the copy renamed `Slot (2)`, and a
  missing block is added, in the paste's undo step. A component copied from
  another design (`insert_component` with `"link": false`) brings the
  blocks its sketches use the same way.

## Mass property overrides

- **Copies without the link.** `paste_new`, `paste_components` and
  `insert_component` or a library insert with `link` false make components
  without a link. What a link gave them is written into `mass_overrides` as
  the copy's own, this design's own override of the same target first. The
  override of a component that came in flat is then the component's when
  the component holds no other bodies, else the body's when it stands for one;
  one of several of its bodies is left out, and `link_messages` says so.
  The same is done when the linked component is deleted and components of
  its design stay placed, shared by a `paste_new` of it.

### Feature definitions > Assembly scope for Extrude Cut

**Inserted designs.** An automatic scope finds its targets in the design
the cut was made in. `insert_component` with `"link": false` and a
library part inserted as a copy turn it into an explicit scope: the
context, then the other copied components (the inserted design's root
among them) that are placed once, not linked, made before the cut and not
excluded, at their paths in the new design; excluded bodies stay. The cut
then reaches nothing of the design it is inserted into, wherever the copy
is placed; the Affected components list shows the new design's components
it intersects unchecked, to be chosen. Paste New and other copies within
one design keep an automatic scope automatic, and an automatic scope a
design has stored stays automatic (its components that move through joints
left alone by the rule above).

#### Feature definitions > combine > Join tolerance of imported designs

A copy keeps it: the tolerance goes with the component. When
a design is inserted as a copy (`insert_component` with `"link": false`,
from a file or a library, whole or its chosen `parts`) into a design with
another tolerance or none, the component it becomes and each component in
it have the inserted design's as their own, also a component that has
features of its own and no join. The features of such a component use it,
those added to it later too; the features of the design's other components
use the design's, so they stay exact in a design made in MitCad. An exact
design copied into one with a tolerance stays exact in the same way. In
the design file it is the component's `"join_tolerance"` (mm; 0 for exact
joins in a design that has a tolerance; left out where the component
follows the design). What is made of such a component keeps it: a
component pasted new, made unique, made by one of its features or by
moving its features into a new component; saved as a design of its own,
the component's tolerance is that design's. A feature moved into a
component that is already there takes that component's, and the move is
refused when the feature would fail there. A part converted to features
in a component that has other features keeps the tolerance of those.

### Commands > paste_bodies

- In the application: Copy on body and component rows of the Browser and
  on bodies and components selected in the view, Paste on the active
  component's row or over empty space in the view, in any design window
  ([app/COMMANDS.md](../../../../app/COMMANDS.md), "Copy and Paste of
  bodies between designs"). A copy of chosen parts with their history is
  `insert_component` with `link: false` and `parts` ([A copy of chosen
  parts of a design](#a-copy-of-chosen-parts-of-a-design)); components with
  their history go with
  [`paste_components`](#components-copied-into-another-design).

### Bodies > Looks and names of linked bodies

A design inserted linked (`insert_component` with `link`, also with its
components, in its options, or as chosen parts) gives each of its shown
bodies what it shows there ([materials of inserted
components](linked-designs.md#materials-of-inserted-components)).
A body that the design made from another one and that has no material or
appearance of its own there ([new
bodies](#material-and-appearance-of-new-bodies): a
Move/Copy copy, a pattern's or a mirror's copy, a split's piece) is given
the material and the appearance of the body it was made from, read from
the evaluated design (the chain followed back); its own, a component's
default material and a face's appearance keep their order and rules. The
library parts and the derived parts of a design linked with options read
their bodies' looks the same way. A later change of the design's source
body reaches the copies through `update_link` and `update_links`, and an
appearance or material set on a linked copy in this design stays, as for
any linked body.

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

```json
{"cmd": "insert_component", "path": "hardware.mitcad", "link": false,
 "parts": {"bodies": ["F1.b0"], "occurrences": ["O2"]}}
```

### Bodies > A copy brings its library sources

A copy of another design's components (`insert_component` with `"link":
false`, and the importers' copies of other documents) brings the library
sources its derived parts are made from: a source the design already has
with the same library record, design and `build` is used, else the source
is added under the next free id (`S2`, …) and the copied parts refer to
that. So the copied derived parts (a frame's profiles) find their source,
and the saved design opens again. Undo takes an added source out with the
copy.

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

### Components copied into another design > paste_components

- **What it makes.** The components in the active component at the timeline
  marker, placed in its coordinates as they were in the copied design's, and
  neither grounded nor hidden. They are no links. Names, parameters,
  materials and appearances come in as with `insert_component` and
  `link: false`: a name in use gets the next free one. One undo step.

## Components and occurrences

- **External components.** `insert_component` places another design file,
  or a library's component, in the active component, linked (read only)
  or as a copy with its history ([Inserting a design
  file](#inserting-a-design-file)). Linked components cannot be activated
  or edited.

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- A `transform` is 3 or 4 rows of 4 numbers (a 4x4 matrix ends with `[0,
  0, 0, 1]`), or `{"translation": [x, y, z], "rotation": {"axis": [x, y,
  z], "angle": a}}` (both optional; the rotation about the origin comes
  first). The same in `create_component`, `set_occurrence_transform`,
  `copy_occurrence`, `paste_new`, `insert_component`, `insert_board` and
  `pose_occurrence`'s `by`.

#### Components and occurrences > Component commands and queries > Inserting with options, and through MCP

- **Class.** `insert_component` with a design file is a file IO command;
  with `library` alone (none of `path`, `base`, `copy_into_project`,
  `parts`) it is the model's own (`command_class_with`,
  `core/model-api/src/classes.rs`). MCP runs it only so: a component of a
  library installed in MitCad, read from this computer and never fetched;
  `path`, `base`, `copy_into_project` and `parts` are refused, and so is a
  library that is not installed (its refusal names the subscription that a
  [library for subscribers](linked-designs.md#libraries-for-subscribers)
  needs). The `installed_libraries` query (`search` finds a component)
  lists what it can name; the `configure` query with `library` reads the options
  before, `set_component_parameters` changes them after.

## Inserting designs as components

`insert_component` ([its entry](#component-commands-and-queries)) places
another design file, or a library's component, in the active component.

### Inserting designs as components > Inserting a design file

- **Paths recorded relative.** So that links stay followed,
  `insert_component` records a file in the project by its path relative
  to `base` (`../parts/plate.mitcad`, with `/`), whatever form `path`
  had; a file outside the project keeps `path` as given, and its link is
  not followed when the design opens again, unless `copy_into_project`
  copies it in first ([Linked designs from outside the
  project](linked-designs.md#linked-designs-from-outside-the-project)).

### Inserting designs as components > A one-component design inserted

Every new design keeps its work in Component1 under the root.
`insert_component` places such a design's one component directly, so
that the inserted design does not arrive with a level of its own (the
inserted component, then Component1 inside it):

- **Which designs.** The design's root holds no feature of its own (no
  body, sketch, feature or construction geometry, none suppressed or
  rolled back either), no drawing of its own, and exactly one occurrence,
  of a component placed only there that is neither linked, a library part
  nor made by a feature. A new design with its work in Component1 is one.
  A design with root content or with two components or more keeps its
  root, and so do chosen parts given with the insert (`parts`, [Linked
  parts of a
  design](linked-designs.md#linked-parts-of-a-design)). A
  design linked with options or in a row, and a library's component, of
  that shape come in as their one component too.

- **What comes in.** One occurrence of a component named after the
  design (`name`, else the file's name), holding Component1's content: a
  copy (`"link": false`) has its features, parameters, the components
  placed in it and their joints; linked, its bodies are the linked
  component's base feature and the components placed in it come along
  inside it, with their joints and grounding, as [A design linked with
  its components](linked-designs.md#a-design-linked-with-its-components)
  describes (the link is kept in that form, also when Component1 holds no
  components). Parts chosen afterwards for such a link (`set_link_parts`)
  keep their paths from the design's root (`Component1:1/Key:1`; choosing
  `Component1:1` chooses all of it) and prune what is below Component1;
  its envelopes are made in Component1's coordinates. The component takes
  Component1's policy; a copy also takes its material and properties, as
  a copied component does.

- **Where.** The occurrence's placement is the insert's (`transform`)
  composed with Component1's placement in the design: a part the design's
  root places at (0, 0, 10) inserted at (5, 0, 0) is at (5, 0, 10), where
  it was in the design. A mount placement (`mount`) uses the design's
  mount frames in Component1's coordinates.

- **References.** Joints, parameters and references into the inserted
  design go as they go into Component1, without the wrapper level: a
  joint of the parent on a part inside it names `"part:1/Key:1"`, not
  `"part:1/Component1:1/Key:1"`. The link records what it stands for in
  its `tree`'s `top` (`component` and `occurrence`, the design's uids, and
  `placement`, Component1's placement there).

- **Read again** (`update_link`, `update_links`, opening the design, Edit
  in Place taken back): while the design keeps that shape it is read as
  its one component again; a new placement of the component in the design
  moves the occurrences of the linked component with it, moves made here
  kept. Once the design has root content or a second component, its whole
  structure comes in ([When the inserted design gains a second
  component](#when-the-inserted-design-gains-a-second-component)). A link
  that came in with its root stays so when the design later has one
  component again.

- **Edit in Place** of such a link gives the design the assembly around
  it in the design's root coordinates (through Component1's placement).

- A new design opens with Component1 active.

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

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A design linked with its
components](linked-designs.md#a-design-linked-with-its-components),
for library parts:

- **Linked** (`insert_component` with `library`, the default): a library
  design that has components placed in its root and at least one joint
  or as-built joint that is not suppressed comes in as a linked file with
  components does: the linked component (named after the designation,
  with its `library` record) holds the root's own bodies (often none:
  `linked_tree`), each component of the design becomes a read-only
  component of its own placed as the design places it and grounded as
  there, and the design's joints, as-built joints, rigid groups and
  supported constraint sets and motion links are features of the
  components they belong to, on fixed frames, with their limits. The
  design is read at rest, in its row. Its mount frames work as for any
  library part. A design of one component in an empty root comes in as
  that component ([A design linked with its
  components](linked-designs.md#a-design-linked-with-its-components)).

#### Joints > Joints in library designs > Joints of library designs with options

```json
{"cmd": "insert_component", "library": {"id": "test-hinges", "url": "https://example.org/hinges.git",
 "rev": "v1.0.0", "component": "hinge-box"}, "parameters": {"Open": "60 deg"}}
```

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

## Ground first component

Preferences › Design › Ground first component (off by default) grounds the first component of a design, so that it is not
dragged away from the design origin by mistake. Two places use it:

- **Commands**: with `Document::set_ground_first_component(true)`, an
  edit that places a new occurrence in the root while the root held no
  occurrence before it grounds that occurrence (the first, by uid, when
  it places several) in the edit's own undo step: `create_component`
  (New Component, also the Browser's), a feature's New Component
  operation, `insert_component` (a file or a library component), and any
  other edit that places one there. One undo step takes back both. An occurrence
  the edit only moved into the root, one placed beside another occurrence
  of the root or inside another component, and every later one stay as
  they are. `ground_occurrence` frees it as any other.

## The first inserted occurrence grounded

The first component a person inserts into an empty assembly is grounded
as the base the rest is joined to: `insert_component` with
`"ground_first": true`, which the application's inserts send (Insert
Component of one design or several, a design dropped in, a file imported
into the design, From an Open Design…, Insert from Library, Place
Component's drop-in, Insert from Community). Scripts and agents that
leave it out place as before.

## Component links in copies and moves

- **Copies** (`paste_new`, `make_unique`, `insert_component` without
  `link`): geometry in the copied component, or in a component placed in
  it, is the copy's own, seen at the copy's occurrence. Geometry outside it
  stays the original's, seen where it was picked, and only the link's
  `target` is the copy's. A link whose two paths lead through another
  placement of the copied component is the copy's own as well: the feature
  refers to a part of its own assembly, whichever placement it was picked
  in. A Pocket Insert in the component seats the copied part in the copied
  target.

## When components were made and copied

The `timeline` query, when the design has any:

- `entries`, in timeline order, each with
  - `occurrence`: the occurrence the operation placed (one entry each);
  - `kind`: `new_component` (`create_component`), `paste`
    (`copy_occurrence`), `paste_new`, `move_features` and
    `move_to_component` (`move_to_component` without and with a new
    `destination`; `move_history_into_component` is `move_features`, in the
    place of the feature it takes away), `insert_component` and
    `insert_from_library` (`insert_component` with `link` false, or of a
    component the design has already in the same values);
  - `name`: the occurrence's name now (`Bolt:2`); `component`: what it
    places; `parent`: the component it is placed in;
  - `position`: the number of features before it. Several entries can have
    the same one; `paste_new` is right before the features it copied;
  - `before_marker`: whether it is before the timeline marker.

## Gap: a threaded end in an ordinary body

A threaded end ([Threaded ends](linked-designs.md#threaded-ends)) needs no
threaded end on the other side. Placed by `insert_component`'s `mount` in a
hole of an ordinary body, or an inside end on a pipe's end or a stub of one,
it goes in until its **shoulder** stands at the hole's rim plus the
**gap**, its own default. The joint has a Gap as a joint of two threaded
ends has, and holds it at each recompute, when the hole or the size changes:

- The placement writes `thread_end` into the `frame_override` of the body's
  side. There the joint reads the hole's or the round end's wall anew each
  time: its thread, when the wall has one (a tapped hole or a thread
  feature, in a linked component too), with the wall's length and rim, in a
  body scaled after its thread at [the size it has
  there](core.md#the-thread-of-a-body-scaled-after-it); else its diameter.

- A hole without a thread takes the end when its diameter is the thread's
  bore or outside diameter, or lies between them; a round end without a
  thread takes an inside end the same way. When the end is placed in a wall
  of another diameter, the joint stands at the picked rim, as a pin's does.

- The rim is where the wall ends, a countersink or a chamfer over it
  included: the shoulder stands on the face around it.

- An outside end **without a shoulder** goes in by the smaller of the two
  usable lengths, and in a hole that is open at its far end and has no
  thread by its own.

- A frame without `thread`, a pin's and a screw's stand at the hole's rim
  as before, and so does every joint without `thread_end`.

`threads` of the `joints` query, `joint_gap`, `mount_preview` and
`insert_component` are as for two threaded ends. A body's side can have
these notes besides those of the table above:

| `note` | When |
|---|---|
| `diameter` | the hole or the round end has no thread, and its diameter no longer takes this one |
| `floor` | the end reaches the bottom of a hole that is not open at its far end |
| `out` | the gap is as large as the length of the end, so that it no longer goes in |

```json
{"kind": "rigid", "a": {"occurrence": "Nipple:1", "geometry": "F6"},
 "b": {"geometry": {"body": "F1.b0", "face": "F2:side0"},
       "frame_override": {"origin": [0, 0, 20], "z_axis": [0, 0, 1], "thread_end": true}},
 "flip": true, "gap": 2}
```

## Linked designs

A component inserted with `insert_component` and `link` (its default) is
a **linked component**: it shows a design file (or a library's design) and
changes only with it. `insert_component` itself, its fields and the
occurrences it places are in
[Components and occurrences](assemblies.md#components-and-occurrences). A
link holds its design in one of these forms:

- **Flat** (a plain link): the design's visible bodies as one base feature
  of the linked component, its faces `<feature>:import(<j>)`; for a design
  without components, a library part, and chosen parts.

- **With its sketches and construction geometry** (`references`): a flat
  link of a design that shows sketches or construction features
  ([Linked sketches and
  construction](#linked-sketches-and-construction)).

- **Chosen parts** (`parts`): only chosen occurrences and root bodies of
  the design ([Linked parts of a design](#linked-parts-of-a-design)).

- **With its components** (`tree`): the design's components, occurrences
  and joints, read only, so that its occurrence can be made Flexible
  ([A design linked with its
  components](#a-design-linked-with-its-components)).

- **With options** (`parameters`, `config`): a derived part of the design,
  or the tree with options, read in a row and values
  ([Options of inserted components](parameters.md#options-of-inserted-components)).

- **A circuit board** (`insert_board`,
  [Circuit boards](manufacturing.md#circuit-boards)) and
  **an envelope** (`set_link_envelope`, Show as Envelope).

## Names and ids of a linked design's bodies

- **Names.** A linked design's bodies take its names on `insert_component`
  and follow its renames on `update_link` / `update_links`, a name given
  here staying (`document/linked_names.rs`); this holds for surface and
  solid bodies alike.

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

**A plain link that starts to show sketches.** A plain link (no
`references`, `parts`, `envelope` or board; no `tree`, or the `tree` of a
design linked as its one component with nothing placed in it, no options)
whose design comes in flat and shows a sketch or construction feature is
read as `insert_component` reads it fresh (`mixed_read`) by `update_link`,
`update_links` (also on open) and Edit in Place taken back, also when its
file did not change (a file without any sketch or construction feature in
its text is not read for it): its bodies in the base feature, which
becomes `linked_tree: true`, keeping their numbers by their sources
(`keep_source_numbers`; a link of the one component recorded them in that
component, `F2.b0`, and they are matched through its occurrence, `O1/F2.b0`,
as the whole design's read records them: `through_occurrence`), the names
given here and their materials as any Update Link; every sketch and
construction feature of the design added after the base feature and
recorded in `references` (`top` true when the design is read as its one
component, the link's `tree` then dropped). Its line is `<component> is
updated from <path>`, and it is listed in `updated`. After it the link is
read as any link with `references`. A design that shows none is read as a
plain link. Likewise a derived-part link without `references` takes them
when the design read again in its new row, values or file shows one.

**Chosen parts linked whole again.** `set_link_parts` without `parts`
(the whole design again) of a link of chosen parts whose design comes in
flat and shows a sketch or construction feature links it as
`insert_component` links it fresh, in the same undo step `Choose Linked
Parts of <name>`: the bodies in the base feature (`linked_tree: true`),
those chosen before keeping their numbers by their sources and the gained
ones after them, every sketch and construction feature after the base
feature recorded in `references`, `parts` and `tree` dropped. The answer's
`parts` is null.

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

## Saving a component as a design

- **Replace with a link** (`replace`): after the file is written, the
  component in this design becomes a linked component of it (as
  `insert_component` links one), in one undo step (`Replace Box with a
  Link to Box.mitcad`): its features and the components only it holds go,
  with the occurrences placed in it; a base feature where its first
  feature was, or the feature that made it or a component that goes with
  it, holds the bodies it shows (the visible bodies of it and of
  the components inside it, where its first occurrence places them, in
  its coordinates, keeping their materials, appearances and names, as the
  bodies of an inserted link have the names of its design: [Names and ids
  of a linked design's bodies](#names-and-ids-of-a-linked-designs-bodies),
  and their print orientations as directions turned with the bodies, a
  print bed face by its outward normal (a cut's wall in a sheet by either of
  its names); also the appearances of their
  faces, which the base feature's `bodies` record as given by the file
  (`face_appearances`), so that a face follows the file when the link is
  read again, with the filament materials that some of them have
  (`face_materials`));
  its mount frames and those of the components inside it, each name once, become
  joint origins on fixed planes, as those of an inserted link; the feature
  of another component that made it, or a component that goes with it,
  goes (a new-component operation) or takes its bodies out of the design
  (`remove_body`, for Create Components from Bodies), and so does a body
  transfer's source; a feature
  outside that stands before the component had such a body goes on reading
  the old one. One of these that is suppressed or failed brought no body in:
  it goes, the body stays where it is, and the new design holds its copy of
  the body suppressed. Its
  occurrences, their placements, grounding and visibility stay. What
  refers to its bodies from outside (joints and their origins, links of
  other components' sketches and features, the picks of annotations,
  print plate items of its bodies, comment targets and the drawings'
  recorded view bodies and picks) follows: body ids become the base
  feature's, face, edge and vertex names its faces', and an occurrence
  path through it ends at its occurrence. The body link maps of features
  outside it (`object_links`, `body_links`, `tool_links`, a derive's and a
  construction feature's `links`) are re-keyed to the base feature's
  bodies where their link is seen in it, and their links' `source` and
  `target` through it end at its occurrence too. Refused while a feature
  of it is after the timeline marker, for a component a combine made, for
  one without bodies to show (unless it holds nothing at all, no feature
  and no occurrence: then its link's base feature holds no bodies yet,
  as New Component's In Its Own File makes it), while a component inside it is placed in it
  more than once (`Box cannot be replaced by a link while Pin is placed in
  it more than once`: the references to its body name no placement, so
  they could not follow the right base body), while a construction
  plane, axis or point outside it is on its sketches or construction
  geometry or those of the components in it (`datum_links` seen in it:
  `Box cannot be replaced by a link while Plane4 is on Plane2 in it: …`),
  and while a hub's Shaft Spline outside it mates with a shaft's spline in
  it (`mate_link` seen in it: `Shaft cannot be replaced by a link while
  Shaft Spline2 mates with Shaft Spline1 in it: …`; give the hub's spline
  its own `standard`, sizes and `angle` in place of its `mate` first) or a
  hub's keyway with a shaft's keyway in it (`… a linked component keeps no
  keyways to mate with; give Shaft Groove2 its own size and angle first`),
  since a linked component keeps none; nothing is written then. The links
  of linked components inside it are read from `base` as well (a design
  never saved has no folder of its own). The link's path is relative to
  `base` when the file is in the design's project (or, for a design in no
  project, in its folder), so that it is followed when the design opens
  ([Components and occurrences](assemblies.md#components-and-occurrences)).
  Before it replaces a component, the application asks `link_check` and
  offers to save the file into the project's `folder` instead ([Linked
  designs from outside the project](#linked-designs-from-outside-the-project)).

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

- **Class:** file IO with `path` or `library` (it reads the file or the
  part, as `insert_component` does); with `with`, the model's own, so an
  external client (the MCP server) can run it. `mitcad-cli run` runs it
  like any command.

### Component libraries > Library parts

`insert_component` with `library` instead of `path` inserts a library's
component: `{"id": "<library id>", "url": "<where it was fetched
from>", "rev": "<commit or tag; left out: the newest here>", "component": "<component id>",
"config": "<row>"}` (`config` left out: the table's default), with
`link`, `transform` and `name` as for files; `standard` and `part` below.
The design is read at that version, the row applied to a copy of its
parameters, and:

- linked (default): its visible bodies in a base feature of a new,
  read-only component (one body is named after the designation), its link
  `path` the design's path in the library; a design whose components are
  joined by joints keeps them and its joints, read only, so that its
  occurrence made Flexible moves them ([Joints inside a library
  design](assemblies.md#joints-in-library-designs)), also
  when inserted with options ([Joints of library parts with options and
  between parts](assemblies.md#joints-of-library-designs-with-options));
  a design of several parts makes a component per part ([Library designs
  of several parts](#library-designs-of-several-parts));

- a copy (`"link": false`): the design with its history in the row (the
  table is not copied), editable.

### Component libraries > Library designs of several parts

```json
{"cmd": "insert_component", "library": {"id": "test-cases", "url": "https://example.org/cases.git",
 "rev": "v1.0.0", "component": "case"}}
{"cmd": "insert_component", "library": {"id": "test-cases", "url": "https://example.org/cases.git",
 "rev": "v1.0.0", "component": "case", "part": "lid"}}
```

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

- **What a body is made of** is what the source design makes it of: the
  body's own material there, else the default material of the nearest
  component up its path in the source, else the source's root's. Its
  appearance is the body's own there, else the appearance of the
  component whose default material it takes; without either it shows its
  material's look.

- **Built-in materials and library appearances** are taken by their ids.
  **A material of the source design's own** (made there, or brought from
  a material library, with its `reference`) is copied into the design
  once and found again for every further body and insert: the same
  material by its id, else one of the same name (a numbered copy's name,
  `Oak (2)`, counts) or of the same material library `reference`, the
  design's own or a built-in, **whose density and every property agree**
  (Young's modulus, Poisson's ratio, yield and tensile strength,
  elongation, the endurance limit, the thermal values, the stress–strain
  curve and the S-N curve, point by point; a value or curve not given
  agrees only with one not given). A material with print settings (a
  filament) is found by its id or name only, not by its `reference`: one
  made from the built-in PLA (`based_on`) keeps that one's reference and
  values, and comes with its own name and print settings. A material of
  the same name with another value is a material of its own: an S355J2 of
  355 MPa from a thin component and one of 295 MPa from a thick component
  are `S355J2` and `S355J2 (2)`, and each body keeps its own strength, whichever
  component came first. This holds for an insert, linked or as a copy,
  for an update of a link and for `replace_component`; a design saved
  before keeps the materials it has until a link of it takes a changed
  source. A copy brought in gets a free id and name (`oak_2`, `Oak (2)`)
  when the design has another material of that id or name. The source's
  own appearances come
  the same way (their images from where the source keeps them: a
  library's embedded, a file's by their absolute path); one whose image
  cannot be read is left out, and the body shows its material's look.

- **Linked:** each body of the base feature takes its source's material
  and appearance as its own (`material`, `appearance` in the `bodies`
  query), and its entry of the base feature's `bodies` records them.
  When the link is read again (`update_links`, `update_link`,
  `update_library_parts` with another version or row), a body whose
  material is still the one its source gave takes the source's new one;
  a material set on the inserted body by hand (`set_body_material`) or
  by a material binding (`set_body_material` with `expression`) stays.
  Appearances follow the same rule. The bodies of a component replaced by
  a link to its saved design (`save_component_as_design` with `replace`)
  record the material and appearance they have of their own as given by
  the file, and follow it alike. So do those made of the default material
  of a component inside the replaced one: that material, and the
  appearance chosen with it, become the linked body's. A link shown by its
  envelope keeps its bodies' materials as they are.

- **Ribs and spars:** the material that a [Wing
  Structure](solid-features.md#wing-structure-ribs-and-spars)
  gives a rib or a spar is that body's in every link of the design, plain,
  with its components or with options, and the body follows it by the same
  rules.

- **Grain directions** ([A body's grain
  direction](build.md#a-bodys-grain-direction)): a body with one of its own
  in the source design (`set_body_grain`) has it in the linked body too, in
  the linked body's coordinates: turned, once, as the design places the body
  where the linked component holds it turned, never moved. It is there after
  an insert of the whole design, of chosen parts, with its components, with
  options or from a library, and it runs the same way on the board however
  the component is moved or turned. The base body's entry records it
  (`grain`: `[x, y, z]`; a component linked with options in its link's
  `given`), and it follows the source by the rule of the appearances: a
  changed or cleared direction comes when the link is read again, while a
  direction set on the linked body by hand, or cleared there, stays. A body
  without one in the source has none here: its textures run along each
  face's longest side. A linked Build panel's own Grain is not brought.

- **Painted faces:** a face that shows another appearance than its body in
  the source design shows it in the linked body too, when the
  link is made and when it is read again, also in a design linked with its
  components: one of its own (`set_face_appearance`), that of a feature
  whose face it is (`set_feature_appearance`), or the look it keeps of the
  body it came from (`keep_appearances` of a Combine and other features).
  Each such face is found on the body's shape
  there; it is the linked face `<feature>:import(<n>)` at the
  same place among the body's faces (`n`: the body's first face plus that
  place). The appearance comes as a body's does, and the base body's entry
  records it (`face_appearances`: appearance ids by `n`, written as text,
  `{"2": "blue"}`). When the link is read again, a face whose appearance
  is still the one its source gave (or that has none where the source
  gave none) takes the new one, or loses it when the source's face shows
  its body's look again; a face painted on the linked body by hand
  (`set_face_appearance`) or bound to an expression keeps its own. The
  other faces show the body's appearance. A component linked with options
  (a derived part) brings them by the same rules: its part names each face
  of the source's bodies `<part>:part(<name>)` after the name the face has
  there, so each painted face found is the part's face
  `<part>:part(<name>)`; a square end's face of a part cut to length (its
  library's `build` names the length's parameter) is the part's end face
  `<part>:end_a` or `<part>:end_b`, as the part names it. The link's
  `given` records them per body (`faces`: appearance ids by the part's
  face name).

- **Filament materials of painted faces:** the filament material of a face
  (`filament_material` of `set_face_appearance`) comes with the face's
  appearance, as a definition brought in as a body's material is, and is
  recorded beside it (`face_materials` of the base body's entry, by `n`, or
  of the link's `given`, by the part's face name). When the link is read
  again it follows the source, unless the face has another appearance,
  another filament material, or none, set here. A design saved before takes
  these materials, and the looks of features and of Keep Appearances, when
  the linked file has next changed.

- **A reference wing** (`source_use` of a [Wing
  Structure](solid-features.md#wing-structure-ribs-and-spars)): a body that the source
  design counts only as a reference is one here too, so the wing and its
  structure are not both in the masses, parts lists, exports and prints. Its
  entry of the base feature's `bodies` has `"reference": true`, and the wing's
  and its structure's have the same `wing`, a text that tells the wings apart
  when their bodies are copied (`copy_bodies`); a component
  linked with options takes it from the source as its part evaluates it. It
  is read again with the link.

- **A copy** (`"link": false`) brings the materials and appearances with
  its bodies and components as every copy of a design does: a body's own
  material stays the body's, a component's default its copy's (the
  source's root's default the new component's). A material equal to one
  brought before is that one; another is a copy with an id and name of
  its own. A material the source has in a built-in's place (its own
  `steel`) comes as a copy too and leaves the built-in as it is here.

- **No material in the source:** a body whose source design names no
  material for it gets none of its own. It is made of the design's
  default material, named as the body's component's or the root's
  (`set_component_material`), and of no material where the design names
  none: no density and no mass, never a silent steel.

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

- **A body that a value takes away or brings back** (a feature suppressed
  while `Seal == 'No'`): each body of the part keeps its number
  (`<part>.b<number>`) while the link lasts. The link records which body
  of the source each number is (`given`, by number: `body`, the
  occurrences it is placed through and its id there, `O1/F3.b0`). The
  number of a body that went stays unused, and a body the source shows for
  the first time takes the next number after every recorded one. So
  everything that names a body by its number means the same body of the
  source, whichever others it shows: its material, appearance, painted
  faces and other attributes, a name given to it here and the name's
  formula, a mass override, a feature that uses it (a Combine's tool), a
  selection set. What names a body that went waits for it and takes no
  other: a feature that uses it fails with `a body it uses is not in the
  linked component with the options it has now` until the source shows it
  again. A link saved before it recorded the bodies numbers them by their
  places, and records them at the next edit that recomputes. When another
  version of a library part, or a changed file, is a design made anew that
  has none of the recorded bodies, its bodies are numbered by their places
  again. A BUILD part, which has no link, numbers its bodies by their
  places. Tests:
  `core/model-tests/links/src/option_body_numbers_6305_tests.rs`,
  `core/model-tests/links/src/option_body_looks_6301_tests.rs`.

- **Linked in a row** (a library part with `config`, no `parameters`):
  the design is read with the row's values and its bindings settled, as
  a part with options is: a body's appearance or
  material bound to an option shows the row's (a screw's row of another
  finish), and a feature suppressed by a condition of an option follows
  the row (a pan head screw's other drives). The same when
  `update_library_parts` takes it to another row or version.

- **Links without the materials.** A link whose bodies did not take their
  materials (a link without `looks` in the design file) is read again on
  the design's next `update_links` (and `update_link`) even when its
  source is unchanged, once: its bodies take the source's materials and
  appearances (a design linked with options from the source the design
  keeps), a material set on a body by hand stays, and the line
  `<component> takes the materials of <file>` says so. A source that
  cannot be read, or whose materials cannot be taken, leaves the bodies as
  they are with a line saying why, and is tried again at the next update.
  A link shown by its envelope is not read for this. A link whose bodies
  did not take their grain directions (one without `grain` in the design
  file) takes them likewise, once, when its unchanged source gives any, with
  the line `<component> takes the grain directions of <file>`. Tests:
  `core/model-tests/links/src/linked_grain_7659_tests.rs`.

- **Manual masses.** A link takes the [mass
  overrides](construction-measure.md#mass-property-overrides) of its
  design with every changed file, and one saved before links kept them
  takes its unchanged source's once, with the line `<component> takes the
  manual mass properties of <file>`. Tests:
  `core/model-tests/links/src/linked_masses_8185_tests.rs`.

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

**Inserted parts keep their frames.** `insert_component` (a file or a
library part):

- linked: the design's frames become joint origins of the new component
  on fixed planes where the design has them (in its row), each with its
  `mount`, named `mount:<name>` (`mount:<name> (2)` when the name is
  taken); `update_links` and `update_library_parts` move them with a new
  version or row (one the design no longer has stays where it was); a
  design linked with its components puts a frame of one of its
  components on the component made for it, so that it moves with that
  part ([A design linked with its
  components](#a-design-linked-with-its-components)); a design of
  several parts gives each part its own ([Library designs of several
  parts](#library-designs-of-several-parts));

- a copy: the copied joint origins are the frames (a `mount:<name>` one
  gets its `mount` and its name back).

**Placing by a frame.** `insert_component` with `mount`:

```json
{"cmd": "insert_component", "library": {"id": "test-mounts", "url": "...", "rev": "v1.0.0", "component": "bin1x1"},
 "mount": {"frame": "foot",
           "at": {"occurrence": "Baseplate:1", "geometry": "F9", "point": [68, 21, 5], "toward": [0, 0, 1]},
           "rotate": "90 deg", "offset": 0, "flip": false}}
```

- `frame`: the part's frame (its name; the first frame when left out).

- `frame_choice`: `"fit"`, instead of `frame`: the frame that fits what was
  picked ([The frame that fits](#the-frame-that-fits)). With `frame` it
  changes nothing.

- `at`: what was picked, as a joint's origin from the active component:
  `occurrence` (a path, uids or names; empty: its own geometry),
  `geometry`, the click's `point` and the way `toward` the viewer, both in
  the active component's coordinates, where the design shows what was
  picked; or `frame`, the name of one of its
  mount frames, instead of `geometry` ([Placing on a hole
  frame](#placing-on-a-hole-frame)).

- `rotate` (an angle about the frame's z; a number is radians), `offset`
  (a length along it: a gap) and `flip` (the target turned over: a
  plane's other side, a hole's other end).

- `gap` (mm, 0 or more): the joint's Gap where two threaded ends meet
  ([Gap](assemblies.md#gap-joints-of-threaded-ends)); left out: the ends'
  default. Unused elsewhere.

- `size`: `"by_diameter"` or `"by_hole"`, the part's size from the hole it
  goes into, its thread or its diameter ([Placing on a hole
  frame](#placing-on-a-hole-frame)); left out: as its row and options say.

- `size_kept`: with `size` and `frame_choice`, the names of the frames
  whose size does not follow the hole, because a person set it.

- `aim`: `{"occurrence", "geometry", "limit"}`, what the joint's z axis is
  turned towards, as a pipe's to an end a little aside ([Piping](build.md#piping));
  `limit` is the angle allowed at each end, radians.

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `system` (a grid's) or `systems` (a foot's), as the names they are now, `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design; inside a flexible occurrence where its joints stand now, [Frames in flexible occurrences](#frames-in-flexible-occurrences)) |
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `show_origins` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options); `looks` (true: also what its bodies show, [What a placed part shows](#what-a-placed-part-shows)); `sizes` (true: also `sizes`, the frames whose size a hole can choose, [Placing on a hole frame](#placing-on-a-hole-frame)); `modeled_threads` (a library's component: as the insert has it, [Modeled Threads](#modeled-threads-of-a-library-component)); `properties` (true: also `volume`, of its bodies together, mm³) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options; a grid's `system` and a foot's `systems`); with `mount` what the placement would do: `frame` (with `frame_choice`, why it was taken, when that was asked for: [The frame that fits](#the-frame-that-fits)), `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), `edge` (an edge placement, [Edge to edge](#edge-to-edge); null for any other), `zones` (a foot aimed at a grid, also when refused: [A foot's cells and the grid's zones](#a-foots-cells-and-the-grids-zones)), or `problems` with the refusal (a part too tall for the grid's `height` too); with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message`; nothing changes |

`analysis_shape` with `{"shape": "mount_preview", ...}` and the same
fields gives the part's bodies where the placement puts them, in the
design's coordinates; without `mount` where `insert_component` without
`mount` and `transform` drops the part in, at the active component's
origin (Place Component's preview before a pick). `mount_frames` is class
`model`, `mount_preview` `file IO` (it reads the part as
`insert_component` does); with `library` (and no `path`, `base`,
`copy_into_project` or `parts`) both are `model`, as `insert_component`'s:
a library not installed is refused.

### Mount frames > Systems

- Placing a foot on a grid (`insert_component`, `mount_preview`) is
  refused only when the grid names a system, the foot names systems and
  none of them is the grid's: `This component is made for another grid
  system than the grid it is placed on.` A grid or a foot without a system
  keeps the pitch and footprint rule.

- The answers' frames (`mount_frames`, `insert_component`'s `frames`,
  `mount_preview`'s `frames`) give a grid's `system` and a foot's
  `systems` as the names they are now.

### Mount frames > Edge to edge

The plan (`mount_preview`, `insert_component`'s `mount`) gives `edge`:
`{"frame": "TopEdge", "feature", "occurrence", "path", "cell", "cells",
"shift", "start", "along", "across", "pitch"}` (the target's frame, its
cell along the edge from 0, the edge's cells, whole cells from the frame;
where the cells are, in the design: the first cell's centre at the
frame's height, the way along the edge, the way across the face into the
target from its front, and the pitch along the edge), `null` for any
other placement. A pick of the target's edge frame itself (its joint
origin, `{"occurrence", "geometry": "F12"}`, which lies in the side face)
places as a pick of that face, by that frame; without a `point`, on the
frame's own cell.

### Mount frames > Origins of inserted components

A component's origin and joint origins can be hidden for it alone: the
display's folder `origins` (`set_folder_visible` with `"folder":
"origins"`, labelled `Show Origins of <component>` / `Hide Origins of
<component>`, an undo step that recomputes nothing; the `document` query's
`display.folders.<component>.origins`, saved with the design).
`insert_component` takes `show_origins`: left out, a library component's
are hidden and a design file's shown; `false` hides a file's too, `true`
shows a library component's. The setting is part of the insert's own undo
step and applies to the components the insert makes (not to another
occurrence of one the design had). Hidden, they are not drawn or picked in
the view; placing by them, Joint and the queries work as when shown.
`mount_preview` takes `show_origins` and does not use it.

### Mount frames > A foot's cells and the grid's zones

**Several cells at once** (Place Component). The app chooses several
cells of one grid before Place and places them as one command array of
`insert_component` with `mount`, one per placement, each `at` aimed at
the middle of its footprint on the grid's plane with `toward` the grid's
z, so that each lands on its cells; the array is one undo step and a
refused entry takes the whole array back. Each entry's cells are checked
against the joints already there, those the entries before it made
included, so an overlap is refused as a taken cell. The app checks its
chosen cells among themselves and against `zones.taken` before Place
([app/COMMANDS-2.md](../../../../app/COMMANDS-2.md#component-libraries)).

## The index of a library

A library may have a file `mitcad-library-index.json` beside its manifest
with what the lists read from its designs (the format:
[docs/libraries.md](../../../../docs/libraries.md#the-index)). The library
command `library_index` ([Library commands](#library-commands)) writes it:

- `library_show`, `library_search` (`part_number`), `library_configure`,
  `library_build_candidates`, the `installed_libraries` query and the
  Build parts a feature chooses by itself (Mount Component's slot nut)
  read a component's table, options, form fields, part numbers and parts'
  frames from the index of the version they read. Their answers are the
  same as without it. An entry is used only while the version's design is
  the one it was made from (by the id git gives the file); else, and in a
  version without an index or with one of a newer format, the design is
  read. `insert_component`, `update_library_parts` and `library_diff` read
  the designs.

## Placing on a hole frame

```json
{"cmd": "insert_component", "library": {"id": "test-pins", "url": "...", "rev": "v1.0.0", "component": "round-pin", "config": "6x40"},
 "mount": {"frame": "outside", "at": {"occurrence": "Clevis:1", "frame": "pin"}, "size": "by_diameter"}}
```

`at` names the hole's frame in one of these ways, for `insert_component` and
`mount_preview` alike:

| `at` | The frame |
|---|---|
| `frame`: its name, without `geometry` | the mount frame of that name of the occurrence's component or of one placed in it (the `mount_frames` query lists them); a `face`, `grid` or `foot` frame can be named so too, for a frame that goes on it |
| `geometry`: its joint origin (`"F9"`) | that frame; also the joint origin on a derived part's frame (`{"mount": "F7:mount(hole)"}`) |
| `geometry`: the hole's rim or round wall | the `hole` frame of the component at the end of the hole the pin goes in from (`toward`, the other end with `flip`), when one lies there within 0.01 mm with its z out of the hole; without one, the rim or the wall itself. A `shaft` frame only |

The answers of `insert_component` (in `mount`) and `mount_preview` have, when
known, `target.frame` (the name of the frame it goes on), `target.diameter`
(the hole's or the shaft's, mm), and `size`, or `size_problem` where
`by_hole` chose none. The preview's frames and shape are those of the size
chosen.

### Placing on a hole frame > What a placed part shows

`mount_preview` with `"looks": true` also answers `looks`: what each body of
the part shows once it is inserted, for a picture of the part before it is in
the design (Place Component draws it so). One entry per body, in the order of
the bodies in the shape that `analysis_shape` `mount_preview` gives (the only
body itself, else a compound of them):

- `appearance`: the body's, as the `appearances` query lists one (without
  `bodies`, `faces` and `features`), in the row and the values asked for;
  null for the default look. It is the appearance `insert_component` gives
  the body.

## A linked skeleton's parameters

A design linked as a
[skeleton](solid-features.md#linked-designs-without-bodies)
(linked whole for its sketches and construction geometry, with bodies or
without) gives its user parameters to the design that links it: one set of
values for every design made around it. They are parameters of the kind
`linked`, used by name as the design's own are: in features, sketch
dimensions, user parameters, options of other components (`parameters` of
`insert_component`) and `{param:Width}` in properties and drawing texts.

## Threaded ends

- `mount_frames` lists a frame's `thread` evaluated: `side`, `designation`,
  `standard`, `major_diameter`, `pitch`, `length`, `shoulder` (null without
  one) or `rim`, and `gap` when it gives one; for an occurrence with the
  values of its row. `mount_preview` and `insert_component`'s `mount` give
  `threads` where two threaded ends meet, as `joint_gap` does; the
  placement is at the default gap.

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

```json
{"cmd": "insert_component", "library": {"id": "mitcad-parts", "component": "iso4762", "config": "M6x20"},
 "modeled_threads": true}
{"cmd": "set_component_parameters", "component": "ISO 4762 M6x20", "modeled_threads": false}
```

## Libraries for a newer MitCad

**What is refused.** `insert_component` and `update_library_parts` with a
version for a newer MitCad fail with `Example bolts needs MitCad 0.97.0 or
newer`, and nothing changes; without a version, or with `HEAD`, they take
the newest that works. A design whose component is of such a version keeps
the bodies saved with it, and `update_links` says why.
`community_library_fetch` without a version gets the newest that works;
named, one for a newer MitCad is refused before any file of it is
downloaded, also when the cache has it:

```json
{"error": {"class": "needs_mitcad",
  "message": "Example bolts needs MitCad 0.97.0 or newer",
  "detail": {"library": "Example bolts", "mitcad": "0.97.0"}}}
```

## The frame that fits

A component with several mount frames, a press end and a threaded end, goes
in by the one that fits what was picked when the placement asks for it with
`frame_choice` `"fit"` instead of naming a `frame` (`insert_component` and
`mount_preview`; Place Component's Mount Frame *Automatic* asks so). Without
`frame` and `frame_choice` the first frame is used.

## Pipe ends

- `mount_frames`, `mount_preview` and `insert_component` give a frame's
  `port` with the values of its row.

### Mount Component on a flat face > Failed features of a placed part's source

```json
{"cmd": "insert_component", "library": {"id": "mitcad-parts", "component": "star-knob-d25-m5"},
 "parameters": {"D": "15 mm"}}
→ {"component": "C1", …,
   "link_messages": ["Star knob D25 M5: Lobe 1 in Star knob D25 M5 could not be built: the cylinder does not touch any participant body", …]}
```

Code: `core/model/src/source_failures.rs` (what counts, the texts, the
link's warnings), `core/model/src/document/unbuilt_bodies.rs` (what a
reading keeps and says), `core/model/src/features/derived_part.rs`. Tests:
`core/model-tests/links/src/source_failures_7658_tests.rs`,
`core/model-tests/api/src/linked_failed_bodies_7200_tests.rs` (every reading)
and `cli.source_failures_reported` with the geometry kernel.

## Standards by region

A component with rows has `regions_by_standard` beside its `standards`: an
object with the regions of each of them, those not known left out. By it a
picker finds the row's standard of its user's region, and gives it as
`library.standard` of `insert_component`:

```json
{"standards": ["ISO 2338", "JIS B 1354"],
 "regions_by_standard": {"ISO 2338": ["international"], "JIS B 1354": ["japan"]}}
```

## Frames in flexible occurrences

The mount frames of what a flexible occurrence moves are where its joints
stand now, at every depth of nesting
([Flexible subassemblies](assemblies.md#flexible-subassemblies)):

- `insert_component` with `mount` and `mount_preview` place on them there.
  While a component is edited inside a flexible occurrence of it, a click's
  `point` and `toward`, and the answers' `at`, `world`, `zones` and `edge`,
  are where the design shows the picked component; `placement` stays the
  new occurrence's in the active component, whose own joints may stand
  elsewhere.

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through existing commands, with no command of its
own:

- `insert_component` with `"link": false` of the imported design written
  to a temporary file named after the imported file (`name`: the file's
  name without its extension): a copy with its history, its parameters,
  its bodies' materials and an assembly's components (an `.iam` file's
  structure as a subassembly); or, in a project with versions, with
  `"link": true` and `base` of the design written as a `.mitcad` file of
  its own next to the open design, linked so that several designs share
  it. A `transform` places it where a file was dropped.

### Import and export > Saving an assembly as a single body

- **The file.** A single-file design (version 2), written atomically; it
  opens, and inserts with `insert_component`, as a design with one
  component (the root) and one body, which drawings draw as any body.

### BUILD: profile assemblies > Sources

A source is read from the library when it is first used (class `remote`,
as `insert_component` with `library`). After that the design needs no
library to open or recompute. A source that no derived part uses
is removed with the last one, in the same edit; a source no derived part
has used yet (one a file brings along) stays until one uses it and that
one goes.

### BUILD: profile assemblies > derived_part

A library part or a linked design inserted with options
(`insert_component` with `parameters`) is a derived part too: its
component is linked, `link.feature` the derived part, and the source's
rules hold for its values ([Options of inserted
components](parameters.md#options-of-inserted-components)).

### BUILD: profile assemblies > Classes

- With a library's part, `part.library` and `part.component` (`rev` and
  `config` optional; `rev` left out: the newest version installed), they
  and `build_edit` with `part` are class `model` as well: over MCP they run
  when that library is on this computer, by the rule and with the refusals
  of `insert_component` ([docs/mcp.md](../../../../docs/mcp.md), *Installed
  component libraries*), and never read the network. The `build_preview`
  query likewise.

### Casework > Hinges and drawer slides

`add_casework` takes `hinges` and `slides`, each a library part as
`insert_component`'s `library` (`{id, url, rev, component, config}`,
[Library parts](linked-designs.md#library-parts)):

| Field | Type | Where the parts go |
| --- | --- | --- |
| `hinges` | a cabinet with `doors` | each door's back (y = 0), the cup's centre 22.5 mm in from its hinged edge (a single door and the left one on the left, the right one on the right), the first and the last hinge 100 mm from its bottom and top, the others evenly between; two hinges up to 900 mm of door, three up to 1500 mm, four above (counted from the door's height when the casework is made) |
| `slides` | a cabinet with `drawers`, a drawer | a pair for each drawer at its front (y = 0) and halfway up its box: a cabinet's on its sides' inside faces, a drawer's on its slides' planes (`slide_clearance` out from its sides) |

## Piping

**Fields of `build_piping`** (each may be left out):

- `at`: what it is joined to, as `mount.at` of `insert_component`: a pipe
  end by its `frame`, a point (`point`) anywhere on a placed piping
  component (its free end nearest to the point), a round end or a hole of
  any body, a flat face or a plane. Without it the component goes to the
  origin of the active component.

- `modeled_threads`: the component's threads cut into its body, as
  `insert_component` has it; without it they are thread data. Nothing for a
  component without threads to model, and for what `flange_set` adds.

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

### Visibility and display > The eyes of a component's folders

- `origins`: the origins of a component from a library, also one that a
  linked design has from a library, are hidden without an entry; shown,
  they are kept as `"origins": false`, and any other component's hidden
  as `"origins": true` ([Origins of inserted
  components](linked-designs.md#origins-of-inserted-components)).
  Hidden, the component's origin and joint origins are not
  drawn or picked in the view; placing by them, Joint and the queries
  work with them as with shown ones. `insert_component`'s `show_origins`
  sets it for the components an insert makes, in the insert's own undo
  step (a library component's hidden, a design file's shown when left
  out;
  [Systems on mount frames and grid boards edge to edge](linked-designs.md#systems)).
  A library component's, and those of the components inside it, are hidden
  until they are shown here or by `show_origins`, also in a design that has
  no display state of its own. Shown, they are kept in the file as
  `display.folders.<component>.origins_shown`.
  Hidden, it also hides the origin an occurrence's Origin folder's eye
  draws (`set_occurrence_origin_visible`,
  [An occurrence's origin drawn by its eye](assemblies.md#an-occurrences-origin-drawn-by-its-eye)).

### Visibility and display > New content under hidden parents

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library), `import_file`
and `paste_new`, shows those occurrences again as part of its own undo
step, so that what it added can be seen.
