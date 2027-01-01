{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_occurrence_flexible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_occurrence_flexible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_occurrence_flexible.json)

Flexible subassemblies \> Making an occurrence flexible

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_occurrence_flexible.json)

## Native command JSON Schema

Makes an occurrence flexible (its component's joints move in its parent for it alone) or rigid. Result: flexible. Its reference: model\_reference \{"command": "set\_occurrence\_flexible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_flexible" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` flexible ` | ` boolean ` | No | true flexible, false rigid | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_occurrence_flexible",
    "occurrence": "Hinge:1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes an occurrence flexible (its component's joints move in its parent for it alone) or rigid. Result: flexible. Its reference: model_reference {\"command\": \"set_occurrence_flexible\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_flexible",
      "occurrence": "Hinge:1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_occurrence_flexible"
    },
    "flexible": {
      "default": true,
      "description": "true flexible, false rigid",
      "type": "boolean"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "set_occurrence_flexible",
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

Flexible subassemblies > Making an occurrence flexible

| Command | Fields | Result |
|---|---|---|
| `set_occurrence_flexible` | `occurrence` (uid, name or path), `flexible` (default true; false makes it rigid) | `flexible`; its component's joints move in its parent for it alone, and its free parts are placed there by the parent's joints alone; one undo step `Make Hinge:1 Flexible` (`Make Hinge:1 Rigid`), none when nothing changes |

## Components and occurrences

- **Elsewhere.** An occurrence moves to another parent with
  `reparent_occurrence` ([Moving an occurrence to another
  parent](#moving-an-occurrence-to-another-parent)); `set_occurrence_flexible`
  makes an occurrence flexible: its component's joints move in its parent
  for it alone, and its free parts are placed there by the parent's joints
  alone ([Flexible subassemblies](#flexible-subassemblies)).

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A design linked with its
components](linked-designs.md#a-design-linked-with-its-components),
for library parts:

- **Read only, flexible.** Nothing of it is edited here: `drive_joint` of
  its joints without `occurrence` is refused (`Hinge box is linked from
  boxes/hinge-box.mitcad; it changes only with that file`). Its
  occurrence made Flexible (`set_occurrence_flexible`) drives the joints
  for it alone: `drive_joint` with `occurrence`, drags, Animate Joint;
  a value past the joint's limits is refused (`the position of rz is
  outside its limits`).

### Flexible subassemblies > Making an occurrence flexible

```json
{"cmd": "set_occurrence_flexible", "occurrence": "Hinge:1"}
```

Driving and dragging inside it: `drive_joint` and `drag_occurrence` with
`occurrence` ([Joint commands and queries](#joint-commands-and-queries),
[Joint drags](#drags-start-where-the-components-are-shown)).

## A design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or `config`
too, [Options](#options-of-a-linked-tree)) keeps the design's structure,
read only, so that its occurrence can be made Flexible
([Flexible subassemblies](assemblies.md#flexible-subassemblies))
and moves as a flexible copy does:

- **Flexible.** The linked component has components in it, so its
  occurrence can be made flexible (`set_occurrence_flexible`): the
  design's joints then move in the parent for it alone (`drive_joint` with
  `occurrence`, drags, Animate, motion study keys with `occurrence`:
  [Motion study keys for a flexible
  occurrence](#motion-study-keys-for-a-flexible-occurrence)), and the
  parent's joints may join the design's parts (`"occurrence": "O1/O3"`).
  A new occurrence starts Flexible when its mechanism can move
  ([below](#a-new-linked-subassembly-starts-flexible)).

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
