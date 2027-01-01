{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "recompute",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/recompute.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/recompute.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/recompute.json)

## Native command JSON Schema

Recomputes the design. Result: notices (when an older design's drawings were pinned to what they show); with all, changed (whether it made the undo step Recompute All). Its reference: model\_reference \{"command": "recompute"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "recompute" ` | Yes |  |  |
| ` all ` | ` boolean ` | No | Every feature evaluated again from the start, without cached or stored results |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "recompute"
  },
  {
    "all": true,
    "cmd": "recompute"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Recomputes the design. Result: notices (when an older design's drawings were pinned to what they show); with all, changed (whether it made the undo step Recompute All). Its reference: model_reference {\"command\": \"recompute\"}.",
  "examples": [
    {
      "cmd": "recompute"
    },
    {
      "all": true,
      "cmd": "recompute"
    }
  ],
  "properties": {
    "all": {
      "description": "Every feature evaluated again from the start, without cached or stored results",
      "type": "boolean"
    },
    "cmd": {
      "const": "recompute"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "recompute",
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
| `recompute` | `all` (default false): every feature evaluated again from the start, without cached or stored results ([Recompute All](#recompute-all)) | `notices`: one information for each drawing of an older design file whose views were pinned to the bodies shown (*Drawings in the design*), when there are any; with `all`, `changed` |

#### Feature definitions > combine > A Combine that leaves the solid geometry unchanged

A `combine` that succeeds but leaves the solid geometry as it was says so
with a remark (information, see [Notices](core.md#notices)): in a
preview's `remarks` and its `info` notices, and in the result of the
`add_feature` or `edit_feature` that adds or edits it (`remarks`, and an
`info` notice with the combine's uid as its `target`). It is no warning:
the feature's `status` stays `ok`, its `level` null, and neither
`recompute` nor the timeline repeats it. The result and `keep_tools` are
as for any combine.

### Views > Base views

Every base view (and a laid out section without a parent) is written to
the design file with its `subject`; a view placed with the whole
component is written as `{"type": "bodies", "bodies": [{"body",
"occurrence"}, …]}`, which other MitCad versions read as chosen bodies. A
design file whose base views have no `subject` (the whole component, as
the 3D view showed it) has each of them pinned to the bodies shown by
the first recompute after it is read, with the whole component's scope:
no undo step and no change to save (a save writes the list), and the
`recompute` command's answer has one `info` notice per drawing pinned
(`Drawing1 now keeps what its views showed when the design was opened (2
bodies): hiding, showing or adding components no longer changes them`;
`Document::take_drawing_notes`).

## Cell Grid

first in the model (`tools/ui-scripts/cell-grid-plate-timing.json`, run
by `mitcad-cli run --open <plate> --timings --answers <answers.json>`:
`Timing steps[i] preview cell_grid`, `add_feature`/`edit_feature`,
`recompute`; the previews' remarks in the answers), with the guards (size
1.7, about 3660 cells by the area: planned and refused with its count,
the plate left uncut; size 1.4, about 4330: refused before planning; two
squares of 10 whose box spans 198370 lattice positions planned and cut,
203280 refused), then through the panel in the application
(`tools/ui-scripts/cell-grid-plate-timing.mitcad-ui`, `MITCAD_LOG_TIMING=1`:
the `Timing worker` lines and `Recomputed <n> feature(s) in <t> ms`). The
outputs and `summary.txt` go to `build/cell-grid-timing/`, or to the
folder `CELL_GRID_TIMING_OUT` names. The numbers
are a release build's (`UI_APP=build/rel/app/mitcad
tools/cell-grid-timing.sh`): a debug build's model is several times
slower.
