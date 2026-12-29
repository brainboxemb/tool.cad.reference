{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "copy_bodies",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/copy_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/copy_bodies.json)

Queries \> copy\_bodies

## Native reference text

Queries > copy_bodies

| Query | Fields | Result |
| --- | --- | --- |
| `copy_bodies` | `bodies` (each `{"body": "F2.b0", "occurrence": "O1/O4"}`: a body where it is shown; `occurrence` empty or left out for a body of the root), `occurrences` (occurrence paths, uids or names: their visible bodies) | `source` (the design's name), `count`, `names` (the bodies' names), `bodies` (each `name`, `brep` (its shape placed in the design's coordinates, the B-rep data as a base feature writes it), `mesh`, `material` and `material_appearance` (the material the design gives it and its default appearance there, as definitions), `appearance` (its own appearance or its component's, as a definition), `face_appearances` (painted faces by their place among the body's faces), `reference` (true for a wing copied with a body of the [Wing Structure](#wing-structure-ribs-and-spars-made-to-a-wing) that stands in its place) and `wing` (the same number for that wing and its structure's bodies)) |

### Commands > paste_bodies

Pastes bodies that [`copy_bodies`](#copy_bodies) gave, from this design or
another, as independent bodies: one base feature at the timeline marker in
the active component.

| Command | Fields | Result |
|---|---|---|
| `paste_bodies` | `bodies` (as `copy_bodies` gave them), `source` (a label) | `feature` (the new base feature), `feature_name`, `bodies` (one per copied body, in their order), `names`, `component` (the active one); undo step `Paste Screw` or `Paste 2 Bodies` |

### Queries > copy_bodies

```json
{"query": "copy_bodies", "bodies": [{"body": "F1.b0"}], "occurrences": ["O1"]}
```

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **A reference wing** (`source_use` of a [Wing
  Structure](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing)): a body that the source
  design counts only as a reference is one here too, so the wing and its
  structure are not both in the masses, parts lists, exports and prints. Its
  entry of the base feature's `bodies` has `"reference": true`, and the wing's
  and its structure's have the same `wing`, a text that tells the wings apart
  when their bodies are copied (`copy_bodies`); a component
  linked with options takes it from the source as its part evaluates it. It
  is read again with the link.
