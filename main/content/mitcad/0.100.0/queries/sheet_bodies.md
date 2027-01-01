{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_bodies",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_bodies.json)

Queries \> sheet\_bodies

## Native reference text

### sheet_bodies

```json
{"query": "sheet_bodies"}
```

Every sheet-metal body at the marker, for the browser's Sheet Metal folder:
`body`, `name`, `status`, `reason` (for a sheet a feature took away, which
feature and why, in words, as a sheet feature on the body is refused; else
null), `rules` and `rules_name`, the resolved `thickness`,
`bend_radius`, `allowance` (the rules' allowance method's type, such as
`k_factor`, `bend_table` or `equation`), `k_factor` (null for a method other
than a K-factor), `process` and `kerf`, the numbers of `panels`, `bends` and
`open` bends, and `flat_pattern`: null without a Flat Pattern item, else its
`status` (with `area` and `bends` when valid, `diagnostics` otherwise: the
reason in words, as [`flat_pattern`](#flat_pattern) gives it), `shown`,
`stationary`, `reference_side` and `face` (the face picked as the Fixed Face
on a lofted flange or a contour roll, else null). For a sheet laid flat by triangulation
([`sheet_convert`](#sheet_convert) with `development` `triangulated`) it gives
the Flat Pattern's `approximation` (`method`, `triangles`, `edges`, `across`,
`seam`, `holes`) without the `folds`. The browser's rules row names the
allowance method ("bend table", "unfold equation"). It is an MCP read-only
query.


## Discard History

| Query | Fields | Result |
|---|---|---|
| `discard_history` | as the command's | `component`, `name`, `features`, `sketches`, `construction`, `assembly_features`, `suppressed`, `after_marker`, `new_bodies`, `kept_bodies`, `components`, `occurrences`, `sheet_bodies`, `build_parts`, `kept_components` (counts), `lost` (what goes, in words), `left_alone` (in words, or null), `blocked` (why the command cannot run, in words, or null); changes nothing |

- **Left alone:** linked and library components (refused: *a linked
  component is left alone: …*), BUILD parts (a derived component, a bound
  length, an edge frame, a frame plate: `build_parts`) and sheet metal bodies
  (`sheet_bodies`), with every feature they need and every feature that
  sets them; `left_alone` says it in words. A sketch that a member of the
  design has its section from stays too
  ([A sketch's region as a profile's section](build.md#a-sketchs-region-as-a-profiles-section)).

#### Sheet-metal bodies > The sheet-metal command UI

The Sheet Metal commands, the browser's Sheet Metal folder and the Flat
Pattern export use [`sheet_reference`](#sheet_reference),
[`sheet_seam`](#sheet_seam), [`sheet_corner_edges`](#sheet_corner_edges) and
[`sheet_bodies`](#sheet_bodies), and a Face may bring rules of its own
([`sheet_face`](#sheet_face)). The application's side:
[app/COMMANDS.md](../../../../app/COMMANDS-2.md#sheet-metal).

#### Feature definitions > sheet_rules > Rules: bend table and unfold equation

Two allowance methods of `sheet_rules` (and of a fold's own `allowance` on
`sheet_flange`, `sheet_bend` and `sheet_fold`), beside those of the
[allowance methods](#allowance-methods). Each gives a fold its flat length `A`
at the fold's own angle; the fold engine takes the effective K-factor
`(A / |angle| - r) / t` from it, as for every method, so the Flat Pattern, its
DXF, `export_bend_table` (its `k_factor` and `allowance_mm` columns) and a
drawing's flat pattern view follow the chosen method. The
[`sheet_bodies`](#sheet_bodies) query names it in `allowance`, and the
browser's rules row says "bend table" or "unfold equation".
