{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "measurement.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-measurement.delete.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/measurement.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete a kept measurement.",
    "properties": {
      "measurement": {
        "description": "The measurement's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "measurement"
    ],
    "title": "MeasurementDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of `measurement.delete`: the id that was removed.",
    "properties": {
      "deleted": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted"
    ],
    "title": "MeasurementDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
