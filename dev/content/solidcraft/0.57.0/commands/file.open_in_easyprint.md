{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "file.open_in_easyprint",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/file.open_in_easyprint.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/file.open_in_easyprint.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/file.open_in_easyprint.json)

Open with EasyPrint

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (7e2995b7)](https://github.com/tangency-labs/solidcraft/tree/7e2995b7b28dc8bde00ff9159c191839a95634f6)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | consent: bool (required: true only once the user has agreed to upload the model to Printables' servers; it stays there for 30 minutes and opening it needs a Printables sign-in); |
| 2 | bodies?: \[names\] (default: the selected bodies); |
| 3 | format?: 3mf\|stl (default 3mf, in millimetres) → uploads the bodies to EasyPrint, Printables' slicer in the browser, and opens it in the browser. 100 MB at most. Works in the desktop app and the browser build; the CLI has no way to upload yet |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
consent: bool (required: true only once the user has agreed to upload the model to Printables' servers; it stays there for 30 minutes and opening it needs a Printables sign-in); bodies?: [names] (default: the selected bodies); format?: 3mf|stl (default 3mf, in millimetres) → uploads the bodies to EasyPrint, Printables' slicer in the browser, and opens it in the browser. 100 MB at most. Works in the desktop app and the browser build; the CLI has no way to upload yet
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mesh_export",
  "id": "file.open_in_easyprint",
  "label": "Open with EasyPrint",
  "panel": "",
  "params": "consent: bool (required: true only once the user has agreed to upload the model to Printables' servers; it stays there for 30 minutes and opening it needs a Printables sign-in); bodies?: [names] (default: the selected bodies); format?: 3mf|stl (default 3mf, in millimetres) → uploads the bodies to EasyPrint, Printables' slicer in the browser, and opens it in the browser. 100 MB at most. Works in the desktop app and the browser build; the CLI has no way to upload yet",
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
| [0.61.0](../../0.61.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/file.open_in_easyprint.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.open_in_easyprint.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
