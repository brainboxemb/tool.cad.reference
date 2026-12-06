{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "rest",
  "type": "reference",
  "url": "/mitcad/0.82.0/features/rest.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.82.0/features/rest.json)

Plastic part features \> rest

## Native reference text

### rest

```json
{"type": "rest", "body": "F10.b0", "face": "F10:top", "point": [430, 30, 3],
 "along": [1, 0, 0], "width": 10, "length": 20, "height": 4,
 "draft_angle": "2 deg", "thickness": 1, "rule": "F2"}
```

A pad centred on the point: round (`width` the diameter) or, with
`length`, a rectangle `length` along `along` (default the direction × X,
as a boss's first rib) and `width` across; `height` high, narrowing
by its draft (default the rule's, else none), solid or with `thickness` a
wall (thinner than half its width). Faces: its walls `side(c1)` …
`side(c4)` (round: `side(c1)`), its hollow's `side(c5)` … (`side(c2)`),
its top `end(…)`. Refused: a draft that closes it (or its wall) before its
top. It can be patterned and mirrored.

Tests: `core/model-tests/parts/src/plastic_tests.rs` (mock kernel),
`cli.plastic` (`tools/cli/tests/plastic.json`: analytic volumes, round
rims, the rules' defaults and warnings, refusals; mitcad#2511: a lip on a
hollow ball's rim whose inner wall is the cone tangent to the ball, a
lip's and a groove's leaning walls measured, a groove through a frustum's
leaning wall, a boss's hole cone and drafted, turned ribs measured, ribs
up to a wall and short of it), the `.solidcraft` test design `plastic`
(`cli.import_solidcraft`), `tools/ui-plastic-test.sh` and
`tools/ui-plastic-drafts-test.sh` (`app.ui-windows-plastic-drafts`,
`app.ui-macos-plastic-drafts`: the panel's new fields).
