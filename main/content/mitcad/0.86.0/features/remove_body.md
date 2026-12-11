{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "remove_body",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/remove_body.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/remove_body.json)

Feature definitions \> remove\_body

## Native reference text

### remove_body

```json
{"type": "remove_body", "bodies": ["F4.b1"]}
```

Takes the bodies out of the design (`RemoveBody<n>`): the features before
it keep their results, and a later feature that refers to a removed body
fails. A body is listed once. A listed piece of a split that the split no
longer makes after an upstream edit is passed by with a warning
([Body ids of a split's pieces](#body-ids-of-a-splits-pieces)).
