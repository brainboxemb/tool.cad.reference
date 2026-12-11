{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "file.stl_to_step",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/file.stl_to_step.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/file.stl_to_step.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/file.stl_to_step.json)

Convert STL to STEP

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (7e2995b7)](https://github.com/tangency-labs/solidcraft/tree/7e2995b7b28dc8bde00ff9159c191839a95634f6)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | input: STL (.stl) file path; |
| 2 | output: STEP (.step or .stp) file path; |
| 3 | units?: mm\|cm\|m\|in\|ft (default mm); |
| 4 | tolerance?: length expression (default 0.05 mm); → \{input, path, bytes, format, converted\_bodies\}: converts the STL in a temporary design, leaving the open design unchanged |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
input: STL (.stl) file path; output: STEP (.step or .stp) file path; units?: mm|cm|m|in|ft (default mm); tolerance?: length expression (default 0.05 mm); → {input, path, bytes, format, converted_bodies}: converts the STL in a temporary design, leaving the open design unchanged
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.stl_to_step",
  "label": "Convert STL to STEP",
  "panel": "",
  "params": "input: STL (.stl) file path; output: STEP (.step or .stp) file path; units?: mm|cm|m|in|ft (default mm); tolerance?: length expression (default 0.05 mm); → {input, path, bytes, format, converted_bodies}: converts the STL in a temporary design, leaving the open design unchanged",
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
| [0.61.0](../../0.61.0/commands/file.stl_to_step.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.stl_to_step.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.stl_to_step.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.stl_to_step.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.stl_to_step.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
