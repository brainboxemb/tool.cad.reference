{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_select",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_select.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_select.json)

2D drafting: Quick Select and Image Adjust

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_select.json)

## Native command JSON Schema

Changes the selection of a drawing's model space or a sheet's paper space (mitcad#4739), which a drafting command started takes: a click (the entity nearest to at within tolerance; cycle goes through overlapping ones, nearest first), a window (wholly inside) or crossing (touching) by corners through the spatial index, all, previous (what the last command took), clear, or set, add and remove by handles; filter (Quick Select, mitcad#5216: the entities of a type meeting a condition on one property) and similar (Select Similar: every entity of the type of handles, or of the selection, alike in compare). rule mitcad (the default): a click replaces the selection, ctrl or shift toggles; classic: a click adds, shift removes. While a command asks for a selection there, clicks and windows add. Entities hidden, on a layer off or frozen, or on a locked layer are never selected. No undo step. Result: count, handles (the first 1000), previous, selecting; a click's picked and under, a window's kind and found, a filter's or similar's found. Its reference: model\_reference \{"command": "drafting\_select"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_select" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` how ` | ` string ` | Yes |  | enum: ` ["click", "window", "all", "previous", "clear", "set", "add", "remove"] ` |
| ` at ` | ` array ` of (` number `) | No | A click's point, in the space's unit | minItems: ` 2 `; maxItems: ` 2 ` |
| ` compare ` | ` array ` of (` string `) | No | how similar (Select Similar): the properties compared besides the type; left out, layer and name |  |
| ` corners ` | ` array ` of (` array ` of (` number `)) | No | A window's corners: where the drag started and ended | minItems: ` 2 `; maxItems: ` 2 ` |
| ` ctrl ` | ` boolean ` | No | Ctrl (Cmd on macOS) held |  |
| ` cycle ` | ` integer ` | No | Which of the entities under the click, from 0, nearest first, around again past the last | minimum: ` 0 ` |
| ` filter ` | ` object ` | No | how filter (Quick Select, mitcad#5216): the entities of a type that meet a condition on one property. Values are typed as the command line reads them, in the space's unit and the drawing's formats; names and texts in any case |  |
| ` handles ` | ` array ` of (` string `) | No | For set, add and remove; how similar: the entities whose like are selected (left out, the selection) |  |
| ` kind ` | ` string ` | No | Left out: a window when the drag goes right, a crossing when it goes left | enum: ` ["window", "crossing"] ` |
| ` replacing ` | ` string ` | No | The handle a cycled click takes the place of |  |
| ` rule ` | ` string ` | No | The click rule; mitcad by default | enum: ` ["mitcad", "classic"] ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` shift ` | ` boolean ` | No | Shift held |  |
| ` tolerance ` | ` number ` | No | How far from at an entity is taken, in the space's unit (the view: 5 pixels) | minimum: ` 0 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` compare `

- ` Array item ` — ` string `: enum: ` ["color", "layer", "linetype", "linetype_scale", "lineweight", "plot_style", "object_style", "name"] `

### Structure: ` corners `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` filter `

- ` append ` — ` boolean `: What include or exclude finds is added to the selection instead of replacing it (false by default)
- ` apply ` — ` string `: include (the default): what meets it is the new selection; exclude: what of the type does not; append: what meets it is added to the selection; enum: ` ["include", "exclude", "append"] `
- ` operator ` — ` string `: greater\_than and less\_than compare numbers, line weights and transparencies; wildcard matches names and texts (\* any characters, ? one, several patterns separated by commas); equals by default; enum: ` ["equals", "not_equal", "greater_than", "less_than", "wildcard", "select_all"] `
- ` property ` — ` string `: layer, color, linetype, lineweight, linetype\_scale, transparency; name (a block reference's block, a hatch's pattern, an image's definition); style (a text's, a dimension's, a leader's); or one of the type's own values as the drafting\_properties query gives them (radius, height, rotation); left out, every entity of the type
- ` scope ` — ` string `: What it applies to: every entity of the space (the default) or the selection there is; enum: ` ["space", "selection"] `
- ` type ` — ` string `: The DXF type (CIRCLE, INSERT, TEXT); left out or multiple, every type
- ` value ` — ` string \| number `: The value compared with: a color as ByLayer, ByBlock, a color's name, 1 to 255 or #rrggbb; a line weight in millimeters, ByLayer, ByBlock or Default; a transparency 0 to 90

### Structure: ` handles `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_select",
    "corners": [
      [
        0,
        0
      ],
      [
        100,
        50
      ]
    ],
    "drawing": "D1",
    "how": "window"
  },
  {
    "at": [
      10,
      0
    ],
    "cmd": "drafting_select",
    "drawing": "D1",
    "how": "click",
    "shift": true,
    "tolerance": 0.5
  },
  {
    "cmd": "drafting_select",
    "drawing": "D1",
    "filter": {
      "apply": "include",
      "operator": "equals",
      "property": "layer",
      "type": "CIRCLE",
      "value": "Holes"
    },
    "how": "filter"
  },
  {
    "cmd": "drafting_select",
    "compare": [
      "layer",
      "name"
    ],
    "drawing": "D1",
    "handles": [
      "2A"
    ],
    "how": "similar"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the selection of a drawing's model space or a sheet's paper space (mitcad#4739), which a drafting command started takes: a click (the entity nearest to at within tolerance; cycle goes through overlapping ones, nearest first), a window (wholly inside) or crossing (touching) by corners through the spatial index, all, previous (what the last command took), clear, or set, add and remove by handles; filter (Quick Select, mitcad#5216: the entities of a type meeting a condition on one property) and similar (Select Similar: every entity of the type of handles, or of the selection, alike in compare). rule mitcad (the default): a click replaces the selection, ctrl or shift toggles; classic: a click adds, shift removes. While a command asks for a selection there, clicks and windows add. Entities hidden, on a layer off or frozen, or on a locked layer are never selected. No undo step. Result: count, handles (the first 1000), previous, selecting; a click's picked and under, a window's kind and found, a filter's or similar's found. Its reference: model_reference {\"command\": \"drafting_select\"}.",
  "examples": [
    {
      "cmd": "drafting_select",
      "corners": [
        [
          0,
          0
        ],
        [
          100,
          50
        ]
      ],
      "drawing": "D1",
      "how": "window"
    },
    {
      "at": [
        10,
        0
      ],
      "cmd": "drafting_select",
      "drawing": "D1",
      "how": "click",
      "shift": true,
      "tolerance": 0.5
    },
    {
      "cmd": "drafting_select",
      "drawing": "D1",
      "filter": {
        "apply": "include",
        "operator": "equals",
        "property": "layer",
        "type": "CIRCLE",
        "value": "Holes"
      },
      "how": "filter"
    },
    {
      "cmd": "drafting_select",
      "compare": [
        "layer",
        "name"
      ],
      "drawing": "D1",
      "handles": [
        "2A"
      ],
      "how": "similar"
    }
  ],
  "properties": {
    "at": {
      "description": "A click's point, in the space's unit",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "drafting_select"
    },
    "compare": {
      "description": "how similar (Select Similar): the properties compared besides the type; left out, layer and name",
      "items": {
        "enum": [
          "color",
          "layer",
          "linetype",
          "linetype_scale",
          "lineweight",
          "plot_style",
          "object_style",
          "name"
        ],
        "type": "string"
      },
      "type": "array"
    },
    "corners": {
      "description": "A window's corners: where the drag started and ended",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "ctrl": {
      "description": "Ctrl (Cmd on macOS) held",
      "type": "boolean"
    },
    "cycle": {
      "description": "Which of the entities under the click, from 0, nearest first, around again past the last",
      "minimum": 0,
      "type": "integer"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "filter": {
      "additionalProperties": false,
      "description": "how filter (Quick Select, mitcad#5216): the entities of a type that meet a condition on one property. Values are typed as the command line reads them, in the space's unit and the drawing's formats; names and texts in any case",
      "properties": {
        "append": {
          "description": "What include or exclude finds is added to the selection instead of replacing it (false by default)",
          "type": "boolean"
        },
        "apply": {
          "description": "include (the default): what meets it is the new selection; exclude: what of the type does not; append: what meets it is added to the selection",
          "enum": [
            "include",
            "exclude",
            "append"
          ],
          "type": "string"
        },
        "operator": {
          "description": "greater_than and less_than compare numbers, line weights and transparencies; wildcard matches names and texts (* any characters, ? one, several patterns separated by commas); equals by default",
          "enum": [
            "equals",
            "not_equal",
            "greater_than",
            "less_than",
            "wildcard",
            "select_all"
          ],
          "type": "string"
        },
        "property": {
          "description": "layer, color, linetype, lineweight, linetype_scale, transparency; name (a block reference's block, a hatch's pattern, an image's definition); style (a text's, a dimension's, a leader's); or one of the type's own values as the drafting_properties query gives them (radius, height, rotation); left out, every entity of the type",
          "type": "string"
        },
        "scope": {
          "description": "What it applies to: every entity of the space (the default) or the selection there is",
          "enum": [
            "space",
            "selection"
          ],
          "type": "string"
        },
        "type": {
          "description": "The DXF type (CIRCLE, INSERT, TEXT); left out or multiple, every type",
          "type": "string"
        },
        "value": {
          "description": "The value compared with: a color as ByLayer, ByBlock, a color's name, 1 to 255 or #rrggbb; a line weight in millimeters, ByLayer, ByBlock or Default; a transparency 0 to 90",
          "type": [
            "string",
            "number"
          ]
        }
      },
      "type": "object"
    },
    "handles": {
      "description": "For set, add and remove; how similar: the entities whose like are selected (left out, the selection)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "how": {
      "enum": [
        "click",
        "window",
        "all",
        "previous",
        "clear",
        "set",
        "add",
        "remove"
      ],
      "type": "string"
    },
    "kind": {
      "description": "Left out: a window when the drag goes right, a crossing when it goes left",
      "enum": [
        "window",
        "crossing"
      ],
      "type": "string"
    },
    "replacing": {
      "description": "The handle a cycled click takes the place of",
      "type": "string"
    },
    "rule": {
      "description": "The click rule; mitcad by default",
      "enum": [
        "mitcad",
        "classic"
      ],
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "shift": {
      "description": "Shift held",
      "type": "boolean"
    },
    "tolerance": {
      "description": "How far from at an entity is taken, in the space's unit (the view: 5 pixels)",
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "how"
  ],
  "title": "drafting_select",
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

## 2D drafting: Quick Select and Image Adjust

The Drawing workspace offers Quick Select and Image Adjust as dialogs
too (app/COMMANDS.md "2D drafting: Quick Select and Image
Adjust"); they run the same commands as the command line's `qselect`,
`imageadjust` and `pdfadjust`:

- **Quick Select** asks `drafting_quick_select_choices` (below) for what
  each choice offers and selects with `drafting_select` `how` `filter`.
  Its *Append to current selection* is the filter's **`append`**: `true`
  adds what `apply` `include` or `exclude` finds to the selection instead
  of replacing it (`apply` `append` stays `include` with it).

  ```json
  {"cmd": "drafting_select", "drawing": "D1", "how": "filter",
   "filter": {"type": "CIRCLE", "property": "layer", "operator": "equals",
              "value": "Holes", "apply": "exclude", "append": true}}
  ```

- **Image Adjust** changes the selected images or PDF underlays with
  `drafting_adjust_image` while its values change (the view shows them at
  once), then merges those steps into one with `merge_undo`; Cancel takes
  them back with `undo` (`keep_redo` false).
- **On the command line** (`drafting_command_line`) a dash before a
  command's name (`-qselect`, `-imageadjust`) runs its steps, as typed
  without it: the app opens the dialog for the name typed alone and runs
  the steps for the name with the dash.

### `drafting_quick_select_choices` query

```json
{"query": "drafting_quick_select_choices", "drawing": "D1",
 "scope": "space", "type": "CIRCLE", "property": "layer"}
```

- `drawing`, `sheet` (its paper space; left out, the model space) as
  `drafting_select`; `scope` (`space`, the default, or `selection`),
  `type` (a DXF type; left out or `multiple`, every type) and `property`
  (left out, or one the type has not: the type's first) as Quick
  Select's `filter` has them.
- Answer: `drawing`; `selected` (how many entities are selected in the
  space: *Current Selection* is offered when there are some); `scope`;
  `types` (the object types of the space or the selection, each `type`
  and `name` as the Properties palette names it); `type` (the type
  chosen, null for every type); `properties` (`id`, `label`: the common
  ones, the type's name or style, its own values); `property` (the one
  chosen); `operators` (`id`, `label`: those that compare it); `values`
  (the texts the value can be chosen from, each as Quick Select reads it:
  the drawing's layers; `ByLayer`, `ByBlock` and the line types; the
  line weights `ByLayer`, `ByBlock`, `Default` and the standard weights
  in millimeters; the colors `ByLayer`, `ByBlock`, the standard colors by
  name and the other colors the entities of the type there have; a
  transparency's `ByLayer` and `ByBlock`; a block reference's blocks, a
  hatch's patterns, an image's files; the type's styles; empty where the
  value is typed: numbers, texts, points, more than 1 000 values).
- It changes nothing and makes no undo step.

Code: `core/drafting/src/quick_select/choices.rs` (`values`),
`core/drafting/src/quick_select.rs` (`Filter::append`),
`core/drafting/src/command/registry.rs` (`Registry::find`, the dash),
`core/model-api/src/drafting_qselect_choices.rs`,
`core/model-api/src/drafting_select.rs`, the app's dialogs
`app/drawings/DraftQuickSelectDialog.cpp`,
`app/drawings/DraftImageAdjustDialog.cpp` and
`app/drawings/DrawingWorkspaceSelectDialogs.cpp`. Tests:
`core/drafting/src/quick_select/choices_tests.rs`,
`core/model-tests/api/src/drafting_dialogs_5453_tests.rs` and the UI test
`tools/ui-drafting-dialogs-test.sh`.


#### 2D drafting > Selection and grips > `drafting_select`

```json
{"cmd": "drafting_select", "drawing": "D1", "how": "window",
 "corners": [[0, 0], [100, 50]]}
```

## 2D drafting: defaults of new entities

The panel's Properties header serves the selection with two more parts:
`drafting_properties`' **`types`** each have a **`name`** too, the type
as Quick Select names it (`{"type": "LINE", "name": "Line", "count":
3}`), which its type filter shows; and the command line's **Select**
(`select`, the panel's Select Objects) asks *Select entities* (clicks,
windows, `ALL`, `P`, `W`, `C`) and makes them the selection on Enter
(`1 entity selected.`, `5 entities selected.`; Enter with nothing
picked is refused and the step stays). With a selection there it takes
that one at once (noun-verb), so the panel clears the selection
(`drafting_select` `clear`) before it starts Select. It makes no undo
step.
