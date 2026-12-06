{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "plugin.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-plugin.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/plugin.edit.md)

[Current command](../commands/plugin.edit.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/RunUsage ` | See value pair 1 | See value pair 1 |
| ` /properties/usage ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/RunUsage"}, {"type": "null"}], "description": "The fuel and host calls the entry used, each beside its limit. Omitted when no entry ran."} ` |

#### Value pair 1: ` /$defs/RunUsage `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "What one finished run used of its budgets, each beside the limit the run had.\nEvery budget of `runtime.limits` has its pair of figures here.",
  "properties": {
    "deadline_ms": {
      "description": "The run's deadline for that time, in milliseconds.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fuel_consumed": {
      "description": "Fuel the guest's code used.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "fuel_limit": {
      "description": "The run's fuel budget (`runtime.limits.fuel`, under the user's ceiling).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "host_calls": {
      "description": "Host calls the guest made.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "host_calls_limit": {
      "description": "The run's host-call budget.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "memory_limit_bytes": {
      "description": "The run's memory budget (`runtime.limits.memory_mib`), in bytes.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "memory_peak_bytes": {
      "description": "The largest size the guest's memory reached, in bytes.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "running_ms": {
      "description": "The time the guest's own code ran, in whole milliseconds. Time inside host calls does\nnot count, as for the deadline.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "fuel_consumed",
    "fuel_limit",
    "host_calls",
    "host_calls_limit",
    "memory_peak_bytes",
    "memory_limit_bytes",
    "running_ms",
    "deadline_ms"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
