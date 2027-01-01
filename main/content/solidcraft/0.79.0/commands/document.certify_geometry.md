{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "document.certify_geometry",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/document.certify_geometry.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/document.certify_geometry.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/document.certify_geometry.json)

## Input JSON Schema

Turn "Certify geometry" on or off for the design (Document Settings). On, the design's blends, corner patches and offset sheets are built with their bounds proved; off (the default for new designs) they are built by sampling their exact definitions, several times faster, and the blend faces so built are written to exports as built and proved only when a check asks for the proof (\`diagnostics.validation\` with \`prove\`); with the setting on, an exact export (STEP) also proves any unchecked face first. The design is evaluated again under the new setting. One undo step; the same setting again changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | Yes | Whether the design proves its geometry's bounds. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turn \"Certify geometry\" on or off for the design (Document Settings). On, the design's\nblends, corner patches and offset sheets are built with their bounds proved; off (the default\nfor new designs) they are built by sampling their exact definitions, several times faster,\nand the blend faces so built are written to exports as built and proved only when a check\nasks for the proof (`diagnostics.validation` with `prove`); with the setting on, an exact\nexport (STEP) also proves any unchecked face first. The design is evaluated again under the\nnew setting. One undo step; the same setting again\nchanges nothing.",
  "properties": {
    "on": {
      "description": "Whether the design proves its geometry's bounds.",
      "type": "boolean"
    }
  },
  "required": [
    "on"
  ],
  "title": "DocumentCertifyGeometryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.certify\_geometry\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | Yes | The design's setting now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.certify_geometry` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "description": "The design's setting now.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "on"
  ],
  "title": "DocumentCertifyGeometryResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
on: bool (the design's blends, corner patches and offset sheets built with their bounds proved; off, the default, samples them, several times faster)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "document.certify_geometry",
  "label": "Certify Geometry",
  "panel": "",
  "params": "on: bool (the design's blends, corner patches and offset sheets built with their bounds proved; off, the default, samples them, several times faster)",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
