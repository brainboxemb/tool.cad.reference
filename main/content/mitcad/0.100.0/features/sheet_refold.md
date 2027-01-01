{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_refold",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/sheet_refold.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/sheet_refold.json)

Feature definitions \> sheet\_refold

## Native reference text

### sheet_refold

Refold: closes bends an earlier [sheet_unfold](#sheet_unfold) of the same
body opened, or folds back the curved panel it laid flat.

```json
{"type":"sheet_refold","body":"F3.b0","unfold":"F5",
 "bends":[{"feature":"F4","slot":0}]}
{"type":"sheet_refold","body":"F3.b0","unfold":"F5"}
```

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `unfold` | an earlier `sheet_unfold` of the same body |
| `bends` | the subset to close; empty or left out: every bend still open by that Unfold |

**Bends.** A bend opened by another Unfold, or one not open, is refused.
Refold holds the panel that the Unfold held, so it restores the folded
placement exactly. It rebuilds the cylinder from the bend's own radius, angle,
K and material-side parity at the current material; it never restores an old
shape, so material edited while the bend was open is folded with it.

**A curved panel laid flat.** Refold of that Unfold, with `bends` empty, gives
the chart its `folded` embedding back: what was cut while it lay flat is
wrapped onto the face at the same `u` and `v`, the same places round and along
it, and the Flat Pattern shows it. Editing the cuts earlier in the timeline,
undo, redo and reopening give the same correspondence. Refused in words: a
Refold with `bends` of such an Unfold (`the Unfold laid a curved face flat
and opened no bends: leave the bends empty to fold the face back`), of a face
that is not the sheet's one face any more (a flange, bend or face added), of
a bead or punch pressed into it, of material reaching past the cylinder's
development, and of an Unfold whose face is not flat any more.

Code: `core/model/src/features/sheet_unfold.rs` (`SheetRefoldDef`),
`core/model/src/sheet/folded/develop.rs` (`refold`, `folded_back`). Tests:
those of [sheet_unfold](#sheet_unfold).
