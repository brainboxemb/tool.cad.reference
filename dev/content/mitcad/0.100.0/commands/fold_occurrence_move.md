{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "fold_occurrence_move",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/fold_occurrence_move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/fold_occurrence_move.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/fold_occurrence_move.json)

## Native command JSON Schema

Keep as Placement: deletes a Move of components (move\_occurrence) and keeps the place it gives each of them as the component's own placement, all in one undo step; nothing moves. Result: deleted (the Move), occurrences (occurrence, name, transform). Its reference: model\_reference \{"command": "fold\_occurrence\_move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "fold_occurrence_move" ` | Yes |  |  |
| ` feature ` | ` string ` | Yes | The Move (move\_occurrence) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "fold_occurrence_move",
    "feature": "F7"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keep as Placement: deletes a Move of components (move_occurrence) and keeps the place it gives each of them as the component's own placement, all in one undo step; nothing moves. Result: deleted (the Move), occurrences (occurrence, name, transform). Its reference: model_reference {\"command\": \"fold_occurrence_move\"}.",
  "examples": [
    {
      "cmd": "fold_occurrence_move",
      "feature": "F7"
    }
  ],
  "properties": {
    "cmd": {
      "const": "fold_occurrence_move"
    },
    "feature": {
      "description": "The Move (move_occurrence)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "feature"
  ],
  "title": "fold_occurrence_move",
  "type": "object",
  "x-mitcad-restrictions": [
    "Refused, naming it, while another feature places a component too or a feature before the Move uses where one is (a joint, a constraint, a rigid group, a cut or geometry linked across components), and for a grounded component.",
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
| `fold_occurrence_move` | `feature` (a `move_occurrence` feature) | `deleted`: the Move; `occurrences`: each component it moved, `occurrence`, `name`, `transform` (its own placement now, rows); undo step `Keep as Placement: Move1` |

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- **Keeping a Move as the placement.** `fold_occurrence_move` (the
  application's Keep as Placement, `core/model/src/document/fold_move.rs`)
  deletes a `move_occurrence` feature and makes the place it gives each of
  its occurrences the occurrence's own placement, all of them or none, in
  one undo step. Nothing moves: the features after the Move find the
  occurrences where it put them, and a free part that a flexible occurrence
  keeps at a place of its own stays there. The parameters the Move owned go
  with it, as when it is deleted. Refused, with nothing changed:
  - an occurrence another feature before the marker places too (`Lid:1 is
    placed by Move2 too; …`: a Move, a captured position, a pattern's copy),
    a grounded one, a part of a linked design and one posed for the session
    (`Lid:1 is posed; reset its pose first`);
  - a feature before the Move that uses where an occurrence is, since it
    would see it moved (`features before Move1 use where Lid:1 is: Joint1.
    …`): a joint, constraint set or rigid group of it, a cut that can reach
    from one component into another, geometry linked between it and another
    component, a pattern of components it is in. What is built inside the
    moved component from its own geometry goes with it and does not count,
    and neither does a suppressed feature;
  - a Move that is suppressed, after the timeline marker or without a
    result, one another feature refers to, and any other feature.
