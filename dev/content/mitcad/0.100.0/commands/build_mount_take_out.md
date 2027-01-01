{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_take_out",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_mount_take_out.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_mount_take_out.json)

Mount Component

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_mount_take_out.json)

## Native command JSON Schema

Takes one mount out of the operation that made it with others (a Count set, a pattern's copies or one panel's series; build\_mounts' operation): it becomes a mount of its own, with its place, joint, holes and screws as they are, edited by build\_mount\_edit alone. The others stay joined: without the first the next one leads them, a Count set without one from between (build\_mounts' breaks\_spacing) becomes a series of mounts at their own places, and one left alone is a single mount. Nothing is moved. One undo step. Result: component, rest (the components that stay), rest\_kind (repeat, pattern or series; null for one alone). Refused in words for a component that is not mounted or is mounted on its own. model\_reference \{"section": "Mount Component"\}. Its reference: model\_reference \{"command": "build\_mount\_take\_out"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_mount_take_out" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The mounted component (uid or name) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_mount_take_out",
    "component": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes one mount out of the operation that made it with others (a Count set, a pattern's copies or one panel's series; build_mounts' operation): it becomes a mount of its own, with its place, joint, holes and screws as they are, edited by build_mount_edit alone. The others stay joined: without the first the next one leads them, a Count set without one from between (build_mounts' breaks_spacing) becomes a series of mounts at their own places, and one left alone is a single mount. Nothing is moved. One undo step. Result: component, rest (the components that stay), rest_kind (repeat, pattern or series; null for one alone). Refused in words for a component that is not mounted or is mounted on its own. model_reference {\"section\": \"Mount Component\"}. Its reference: model_reference {\"command\": \"build_mount_take_out\"}.",
  "examples": [
    {
      "cmd": "build_mount_take_out",
      "component": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_mount_take_out"
    },
    "component": {
      "description": "The mounted component (uid or name)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "build_mount_take_out",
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

Mount Component

| Command | Fields | Result |
|---|---|---|
| `build_mount_take_out` | `component` (uid or name) | `component`, `rest`, `rest_kind`; one undo step `Take <name> out of <n> mounts` ([The mounts of one operation](#the-mounts-of-one-operation)) |

## The mounts of one operation

`build_mount_take_out` `{"component": "Bracket"}` takes one mount out of its
operation: it is a mount of its own from then on, its place, joint, points,
holes and screws as they are, edited by `build_mount_edit` alone. Only
records change. One undo step `Take Bracket out of 5 mounts`. The answer:
`rest`, the components that stay, the first one first, and `rest_kind`,
what joins them now. The others stay joined:

- without its first or its last mount a Count set is a Count set of one
  fewer, `repeat`'s count with it; where the first left, the next one is
  the set's first;

- without one from between a Count set is a `series` of mounts, each at its
  own place and with its own settings;

- a pattern stays a `pattern` and a series a `series`, led by the next one
  when the first left;

- one left alone is a single mount (`rest_kind` null).

Code: `core/model-build/src/mount_sets.rs` (`mount_operations`, `join`,
`join_alone`, `leave`), `mount_dissolve.rs` (`MountsAsked`,
`build_mount_take_out`), `mount.rs` (`mount_in_series`,
`build_mount_refresh_all`), `mount_shaft.rs` (`apply_shaft`),
`core/model-api/src/build.rs` (`mounts_json`). Tests:
`core/model-tests/build-frames/src/mount_sets_7328_tests.rs` (a Count set, a
Circular Pattern, a Mirror and a series, also saved and opened; a design
without a series; a mount taken out of the middle, the start, the end, a set
of two, a pattern and a series with every place, hole and screw where it
was; the count changed afterwards; dissolved and removed one by one and all;
undo and redo of each; the holes of two mounts brought along) and
`mount_shaft_series_7457_tests.rs` (two shafts and a bracket as one series in
two orders, a shaft mounted again, taken out, dissolved, removed and joined
to another operation).
