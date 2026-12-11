{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "placement_features",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/placement_features.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/placement_features.json)

The features that insert, move or join picks

## Native reference text

## The features that insert, move or join picks

The `placement_features` query lists the Timeline features that insert,
move or join what is picked in the 3D view, so that the Timeline can mark
them beside the feature that made a picked body (`BrowserController::showOwners`,
`app/COMMANDS.md` "Timeline marks of the occurrences picked in the view").
Nothing changes.

```json
{"query": "placement_features",
 "picks": [{"occurrence": "O1/O4", "body": "F2.b0"}, {"occurrence": "O2"}]}
→ {"features": ["F5", "F9", "F12"]}
```

- **`picks`**: each an `occurrence` path from the root (`""` or left out
  for the root) and optionally a `body` seen through it. A body picked in
  a placed component stands for that occurrence too.
- **`features`**: every feature that matches one of the picks, each once,
  in Timeline order (suppressed and rolled-back features too). A feature
  matches a pick when it is:
  - an **insertion** of the picked occurrence: the feature that made its
    component (a new-component operation, Component from Bodies), the base
    feature of a linked component, or the pattern whose copy the
    occurrence is;
  - a **Move/Copy** of the picked body (`move` with the body in `bodies`;
    shared by every occurrence of the body's component), or a Move/Copy
    (`move_occurrence`) or **Capture Position** of the picked occurrence;
  - a **joint** or **as-built joint** with either side on the picked
    occurrence or on an occurrence inside it, a joint with a side on the
    picked body's own geometry (a side without an occurrence), or a
    **rigid group** with the picked occurrence among its members.
- **Paths**: a feature stores its occurrence paths from its own
  component down. Such a path names a pick when the pick's path is an
  occurrence of the feature's component followed by the stored path. So a
  feature of a component placed several times applies to each of its
  occurrences, and a feature of the root names one placement by its full
  path, also through repeated nested subassemblies (`O1/O4` and `O2/O4`
  are told apart).
- A placement without a Timeline feature of its own (placed, copied, or
  inserted as a copy with its history) has no insertion to match; its
  other features still do. An unknown occurrence matches nothing.

Code: `core/model-api/src/placement_features.rs`. Tests:
`core/model-tests/assembly/src/placement_features_3536_tests.rs` (two
occurrences of a component made by a new-component extrude, each with its
own Move/Copy and joint, one on either side; a body Move/Copy in the
component; a component made empty with no insertion row; a joint on a
body of the root; several picks; Sub placed twice with Pin inside it).
