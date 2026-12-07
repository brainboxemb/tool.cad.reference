{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch.set_signed",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch.set_signed.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch.set_signed.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch.set_signed.json)

## Native command JSON Schema

Makes a horizontal or vertical distance signed (b - a) or not; the point stays. Its reference: model\_reference \{"command": "sketch.set\_signed"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_signed" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` signed ` | ` boolean ` | No | Signed | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_signed",
    "dimension": "k3",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a horizontal or vertical distance signed (b - a) or not; the point stays. Its reference: model_reference {\"command\": \"sketch.set_signed\"}.",
  "examples": [
    {
      "cmd": "sketch.set_signed",
      "dimension": "k3",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_signed"
    },
    "dimension": {
      "description": "The dimension (k<n>)",
      "type": "string"
    },
    "signed": {
      "default": true,
      "description": "Signed",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "dimension"
  ],
  "title": "sketch.set_signed",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.set_signed` | `dimension` (a `horizontal_distance` or `vertical_distance`), `signed` (default true) | the point stays where it is: a driving value is negated where `b` lies on the negative side (see [Signed point dimensions](commands-2.md#signed-point-dimensions)) |

## Signed point dimensions

`sketch.set_signed` switches an existing horizontal or vertical distance
between signed and unsigned (mitcad#409), one undo step `Change Dimension
in Sketch1`, keeping the point where it is:

```json
{"cmd": "sketch.set_signed", "sketch": "F1", "dimension": "k4", "signed": true}
```

- Where `b` lies on the positive side of `a` (or level with it), the
  value stays as it is. Where it lies on the negative side, a driving
  value is negated: a value without parameters as a number (30 becomes
  -30), an expression as `-(…)` (`r * 0.6` becomes `-(r * 0.6)`; one
  that is `-(…)` already loses it instead, so switching back and forth
  does not nest), and a dimension that uses another parameter by name
  gets an expression of its own (`w` becomes `-w`).

- A driven dimension only measures the other way.

- Other dimension types are refused (`dimension k3 is a length, not a
  horizontal or vertical distance`); switching to what it is already
  changes nothing.
