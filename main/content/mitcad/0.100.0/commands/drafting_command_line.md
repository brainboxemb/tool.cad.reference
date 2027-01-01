{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_command_line",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_command_line.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_command_line.json)

2D drafting: Dimension on the Model tab

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_command_line.json)

## Native command JSON Schema

Gives the design's drafting command line one input, as a person types it in a drawing (mitcad#4735): input text starts a command by its id, name or alias (line, l) or answers the running command's prompt (a point 10,5 or @20\<45, a distance, an option's name, U to take back the last value); point, option, enter, cancel (Esc), back and repeat give the rest. A command typed now starts in the drawing's model space, or with sheet in that sheet's paper space, or with sheet and view in the model space through that model space viewport; a running one goes on in its own. Typed coordinates are read in the place's current UCS (ucs command, mitcad#4902); \* before them gives world coordinates. Each command that changes the drawing is one undo step when it ends. Result: command (the running one), prompt (ask, prompt, options, default, base), message (why an input was refused), ended ("finished" or "cancelled"), report (what a measure or List reports: rows of key, name, shown value and value), clipboard (the clip a copy that ended gave, for drafting\_paste), drawing, undo (the label of the step a command that ended made), history (the lines this input added to the command history: the prompt with its answer, what the line said), undo\_request (what U, Undo or Redo typed asks: \{action: undo, steps\} or \{action: redo\}; run undo that many times, or redo). Its reference: model\_reference \{"command": "drafting\_command\_line"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_command_line" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` input ` | ` object ` | Yes | One input: \{input: text, text\} typed text; \{input: point, at: \[x, y\]\} a clicked point in the space's unit; \{input: pick, handle, at\} an entity picked at a point (a modify command's object); \{input: selection, handles\}; \{input: option, id\}; \{input: enter\}; \{input: cancel\}; \{input: back\}; \{input: repeat\} |  |
| ` base ` | ` string ` | No | The design's folder, from which External References and Attach External Reference read drawing files. File IO: MCP refuses it; leave it out |  |
| ` clipboard ` | ` object ` | No | A clip for PasteClip, given before the input: what drafting\_copy or a copy in another design gave |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): a command typed now starts in its paper space; left out, in the drawing's model space | minimum: ` 0 ` |
| ` shown ` | ` array ` of (` array ` of (` number `)) | No | What the view shows of the space, two opposite corners: the window View's Save saves (mitcad#5226) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` unsaved ` | ` array ` of (` string `) | No | Drawing files open in the app with changes not saved, which Edit Reference refuses (mitcad#5215); the app gives them |  |
| ` view ` | ` integer ` | No | A model space viewport of the sheet, by its view's id: a command typed now runs in the model space through it, in its UCS | minimum: ` 0 ` |


### Structure: ` input `

- ` at ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` cursor ` — ` array ` of (` number `): With text: where the pointer is, the direction of a length typed alone; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` handle ` — ` string `
- ` handles ` — ` array ` of (` string `)
    - ` Array item ` — ` string `
- ` id ` — ` string `
- ` input ` — ` string ` (required in this object): enum: ` ["text", "point", "pick", "selection", "option", "enter", "cancel", "back", "repeat"] `
- ` text ` — ` string `

### Structure: ` shown `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` unsaved `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_command_line",
    "drawing": "D1",
    "input": {
      "input": "text",
      "text": "line"
    }
  },
  {
    "cmd": "drafting_command_line",
    "drawing": "D1",
    "input": {
      "input": "text",
      "text": "@40,0"
    }
  },
  {
    "cmd": "drafting_command_line",
    "drawing": "D1",
    "input": {
      "at": [
        20,
        15
      ],
      "input": "point"
    },
    "sheet": 0
  },
  {
    "cmd": "drafting_command_line",
    "drawing": "D1",
    "input": {
      "handles": [
        "2A",
        "2B"
      ],
      "input": "selection"
    }
  },
  {
    "cmd": "drafting_command_line",
    "drawing": "D1",
    "input": {
      "id": "close",
      "input": "option"
    }
  },
  {
    "cmd": "drafting_command_line",
    "drawing": "D1",
    "input": {
      "input": "enter"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives the design's drafting command line one input, as a person types it in a drawing (mitcad#4735): input text starts a command by its id, name or alias (line, l) or answers the running command's prompt (a point 10,5 or @20<45, a distance, an option's name, U to take back the last value); point, option, enter, cancel (Esc), back and repeat give the rest. A command typed now starts in the drawing's model space, or with sheet in that sheet's paper space, or with sheet and view in the model space through that model space viewport; a running one goes on in its own. Typed coordinates are read in the place's current UCS (ucs command, mitcad#4902); * before them gives world coordinates. Each command that changes the drawing is one undo step when it ends. Result: command (the running one), prompt (ask, prompt, options, default, base), message (why an input was refused), ended (\"finished\" or \"cancelled\"), report (what a measure or List reports: rows of key, name, shown value and value), clipboard (the clip a copy that ended gave, for drafting_paste), drawing, undo (the label of the step a command that ended made), history (the lines this input added to the command history: the prompt with its answer, what the line said), undo_request (what U, Undo or Redo typed asks: {action: undo, steps} or {action: redo}; run undo that many times, or redo). Its reference: model_reference {\"command\": \"drafting_command_line\"}.",
  "examples": [
    {
      "cmd": "drafting_command_line",
      "drawing": "D1",
      "input": {
        "input": "text",
        "text": "line"
      }
    },
    {
      "cmd": "drafting_command_line",
      "drawing": "D1",
      "input": {
        "input": "text",
        "text": "@40,0"
      }
    },
    {
      "cmd": "drafting_command_line",
      "drawing": "D1",
      "input": {
        "at": [
          20,
          15
        ],
        "input": "point"
      },
      "sheet": 0
    },
    {
      "cmd": "drafting_command_line",
      "drawing": "D1",
      "input": {
        "handles": [
          "2A",
          "2B"
        ],
        "input": "selection"
      }
    },
    {
      "cmd": "drafting_command_line",
      "drawing": "D1",
      "input": {
        "id": "close",
        "input": "option"
      }
    },
    {
      "cmd": "drafting_command_line",
      "drawing": "D1",
      "input": {
        "input": "enter"
      }
    }
  ],
  "properties": {
    "base": {
      "description": "The design's folder, from which External References and Attach External Reference read drawing files. File IO: MCP refuses it; leave it out",
      "type": "string"
    },
    "clipboard": {
      "description": "A clip for PasteClip, given before the input: what drafting_copy or a copy in another design gave",
      "type": "object"
    },
    "cmd": {
      "const": "drafting_command_line"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "input": {
      "description": "One input: {input: text, text} typed text; {input: point, at: [x, y]} a clicked point in the space's unit; {input: pick, handle, at} an entity picked at a point (a modify command's object); {input: selection, handles}; {input: option, id}; {input: enter}; {input: cancel}; {input: back}; {input: repeat}",
      "properties": {
        "at": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "cursor": {
          "description": "With text: where the pointer is, the direction of a length typed alone",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "handle": {
          "type": "string"
        },
        "handles": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "id": {
          "type": "string"
        },
        "input": {
          "enum": [
            "text",
            "point",
            "pick",
            "selection",
            "option",
            "enter",
            "cancel",
            "back",
            "repeat"
          ],
          "type": "string"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "input"
      ],
      "type": "object"
    },
    "sheet": {
      "description": "A sheet (from 0): a command typed now starts in its paper space; left out, in the drawing's model space",
      "minimum": 0,
      "type": "integer"
    },
    "shown": {
      "description": "What the view shows of the space, two opposite corners: the window View's Save saves (mitcad#5226)",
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
    "unsaved": {
      "description": "Drawing files open in the app with changes not saved, which Edit Reference refuses (mitcad#5215); the app gives them",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "view": {
      "description": "A model space viewport of the sheet, by its view's id: a command typed now runs in the model space through it, in its UCS",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "input"
  ],
  "title": "drafting_command_line",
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

## 2D drafting: Dimension on the Model tab

The Model tab's **Sketch Mode** (app/COMMANDS.md "2D
drafting: Sketch Mode on the Model tab") offers the Design sketch's tools
on the drawing's own model space entities: its drawing and modify tools
are the drafting commands (`line`, `rectangle`, `circle`, `arc`, `trim`,
`offset`, …), its constraints `geometric_constraint` with the kind given
as the first step's option, and its Dimension the command
**`sketch_dimension`** (Sketch Dimension) on `drafting_command_line`. No
sketch object, feature or copy is made: the entities and constraints are
the drawing's, saved with it, and any drafting command edits them.

`sketch_dimension` measures what is picked, as the sketch's Dimension:

1. *Select a line, a circle or an arc* (`LINE`, `CIRCLE`, `ARC`,
   `LWPOLYLINE`): a line or a polyline's straight segment gives its
   length (`aligned`), a circle its diameter (`diameter`), an arc or a
   polyline's arc segment its radius (`radius`). Option **Points**
   (`points`): the distance between two points picked (an end, a middle,
   a center nearest to each pick).
2. *Click where the dimension goes*: the label's place (`text_at`). After
   a line, a second line clicked here (a `pick` on a `LINE` or
   `LWPOLYLINE`) gives the angle between the two (`angular`), placed
   next.
3. *Value or expression*: a number in the drawing's unit (degrees for an
   angle) or an expression of the drawing's other dimensional constraints
   and the design's parameters; Enter keeps the value as drawn. A value
   the objects cannot take is refused in words and asked again.

```json
{"cmd": "drafting_command_line", "drawing": "D1",
 "input": {"input": "text", "text": "sketch_dimension"}}
{"cmd": "drafting_command_line", "drawing": "D1",
 "input": {"input": "pick", "handle": "2A", "at": [15, 0]}}
{"cmd": "drafting_command_line", "drawing": "D1",
 "input": {"input": "point", "at": [15, 8]}}
{"cmd": "drafting_command_line", "drawing": "D1",
 "input": {"input": "text", "text": "2*6"}}
```

The constraint it adds is a dimensional constraint as Dimensional
Constraint's (`dimensional_constraint`, `DCON`), named `d1`, `ang1`,
`rad1`, `dia1` as those are, but always **annotational** (`"form":
"annotational"` in `drafting_constraints`), the one exception to the
dynamic form `DCON` and `drafting_add_constraint` give by default: it is
drawn as a dimension of the current dimension style, its label
*name=value* (an expression as typed, `d1=2*6`), in the annotational
constraints' tile (`constraints-<n>`) that the Model tab, the sheets'
model space views (`drafting_add_viewport`, a `model_space` view of
`add_drawing_view`), Print and the exported PDF draw, once per view and
at the view's scale, with the true value measured in the model space. A
model space view never draws the constraints' marks (geometric symbols,
dynamic constraints). `drafting_edit_constraint` changes its value, expression, name, form,
style or label place; undo, redo, save and
open keep it as any constraint.

Code: `core/drafting/src/command/sketch_dim_cmd.rs`. Tests:
`core/drafting/src/command/sketch_dim_cmd_tests.rs`,
`core/model-tests/api/src/drafting_sketch_mode_5926_tests.rs`.


#### 2D drafting > The command line as a JSON command > `drafting_command_line`

```json
{"cmd": "drafting_command_line", "drawing": "D1", "sheet": 0,
 "input": {"input": "text", "text": "l"}}
```

### 2D drafting > Texts, multileaders, tables and text styles

The command line (`drafting_command_line`) writes and edits them, each
command one undo step named after it:

| Command | Alias | Asks |
|---|---|---|
| Text | `DT` | start point (Justify, Style), height (not with a fixed one), rotation, then a `TEXT` per line until an empty line |
| Multiline Text | `T` | two corners (Height, Style), then paragraphs until an empty line |
| Leader | `LE` | points until Enter, then a text the leader points from |
| Multileader | `MLD` | the arrowhead's point, the landing's, the text |
| Table | `TB` | top left corner, columns, rows, each cell's text |
| Text Style | `ST` | a style's name (a new name adds one), then Font, Height, Width factor, Oblique angle, Current until Enter |
| Edit Text | `ED` | one text, multiline text, multileader or table (then a point in the cell), its new text |

### 2D drafting > Measure, inquiry and the clipboard

The command line's response carries, besides "The command line"'s
fields, `report` when a measure or List reports: `kind` (`distance`,
`radius`, `angle`, `area`, `list`), `rows` (each `key`, `name`, `shown`
in the drawing's formats, `value`: a number in the space's unit, an angle
in radians, an area in square units, or a point or a text, and `main` for
the main one) and for List `groups` (`title`, `handle`, `rows`); and
`clipboard`, the clip, when CopyClip or CopyBase ends. The clipboard is
the design's command line's: a copy in one drawing pastes in another of
the same design; another design's command line is given a clip with
`drafting_command_line`'s `clipboard`. A clip's `source` is `drafting`,
or `sketch` for a sketch's curves made into entities, which paste alike
("Sketch interop").

#### 2D drafting > Dynamic blocks and external references > `drafting_set_visibility_state`

**On the command line** (`drafting_command_line`): **Attach External
Reference** (`xattach`, `XA`), **External References** (`xref`, `XR`:
Attach, Reload, Bind, Detach) and **Visibility State**
(`visibility_state`), steps in `app/COMMANDS.md` ("2D drafting: external
references and visibility states"). The external reference commands read
files only when the input carries `base`, the design's folder (empty:
none, absolute paths only); `drafting_command_line` with `base` is file
IO, which the app gives and MCP refuses.

#### 2D drafting > Dynamic block values > `drafting_set_dynamic_value`

**On the command line** (`drafting_command_line`): **Dynamic Value**
(`dynamic_value`) asks `Select a dynamic block reference`, then
`Parameter` (the reference's settable parameters by their labels, the
first offered), then the value: a distance's listed values as options
(the one it holds offered), or a distance typed or measured; an XY
parameter's horizontal, then its vertical distance; a flip's states, the
visibility states or the lookup rows as options. Steps in
`app/COMMANDS.md` ("Dynamic block values").

### 2D drafting > Command line history, Undo and variables

No new JSON command: these are the command line's own, run through
`drafting_command_line` ("The command line as a JSON command").

**The command history.** Each `drafting_command_line` response gives
`history`: the lines the input added, the prompt it answered as the line
showed it, with its options in `[…]` and its default in `<…>`, then the
answer (`Command: c`, `Center point [3P/2P/Ttr]: 20,20`, `Radius: 5`; a
point as `x,y` in the drawing's formats, an option by its name, Enter
empty, Esc `*Cancel*`, Back `*Back*`, a selection as `2 selected`), then
the line's refusal or note and a report's rows (`name: value`). The
query `drafting_commands` gives the session's `history` too: its last
1 000 lines, oldest first. The history is the design's command line's,
kept for the session, not saved.

#### 2D drafting > Layer delete, merge and states > `drafting_all_layers`

**On the command line** (`drafting_command_line`; the steps in
`app/COMMANDS.md`, "2D drafting: layer delete, merge, states and
tools"): **Layer** (`layer`, `LA`) offers `?`, Make, Set, New, Rename,
On, Off, Color, Line Type, Line Weight, Transparency, Plot, Freeze,
Thaw, Lock, Unlock, State (Save, Restore, Delete, Rename, Import, List)
and Description, one option after another until Enter; layers are typed
by name with the wildcards `*` and `?`, several separated by commas.
**Thaw All Layers** (`laythw`) and **Turn All Layers On** (`layon`) run
as they start. Of the selected entities' layers: **Layer Off**
(`layoff`), **Layer Freeze** (`layfrz`; in a model space viewport frozen
in that viewport only), **Layer Lock** (`laylck`), **Layer Unlock**
(`layulk`, an entity of a locked layer picked), **Layer Delete**
(`laydel`, erasing their entities after Yes), **Layer Merge** (`laymrg`,
into the layer of an entity picked, after Yes) and **Change to Current
Layer** (`laycur`). Each change of the layers' states is one change Layer
Previous gives back. A state saved through the command line in a model
space viewport keeps that viewport's frozen layers, and one restored
there gives them back to it; the response's `viewport_layers` (`freeze`,
`thaw`) says what a command froze and thawed in its viewport.

#### 2D drafting > Drafting regions > `drafting_region_boolean`

**On the command line** (`drafting_command_line`): **Boundary**
(`boundary`, `BO`) asks `Pick an internal point` with the options
`Object type` (`Polyline`, `Region`) and `Islands` (`Island detection`:
`Detect`, `Ignore`), a point each run's objects, Enter ends, the note
`Boundary made 2 regions.`; **Region** (`region`, `REG`) asks `Select
objects`, the note `2 regions made. 1 object forms no closed loop.`;
**Union** (`union`, `UNI`) and **Intersect** (`intersect`, `IN`) ask
`Select regions`; **Subtract** (`subtract`, `SU`) asks `Select regions
to subtract from`, then `Select regions to subtract`. Explode takes
regions; Area's Object asks `Select a circle, an ellipse, a polyline, a
spline, a hatch or a region`. Steps in `app/COMMANDS.md` ("Drafting
regions").

#### 2D drafting > Edit Spline > `drafting_edit_spline`

**On the command line** (`drafting_command_line`): **Edit Spline**
(`splinedit`, alias `SPE`) asks `Select a spline` (a spline selected
before it is taken), then `Spline option` with Close or Open, Join, Fit
data (a spline with fit points), Edit vertex, Method (Fit or CV: the
spline given fit points at its knots or its fit data purged, its shape
kept), Convert to polyline (`Precision (0 to 99)`, 10 by Enter; the
command ends), Reverse, Undo (the command's last edit taken back) and
Exit (Enter). Fit data's options: Add, Close or Open, Delete, Kink,
Move, Purge, Tangents, Tolerance, Exit; Edit vertex's: Add, Delete,
Elevate order, Move, Weight, Exit. The whole command is one undo step
(`Edit Spline in the model space of Drawing1`). Steps in
`app/COMMANDS.md` ("Edit Spline").

#### 2D drafting > Edit Polyline > `drafting_edit_polyline`

**On the command line** (`drafting_command_line`): **Edit Polyline**
(`pedit`, `PE`) asks `Select a polyline` (option Multiple); a line or an
arc picked asks `The object is not a polyline. Turn it into one?` (Yes,
the default, or No). Then `Enter an option`, each edit at once, until
Enter: Close or Open, Join (one polyline: `Objects to join`; Multiple:
`Fuzz distance` <0> or Jointype, `Join type` Extend, Add or Both), Width
(`New width for all segments`), Edit vertex, Fit, Spline (the drawing's
`$SPLINETYPE` and `$SPLINESEGS`), Decurve, Ltype gen (`Line type
pattern over the vertices` ON or OFF), Reverse and Undo (the last edit
of this run back). Edit vertex marks the current vertex in the drawing
area (the prompt's `mark`, painted in the hover color) and asks `Enter a
vertex editing option` <Next>: Next, Previous, Break and Straighten (the
vertex they go to marked, Next, Previous, Go or eXit), Insert
(`Location of the new vertex`), Move (`New location of the marked
vertex`), Regen, Tangent (`Direction of the vertex tangent`), Width
(`Starting width for the next segment`, `Ending width for the next
segment`) and eXit. The whole command is one undo step.

#### 2D drafting > References clipped, opened and edited > `drafting_close_xref_edit`

`drafting_xrefs` adds, for each external reference, `writable` (its file
and folder) and `references` (each reference of it in the spaces:
`handle`, `paper` (a paper space's key, null for the model space),
`clip`), and for the drawing `clip_frame` and `editing` (as above, null
when no reference is edited). The command line's `drafting_command_line`
takes `unsaved` too, for Edit Reference.

#### 2D drafting > Drafting named views > `drafting_named_views`

- **Restoring** a view is the application's: it shows the window the
  query gives on the view's own space. The command line's **View**
  (`view`, alias `V`) asks for *?* (a report of the views, a group each),
  *Delete*, *Restore*, *Save* or *Window*, the names offered from the
  drawing's views: *Save* saves the window shown (`drafting_command_line`
  takes it as `shown`, two corners in the space's coordinates; without
  it *Save* is refused with a hint to use *Window*), *Window* a name and
  two corners, both with the place's UCS and refused in a viewport;
  *Restore* changes nothing in the drawing and answers the view change
  `{"change": "restore", "name", "paper"?, "min", "max", "sheet"?}`
  (`sheet` the paper space's sheet), which the application shows as
  Zoom's window, switching to the view's Model tab or sheet; Zoom
  Previous gives the view before it back.

## 2D drafting: a dimension by clicking the line

- **`drafting_command_line`**: an input `{"input": "pick", "handle",
  "at"}` at such a step gives the object picked at `at` (a polyline's
  side nearest to `at`): its ends become the extension lines' origins,
  tied to them, and the step after is `Dimension line location`. At
  other point steps a pick still gives its point. Typed coordinates are
  a point; Enter and `Object` ask for the object as before.

## 2D drafting: a block from a list or a file

The command line's Insert does the same: at **Block name** a file's path
(where the app lets the command line read files, `drafting_command_line`'s
`base`) gives **Drawing of the design** (a design with more than one
drawing that has blocks; its id or name) and **Block name in the file**
(the file's only block offered as the default), then the insertion point
and the rest as for a block of the drawing; its note says when the
drawing's own block of the name was placed. A name of the drawing's own
blocks is found first, in any case and with spaces around it.

## 2D drafting: Quick Select and Image Adjust

The Drawing workspace offers Quick Select and Image Adjust as dialogs
too (app/COMMANDS.md "2D drafting: Quick Select and Image
Adjust"); they run the same commands as the command line's `qselect`,
`imageadjust` and `pdfadjust`:

- **On the command line** (`drafting_command_line`) a dash before a
  command's name (`-qselect`, `-imageadjust`) runs its steps, as typed
  without it: the app opens the dialog for the name typed alone and runs
  the steps for the name with the dash.
