{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "feature_faces",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/feature_faces.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/feature_faces.json)

Appearances that follow a feature's faces

## Native reference text

Appearances that follow a feature's faces

| Query | Fields | Result |
|---|---|---|
| `feature_faces` | `uid` (a feature) | `uid`, `name`, `bodies`: `[{"body", "faces" (indices in the body's face order), "names" (a name of each face: the feature's own where it has one)}]`, empty when the feature has no faces at the marker; `appearance` when one follows its faces |

## Deleting Build operations

- `ends`: the ends it treats (`{"component", "end", "part"}`), whose faces
  `feature_faces` of the derived part `part` names `<part>:end_a` and
  `<part>:end_b`; `cuts`: the cuts of a wood joint that has no feature of its
  own (`{"component", "cut", "part"}`), their faces `<part>:joint_<cut>(…)`.

## Appearances that follow a feature's faces

```json
{"cmd": "set_feature_appearance", "features": ["F4"], "appearance": "paint_red"}
{"query": "feature_faces", "uid": "F4"}
{"cmd": "set_feature_appearance", "features": ["F4"], "appearance": null}
```

- Only a body the linked feature or a later one set has its face names
  read for a link (a body's shape at the marker is its last setter's):
  the `bodies` query and `feature_faces` leave the other bodies' faces
  unread.
