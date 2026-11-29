{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "mirror",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/mirror.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/mirror.json)

Feature definitions \> mirror

## Native reference text

### mirror

```json
{"type": "mirror", "objects": {"type": "bodies", "bodies": ["F2.b0"]},
 "plane": "yz", "combine": false, "compute": "adjust"}
```

A pattern of one copy, element 1 (`<mirror>:inst1(<face>)`). Mirrored
bodies are new bodies; `combine` joins each to its original when they
touch, and with `combine_any` (mitcad#1006, as for patterns) to every
mirrored body or image before it that it touches. Mirrored features reflect their finished tool (never a rebuilt
one); `original_bodies`, and fillets and chamfers among the features, as
for patterns. `scale` and `scale_groups` (mitcad#539) as for patterns
with two elements: the image scaled by the factor about its own centre
(FreeCAD's Scaled transformation after a mirror).

The mirror image of a nearly symmetric body lies on the body almost
everywhere, nearly but not exactly, and a boolean of the whole shapes
intersects every such pair of faces (minutes for free-form faces, often
with a wrong result). `combine` therefore joins an image that differs
from its body in at most half of the faces of each only where they
differ by more than 0.1 mm (`Kernel::join_near_copy`, mitcad#88):
material of the image within 0.1 mm of the body's faces is left out, and
an image that differs nowhere by more gives the body unchanged. Any other
image is joined whole. `MITCAD_NO_NEAR_COPIES=1` joins every image whole
(for comparisons).
