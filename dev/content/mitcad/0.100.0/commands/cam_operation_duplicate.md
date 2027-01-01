{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_operation_duplicate",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_operation_duplicate.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_operation_duplicate.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_operation_duplicate.json)

## Native command JSON Schema

Copies a CAM operation with its values and references right after it in its setup (or into another setup at index, checked as a move into it is: its tool on that machine, the flips), named with the next free number (" (2)", " (3)"…) and not generated yet. A rest machining after a chosen operation and a V-Carve Clearance follow the same operation as the original; in another setup they follow none (cam\_operations\_paste copies several that follow each other), nor does a turning operation its points profile. Result: operation (the copy's id). Its reference: model\_reference \{"command": "cam\_operation\_duplicate"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operation_duplicate" ` | Yes |  |  |
| ` operation ` | ` integer ` | Yes | The operation's id | minimum: ` 0 ` |
| ` index ` | ` integer ` | No | The copy's place in that setup's order, from 0; last when past the end | minimum: ` 0 ` |
| ` setup ` | ` integer \| string ` | No | Another setup to put the copy in; right after the operation when left out: its id (a number) or its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operation_duplicate",
    "operation": 4
  },
  {
    "cmd": "cam_operation_duplicate",
    "index": 0,
    "operation": 4,
    "setup": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies a CAM operation with its values and references right after it in its setup (or into another setup at index, checked as a move into it is: its tool on that machine, the flips), named with the next free number (\" (2)\", \" (3)\"…) and not generated yet. A rest machining after a chosen operation and a V-Carve Clearance follow the same operation as the original; in another setup they follow none (cam_operations_paste copies several that follow each other), nor does a turning operation its points profile. Result: operation (the copy's id). Its reference: model_reference {\"command\": \"cam_operation_duplicate\"}.",
  "examples": [
    {
      "cmd": "cam_operation_duplicate",
      "operation": 4
    },
    {
      "cmd": "cam_operation_duplicate",
      "index": 0,
      "operation": 4,
      "setup": 2
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operation_duplicate"
    },
    "index": {
      "description": "The copy's place in that setup's order, from 0; last when past the end",
      "minimum": 0,
      "type": "integer"
    },
    "operation": {
      "description": "The operation's id",
      "minimum": 0,
      "type": "integer"
    },
    "setup": {
      "description": "Another setup to put the copy in; right after the operation when left out: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "operation"
  ],
  "title": "cam_operation_duplicate",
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
| `cam_operation_duplicate` | `operation`, `setup` (another setup to put the copy in), `index` (its place there; past the end: last) | `{"operation": id}`: [a copy](#duplicating-an-operation) right after it, or in `setup` at `index`; undo `Duplicate CAM Operation` |

### CAM: setups, operations and machines > Duplicating an operation

`cam_operation_duplicate` puts a copy of an operation right after it in
its setup (or in another setup), to change and use again:

- The copy keeps every saved value and reference of the operation (kind,
  tool, inputs, depths, heights, speeds and feeds, stepover, stock to
  leave, direction, entry, tabs, lead, suppressed, a rest machining's
  source) and gets a new id. Editing either leaves the other as it is.

- A rest machining that follows a chosen operation, and a V-Carve
  Clearance, follow the same operation as the original; in another
  `setup` the copy follows none, and the user chooses one there. Several
  operations that follow each other are copied together by
  [`cam_operations_paste`](#cam-copies-of-operations-and-setups).

- Its name is the operation's with the next number no operation of the
  design has: " (2)", " (3)" when " (2)" is taken (compared without
  case). A copy of a copy numbers from the same name: duplicating
  `Contour 1 (2)` gives `Contour 1 (3)`. Duplicating `Contour 1` twice
  gives the order `Contour 1`, `Contour 1 (3)`, `Contour 1 (2)`,
  `Contour 2`.

- It is `not_generated` until the next `cam_generate`, which computes it
  from its own values.

- One undo step, `Duplicate CAM Operation`, takes the copy away.

- A manual G-code block placed after the operation stays after it, so it
  comes before the copy.

- A copy of a pattern's operation is in the pattern
  ([toolpath patterns](#cam-toolpath-patterns-and-sort-by-tool)); one put
  in another `setup` is in no pattern there and is checked as a move into
  that setup is (its tool on that machine, the flips).

- Refused, the setup unchanged: an operation the design does not have
  ("There is no such CAM operation."), and a setup that already has its
  most operations ("A setup has at most 256 operations.").

### CAM: toolpath patterns and Sort by Tool > Toolpath patterns

Refused on a lathe and on a nest's sheet. A copy of a pattern's operation
(`cam_operation_duplicate`) is in the pattern; a deleted operation, or one
moved to another setup, leaves it (a pattern left empty goes); a move
that splits a pattern's run is refused.

### CAM: points profiles for turning > Operations that follow a points profile

Turn Roughing and Turn Finishing take `turning.profile` (a profile's id;
the model's section when left out). The operation follows the profile on
its side (`outside` or `inside`) with the setup's stock and its own
limits, allowances and plunge, as it follows the model:

- **In another setup** the operation follows no profile: the ids are each
  setup's own, and another profile may have the same one there.
  `cam_operation_move`, `cam_operations_paste` and
  `cam_operation_duplicate` into another setup leave `turning.profile`
  out, and the first two name the operation in `needs_picks`, to choose
  its geometry; until then it follows the model. Its other values stay. A
  setup pasted whole (`cam_setup_paste`) brings its profiles, and its
  operations keep following them.

## CAM: Copies of operations and setups

- **What follows what.** Copies made together keep following each other: a
  rest machining (Rest Machining, or Adaptive Clearing's and 3D
  Roughing's) follows the copy of its chosen operation, a V-Carve
  Clearance clears for the copy of its V-Carve, and a copied setup's
  toolpath patterns and manual G-code name the copies. A copy put into its
  original's setup without the operation it follows follows the same one
  as the original. Otherwise it follows none, its name is in
  `follows_none`, and Generate refuses it until one is chosen. The same
  holds for `cam_operation_duplicate`, `cam_template_insert` (where the
  name is in `needs_picks`) and the setups `nest_parts` makes from a
  template.

- **In the same design** the copies keep their picks; into another setup a
  points profile stays behind (the operation is in `needs_picks`), unless
  its setup is pasted. `operations` are pasted in the order their setups
  have them, whatever order they are named in. Into another setup each is
  checked as a move into it is (its tool on that setup's machine, the
  flips). Names are the next free ones, as `cam_operation_duplicate` gives
  them.
