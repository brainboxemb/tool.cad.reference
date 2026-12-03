{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "file.stl_to_step",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/file.stl_to_step.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/file.stl_to_step.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/file.stl_to_step.json)

Convert STL to STEP

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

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
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.54.1](../../0.54.1/commands/file.stl_to_step.md) | unchanged | unchanged |
| 0.53.0 (current) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.stl_to_step.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
