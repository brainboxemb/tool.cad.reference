{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "trim_surface",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/trim_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/trim_surface.json)

Surface modelling \> trim\_surface

## Native reference text

### trim_surface

```json
{"type": "trim_surface", "body": "F3.b0", "tool": "F4", "offset": 2, "extend": true,
 "keep": [[50, -1, 4]]}
{"type": "trim_surface", "body": "F3.b0", "tool": {"sketch": "F5", "curves": ["c1", "c4"]},
 "direction": [0, 0, 1], "keep": [[10, 5, 0]]}
```

A surface body cut by `tool` and only the pieces kept that the `keep`
points (mm, the component's coordinates; at least one) pick, the piece
nearest each. The tool is `split_face`'s
([Face features](commands.md#face-features-shell-draft-offset_face-delete_face-replace_face-split_body-split_face)):
a plane (moved `offset` along its normal), a face of any body (continued along its
surface with `extend`, the default), a body, or sketch curves, open or
closed, swept both ways along `direction` (the sketch's normal when left
out). Pieces are the faces cut apart and joined again where their edges
meet away from the tool. The body keeps its id and its faces their names
(`#k` for the pieces of one face). Refused: a solid (`Split Body divides
solids`), the body as its own tool, no keep point; the kernel fails a
tool that does not cut the surface apart.
