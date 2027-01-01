{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.set_rho",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.set_rho.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.set_rho.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.set_rho.json)

## Native command JSON Schema

Changes a conic's Rho: a number between 0 and 1, a parameter's name or an expression of parameters (the conic follows it); an empty text stops it following a parameter. Its reference: model\_reference \{"command": "sketch.set\_rho"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_rho" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The conic (c\<n\>) |  |
| ` rho ` | ` number \| string ` | Yes | Its Rho: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_rho",
    "curve": "c4",
    "rho": "shoulder_rho",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a conic's Rho: a number between 0 and 1, a parameter's name or an expression of parameters (the conic follows it); an empty text stops it following a parameter. Its reference: model_reference {\"command\": \"sketch.set_rho\"}.",
  "examples": [
    {
      "cmd": "sketch.set_rho",
      "curve": "c4",
      "rho": "shoulder_rho",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_rho"
    },
    "curve": {
      "description": "The conic (c<n>)",
      "type": "string"
    },
    "rho": {
      "description": "Its Rho: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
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
    "curve",
    "rho"
  ],
  "title": "sketch.set_rho",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.set_rho` | `curve` (a conic), `rho` (a number, a parameter's name or an expression; `""` stops it following a parameter) | one undo step `Change Rho in <sketch>`; refused for a curve that is no conic and a value outside (0, 1); see [Conic curves in a sketch](#conic-curves-in-a-sketch) |

### Sketch commands > Conic curves in a sketch

```json
{"cmd": "sketch.conic", "sketch": "F1", "start": [0, 0], "end": [20, 0],
 "apex": [10, 10], "rho": 0.7}
{"cmd": "sketch.set_rho", "sketch": "F1", "curve": "c4", "rho": "shoulder / 2"}
```

- **Copies have their original's Rho:** a pattern's copies, and a mirrored
  conic, which the sketch's `conic_links` ties to its original (`{"curve":
  "c8", "of": "c4"}`). A new Rho or a changed parameter reshapes them all,
  and `sketch.set_rho` on a copy sets the original's. A mirrored conic has
  a Rho of its own once a Symmetric between its points and the original's
  is deleted, the original is deleted, or either is trimmed; one mirrored
  in a design saved before `conic_links` has its own from the start.

- **Refused in words** (`sketch.conic`): `rho` outside (0, 1), two of the
  three points at one place (or one point given twice), and the shoulder on
  the line through the ends. `sketch.set_rho` refuses a curve that is no
  conic.
