{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "document.units",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/document.units.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/document.units.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/document.units.json)

## Input JSON Schema

Change the units the design shows lengths in, and reads a bare number in. Values keep their meaning: a unit-less parameter holding a bare number that lengths read is written with the old unit (\`10\` becomes \`10 mm\`) when that keeps those lengths where they were. One undo step; the same units again changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` units ` | [` DesignUnits `](#input-json-schema-type-designunits) | Yes | The design's new units: mm, cm, m, in or ft. |  |


### Referenced types

#### Input JSON Schema type DesignUnits

` string `

The units the design shows lengths in. enum: ` ["mm", "cm", "m", "in", "ft"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DesignUnits": {
      "description": "The units the design shows lengths in.",
      "enum": [
        "mm",
        "cm",
        "m",
        "in",
        "ft"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change the units the design shows lengths in, and reads a bare number in. Values keep their\nmeaning: a unit-less parameter holding a bare number that lengths read is written with the\nold unit (`10` becomes `10 mm`) when that keeps those lengths where they were. One undo\nstep; the same units again changes nothing.",
  "properties": {
    "units": {
      "$ref": "#/$defs/DesignUnits",
      "description": "The design's new units: mm, cm, m, in or ft."
    }
  },
  "required": [
    "units"
  ],
  "title": "DocumentUnitsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.units\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kept ` | ` array ` of (` string `) | Yes | The unit-less parameters now written with the old unit, so the lengths that read them stay where they were. Empty when nothing needed it, or the units didn't change. |  |
| ` units ` | ` string ` | Yes | The design's units now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | The lengths of features, each with its feature's name, that read otherwise in the new unit and that the old one could not be written into (\`round(w)\`), so their size may have changed; and the sketches with an equation curve whose plain numbers follow the unit. Absent when there is none. |  |


### Structure: ` kept `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.units` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kept": {
      "description": "The unit-less parameters now written with the old unit, so the lengths that read them\nstay where they were. Empty when nothing needed it, or the units didn't change.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "units": {
      "description": "The design's units now.",
      "type": "string"
    },
    "warning": {
      "description": "The lengths of features, each with its feature's name, that read otherwise in the new unit and that the old one\ncould not be written into (`round(w)`), so their size may have changed; and the sketches with an equation curve\nwhose plain numbers follow the unit. Absent when there is none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "units",
    "kept"
  ],
  "title": "DocumentUnitsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
units: mm|cm|m|in|ft (display and unit-less parameters; values keep their meaning)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "document.units",
  "label": "Change Design Units",
  "panel": "",
  "params": "units: mm|cm|m|in|ft (display and unit-less parameters; values keep their meaning)",
  "ribbon": [
    {
      "group": "Design",
      "in_menu": false,
      "label": "Units",
      "tab": "Manage"
    }
  ],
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
