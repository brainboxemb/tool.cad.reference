{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "unstitch",
  "type": "reference",
  "url": "/mitcad/0.79.0/features/unstitch.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.79.0/features/unstitch.json)

Surface modelling \> unstitch

## Native reference text

### unstitch

```json
{"type": "unstitch", "body": "F1.b0", "faces": ["F1:end(r{…})"]}
```

A body taken apart into surface bodies: each face in `faces` its own new
body (`<feature>.b0`, `.b1`, … in the order named) and the faces left one
surface body that keeps the body's id. Without `faces` every face comes
apart: the first stays the body, each other one a new body. A solid comes
apart into surfaces; the faces keep their names.
