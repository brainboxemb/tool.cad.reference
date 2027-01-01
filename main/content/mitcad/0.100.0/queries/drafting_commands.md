{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_commands",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_commands.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_commands.json)

2D drafting \> The command line as a JSON command \> \`drafting\_commands\`

## Native reference text

#### `drafting_commands`

```json
{"query": "drafting_commands"}
```

- `commands`: each command of the command line with its `id`, `name`,
  `aliases` (sorted) and `transparent`, for completion; `running`: the
  running command's id (null when none); `last`: the last one started,
  which Enter repeats.

Code: `core/model-api/src/drafting_line.rs`,
`core/drafting/src/command/draw_line.rs`, `app/drawings/`
(`DrawingWorkspaceDraft.cpp`: the command line under the sheet). Tests:
`core/model-tests/api/src/drafting_line_4735_tests.rs`,
`core/drafting/src/command/draw_line.rs` (its tests), the UI test
`tools/ui-scripts/drafting-command-line.mitcad-ui` on Linux, Windows and
macOS.


#### 2D drafting > The command line as a JSON command > `drafting_aliases`

- Answer: `problems` (a line each the file could not give, in words) and
  `commands` as `drafting_commands` gives them.

### 2D drafting > Command line history, Undo and variables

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
