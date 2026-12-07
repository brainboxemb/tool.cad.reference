{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "recompute",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/recompute.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/recompute.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/recompute.json)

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
| `recompute` | `all` (default false): every feature evaluated again from the start, without cached or stored results ([Recompute All](#recompute-all-mitcad1982)) | `notices`: one information for each drawing of a design file written before mitcad#1293 whose views were pinned to the bodies shown (*Drawings in the design*), when there are any; with `all`, `changed` |

## A Combine that leaves the solid geometry unchanged

A `combine` that succeeds but leaves the solid geometry as it was says
so with a remark (information; see [Notices](commands-2.md#notices), mitcad#1914):
in a preview's `remarks` and its `info` notices, and in the result of
the `add_feature` or `edit_feature` that adds or edits it (`remarks`,
and an `info` notice with the combine's uid as its `target`). It is no
warning: the feature's `status` stays `ok`, its `level` null, and
neither `recompute` nor the timeline repeats it. The result and
`keep_tools` work as before.

## Drawings in the design

**A drawing keeps what was put into it** (mitcad#1293, GitHub #144).
Visibility in the 3D view decides nothing a view draws: a view placed
with the whole component (`design`, the default) records the bodies
shown at that moment, each with its occurrence (none for the
component's own bodies), so that hiding or showing in the 3D view later
does not change it and a component added later does not appear in it;
more comes in only by editing the view (`edit_drawing_view` with
`subject`: the application's Shows list). `edit_drawing_view` with
`"subject": {"type": "design"}` records what the 3D view shows then
(the application's Update from Model; undo step `Update view 1 of
Drawing1` when nothing else changes); with nothing of the component
shown it is refused (`nothing of the design is shown in the 3D view: …`)
and the view keeps its subject. Its projected, section and detail views
follow, as they show their parent's subject. A recorded body or
occurrence that is deleted from the design leaves the view drawing the
rest with a warning naming it (`warnings` of the view, `the occurrence
O3 is gone`, `the body F9.b0 is gone`, and the sheet's `view 1: …`);
only a view with nothing of its subject left is not drawn (`error`).
A design file written before mitcad#1293 has no `subject` on such views
(the whole component, as the 3D view showed it): the first recompute
after it is read pins each of them to the bodies shown then, no undo
step and no change to save (a save writes the list), and the `recompute`
command's answer has one `info` notice per drawing pinned (`Drawing1 now
keeps what its views showed when the design was opened (2 bodies):
hiding, showing or adding components no longer changes them`;
`Document::take_drawing_notes`). The title block's material and mass are
those of the bodies the drawing's views show (its component's shown
bodies while it has no view). File › Export Drawing's layout records
its bodies where the 3D view shows them (wherever the design places
them when nowhere).
