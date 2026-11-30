{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "parameters.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-parameters.list.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/parameters.list.md)

[Current command](../commands/parameters.list.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/filter/description ` | `` "Which parameters, ignoring case: `all`, `user`, `sketch` (dimensions), `feature` (inputs),\n`model` (every one but the user's) or `favorites`. Anything else lists all. Default: all." `` | `` "Which parameters, ignoring case: `all`, `user`, `sketch` (dimensions), `driven` (read-only\ndriven sketch dimensions), `feature` (inputs), `model` (every one but the user's) or\n`favorites`. Anything else lists all. Default: all." `` |

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ParameterRow/properties/feature/description ` | ` "For a feature input: the feature." ` | ` "For a feature input or driven dimension: the feature or sketch name." ` |
| ` /$defs/ParameterRow/properties/input/description ` | ` "For a feature input: the input's label." ` | ` "For a feature input or driven dimension: the input's label." ` |
| ` /$defs/ParameterRow/properties/read_only ` | **Not present** | ` {"description": "True for read-only evaluated parameters (such as driven sketch dimensions).", "type": "boolean"} ` |
| ` /$defs/ParameterRow/properties/source/description ` | `` "`user`, `sketch` (a dimension) or `feature` (a feature's named input)." `` | `` "`user`, `sketch` (a dimension), `driven` (a read-only driven sketch dimension) or `feature` (a feature's named input)." `` |
| ` /$defs/ParameterRow/properties/value/description ` | `` "Its value in mm for a length and degrees for an angle, whatever its own unit; `null` if\nit can't be worked out (a text parameter has none)." `` | `` "Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and mm²\nfor an area, whatever its own unit; `null` if it can't be worked out (a text parameter has\nnone)." `` |

Native metadata comparison only; runtime compatibility is not verified.
