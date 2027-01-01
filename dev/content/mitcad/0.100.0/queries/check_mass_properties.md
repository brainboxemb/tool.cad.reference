{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "check_mass_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/check_mass_properties.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/check_mass_properties.json)

Mass property overrides

## Native reference text

Mass property overrides

| Query | Fields | Result |
|---|---|---|
| `check_mass_properties` | the values of `override_mass_properties`, each optional: `mass` with `unit`, `center`, `inertia`; no target | `problems`: `[{"field", "message"}]`, at most one for each of `mass`, `center` and `inertia` (`field`), with the words the command refuses it with; empty when the command would take the values. Nothing changes |

## Mass property overrides

```json
{"query": "check_mass_properties", "mass": 0.75, "inertia": {"ixx": 1, "iyy": 1, "izz": 3}}
```

- **Checks.** Refused in words: a mass that is not a number greater than
  zero, a coordinate or a moment that is not finite, and moments no
  object has (a negative principal moment, or one larger than the other
  two together). A target the design does not have, the root component,
  a body not at the marker and an occurrence that does not place the
  body are refused too. `check_mass_properties` runs the same checks of
  the values without a target and without changing anything, for a dialog
  that checks them while they are typed.
