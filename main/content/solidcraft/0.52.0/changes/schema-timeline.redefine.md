{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "timeline.redefine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-timeline.redefine.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/timeline.redefine.md)

[Current command](../commands/timeline.redefine.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/CommandParams/description ` | See value pair 1 | See value pair 1 |
| ` /properties/params/description ` | ` "That command's parameters. Default: none." ` | `` "That command's parameters. Body patterns also accept `body_name_template` as\n`body_names`; both must be nonempty strings and agree if supplied together. Default: none." `` |

#### Value pair 1: ` /$defs/CommandParams/description `

**0.50.0**

```json
"The parameters of the feature's command, as `describe_command` shows them for it: the feature is rebuilt from them. Keys it takes that this leaves out take their defaults, except that some are kept from the feature being edited: an extrude's or revolve's `convention` and an extrude's run-to body, a feature's `participants`, a frame member's `names` (when `body_name` is unchanged) and `next_pair`, a thread's old size, a perforation's outline and an emboss's face. Any value is read here and passed on, and the command refuses what is not its parameters. `name` is ignored: the feature keeps its name."
```

**0.52.0**

```json
"The parameters of the feature's command, as `describe_command` shows them for it: the feature is rebuilt from them. Keys it takes that this leaves out take their defaults, except that some are kept from the feature being edited: an extrude's or revolve's `convention` and an extrude's run-to body, a feature's `participants`, a frame member's `names` (when `body_name` is unchanged) and `next_pair`, a thread's old size, a perforation's outline and an emboss's face. Any value is read here and passed on, and the command refuses what is not its parameters. `name` is ignored: the feature keeps its name. Body patterns accept a `body_name_template` string or a `body_names` list of pinned names; giving both is refused."
```

Native metadata comparison only; runtime compatibility is not verified.
