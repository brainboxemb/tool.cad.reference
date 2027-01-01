{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_body",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/remove_body.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/remove_body.json)

Feature definitions \> remove\_body

## Native reference text

### remove_body

Takes bodies out of the design (`RemoveBody<n>`): a split's unwanted
piece, or a tool body not wanted any more, without hiding it.

```json
{"type": "remove_body", "bodies": ["F4.b1"]}
```

- `bodies`: the bodies to remove, each listed once.

The features before it keep their results, and a later feature that
refers to a removed body fails. A listed piece of a split that the split
does not make any more after an upstream edit is passed by with a warning
(`body F4.b1 is a piece Extrude2 no longer makes (its pieces changed):
nothing to remove`; [Body ids of a split's
pieces](#body-ids-of-a-splits-pieces)). Mesh bodies are removed as any
body. Save Component as Design and Create Components from Bodies write a
`remove_body` where they take a component's bodies out of the design
([Saving a component as a design](linked-designs.md#saving-a-component-as-a-design)).

A `remove_body` of every piece below a volume (`{"smaller_than": …}`) is
not offered: a definition's values are lengths, angles or unitless
numbers, and a size filter over a component's bodies would take small
bodies that are no fragments as well; with the ids kept, the named pieces
stay right.
