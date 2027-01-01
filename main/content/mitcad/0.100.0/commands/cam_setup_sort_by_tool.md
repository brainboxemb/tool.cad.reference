{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_setup_sort_by_tool",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_setup_sort_by_tool.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_setup_sort_by_tool.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_setup_sort_by_tool.json)

## Native command JSON Schema

Sorts a mill setup's operations by tool, as one undo step, so the program changes tools fewer times: never one ahead of an operation it depends on (an earlier one cutting where it cuts with another tool, the one a rest machining follows, an earlier one of its tool). Nothing moves past an operation with manual G-code after it, a suppressed one or a rest machining of the previous operations; a pattern's operations move together. Needs the setup's toolpaths (refused when one fails). Result: changed, tool\_changes, tool\_changes\_before, kept (each operation left apart from the others of its tool: operation, after (the operation it stays after) and why: cuts\_there, rest, manual\_code, suppressed or rest\_previous). Its reference: model\_reference \{"command": "cam\_setup\_sort\_by\_tool"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_setup_sort_by_tool" ` | Yes |  |  |
| ` setup ` | ` integer \| string ` | Yes | The setup: its id (a number) or its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_setup_sort_by_tool",
    "setup": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sorts a mill setup's operations by tool, as one undo step, so the program changes tools fewer times: never one ahead of an operation it depends on (an earlier one cutting where it cuts with another tool, the one a rest machining follows, an earlier one of its tool). Nothing moves past an operation with manual G-code after it, a suppressed one or a rest machining of the previous operations; a pattern's operations move together. Needs the setup's toolpaths (refused when one fails). Result: changed, tool_changes, tool_changes_before, kept (each operation left apart from the others of its tool: operation, after (the operation it stays after) and why: cuts_there, rest, manual_code, suppressed or rest_previous). Its reference: model_reference {\"command\": \"cam_setup_sort_by_tool\"}.",
  "examples": [
    {
      "cmd": "cam_setup_sort_by_tool",
      "setup": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_setup_sort_by_tool"
    },
    "setup": {
      "description": "The setup: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "setup"
  ],
  "title": "cam_setup_sort_by_tool",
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

CAM: setups, operations and machines > CAM setup and operation commands

| Command | Fields | Result |
|---|---|---|
| `cam_setup_sort_by_tool` | `setup` (a mill setup) | `{changed, tool_changes, tool_changes_before, kept: [{operation, after, why}], seconds_before, seconds_after}` ([Sort by Tool](#sort-by-tool)); undo `Sort CAM Operations by Tool`, none when the order stays. Refused on a lathe setup ("Sort by Tool sorts a mill setup's operations: a lathe setup keeps its order.") and when an operation's toolpath fails ("Sort by Tool needs the setup's toolpaths: …") |

### CAM: toolpath patterns and Sort by Tool > Sort by Tool

`cam_setup_sort_by_tool` sorts a mill setup's operations by tool, as one
undo step, so the program changes tools fewer times. It never moves an
operation ahead of one it depends on: an earlier operation that cuts where
it cuts with another tool (each operation's footprint: the cells of a grid
its cutting moves pass over, widened by the tool's radius; rapids left
out), the operation a rest machining follows, and an earlier operation of
its own tool (their order is kept). Nothing moves past an operation with
manual G-code after it, a suppressed operation (its toolpath is not known)
or a rest machining of the previous operations (which those are would
change). A pattern's operations move together, every copy's cuts in their
footprint. Each next operation is the earliest free to go that starts with
the tool in the spindle, else the earliest free one, so an order already
by tool stays as it is (no undo step). It needs the setup's toolpaths:
refused when one fails, and on a lathe setup.

### CAM: posts, machines and tool libraries > CAM: Split output by tool

- **The order**: that of each tool's first use, except that a file waits for
  another one whose operations it depends on. No operation runs before one
  it depends on by the rules of `cam_setup_sort_by_tool`: one that cuts
  where it cuts, the one a rest machining follows, and nothing past manual
  G-code or a rest machining of the previous operations.
