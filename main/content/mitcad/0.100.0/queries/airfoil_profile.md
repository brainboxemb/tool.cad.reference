{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "airfoil_profile",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/airfoil_profile.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/airfoil_profile.json)

Airfoils in a sketch \> An airfoil's profile values

## Native reference text

Airfoils in a sketch > An airfoil's profile values

| Query | Fields | Result |
|---|---|---|
| `airfoil_profile` | `profile` (optional: the inputs as they are now, `type` and the type's values, as the airfoil commands take them), `family` (optional: a `type` of the table below to change them to, or `file`), `designation` (optional: `NACA 2412` or `2412`, set into them), `replace_formulas` (default false: the designation's numbers, or with `family` alone the numbers they give now, in place of formulas), `owner` (optional: the feature whose own parameters the inputs name); or `file` alone: the text of [an airfoil file](#an-airfoil-from-a-file) | `profile` (the inputs to send), `texts` (each value as a field shows it, a ratio in percent), `values` (what each gives now, `null` when it cannot be read), `designation` (of exactly these values, `null` for a custom profile), `kept` (the formulas a designation left although they give another value: `field`, `formula`, `value`, `text`, `preset`, `preset_text`), `dropped` (the formulas of values that the answer's family does not have: `field`, `formula`), `file` (of a file's section: `name`, `points`, `deviation`, and for a `file` read now `layout` and `warnings`). A designation that is none, a file that is no airfoil, and no field given, are refused in words |

## Airfoils in a sketch

| Command | Fields | Result |
|---|---|---|
| `sketch.airfoil` | `sketch`; `designation` (`NACA 2412`, `0012`, `23012`, `63-212`), `profile` (`type` and the type's values) or both (the designation first, then the values given); `trailing_edge` (`{"type": "standard"}`, the default, `{"type": "sharp"}` or `{"type": "custom", "thickness": 1}`); `chord` (default 100 mm), `incidence_angle` (0), `pivot_ratio` (0: the leading edge), `x`, `y` (0: where the pivot lies) | `made`: the curves; `airfoil`: `id` (`k<n>`) and by name `upper`, `lower`, `trailing_edge` (null when sharp), `chord`, `leading_edge`, `upper_end`, `lower_end`, `chord_end`, `pivot`, `quarter_chord`, `deviation` (mm); `parameters`: those made |
| `sketch.edit_airfoil` | `sketch`, `airfoil` (`k<n>`); any of the fields above, `profile` with only the values that change, or with another `type` for [another family](#an-airfoils-profile-values); `replace_formulas` (default false: the designation's numbers, or with another `type` alone the numbers they give now, in place of formulas) | `airfoil` as above; `kept`: the formulas the designation left although they give another value, `dropped`: the formulas of values that the new family, or an airfoil file, does not have, also with `replace_formulas`; both as `airfoil_profile` lists them and left out when there are none |

### Airfoils in a sketch > An airfoil's profile values

```json
{"query": "airfoil_profile", "designation": "2412",
 "profile": {"type": "naca_four_digit", "camber_ratio": "0 %", "camber_position_ratio": "0 %",
             "thickness_ratio": "Thick / 2"}}
{"query": "airfoil_profile", "family": "naca_five_digit",
 "profile": {"type": "naca_four_digit", "camber_ratio": "Bend", "camber_position_ratio": "40 %",
             "thickness_ratio": "Thick / 2"}}
```

### Airfoils in a sketch > An airfoil from a file

```json
{"cmd": "sketch.airfoil", "sketch": "F1", "chord": "Chord = 300 mm",
 "profile": {"type": "file", "text": "ROOT SECTION\n1.0000 0.0010\n0.7500 0.0540\n…"}}
{"cmd": "sketch.edit_airfoil", "sketch": "F1", "airfoil": "k1",
 "profile": {"text": "…another file's lines…"}}
{"query": "airfoil_profile", "file": "…the file's lines…"}
```

- **What the file says** is in the `file` of the sketch commands' results and
  of `airfoil_profile`: `name`, `points` (how many), `deviation` (the largest
  distance of a point from its curve, a share of the chord), `layout`
  (`selig` or `lednicer`) and `warnings` (lines skipped, further columns
  ignored). `add_feature` and `edit_feature` with a wing do not answer it: ask
  `airfoil_profile` first and send its `profile`.

## Wing: a solid panel from two airfoils

A profile is any of [the families](sketch-geometry.md#an-airfoils-profile-values)
(`naca_five_digit`, `naca_six_series` and so on), the root's and the tip's
each its own: `airfoil_profile` turns a designation such as `63A210` into the
inputs to send here, and changes the family of a stored profile.
