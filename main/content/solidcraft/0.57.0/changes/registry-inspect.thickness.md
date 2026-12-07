{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.thickness — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-inspect.thickness.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/inspect.thickness.md)

[Current command](../commands/inspect.thickness.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": false, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"min?: the thinnest wall wanted, a length (default 1 mm), shown red and thinner red too; max?: the thickest wall wanted, a length (default none), shown blue and thicker blue too (without it, blue starts at twice `min`); a limit given as an expression follows the parameters it names; clear?: true turns the analysis off. Each shown solid body is shaded by the thickness of material behind its faces: from each point of its display mesh into the body along the face's inward normal to the face across, measured on the exact faces. → for each body, how many points were measured, the thinnest and thickest of them ({thickness, point, face}) and how many are thinner than `min` (and thicker than `max`); the thinnest place of all, with its body; and, past 64 shown bodies, the ones left out"
```

**0.57.0**

```json
"min?: the thinnest wall wanted, a length (default 1 mm), shown yellow and thinner yellow too; max?: the thickest wall wanted, a length (default none), shown navy and thicker navy too (without it, navy starts at twice `min`), through tan between them; a limit given as an expression follows the parameters it names; clear?: true turns the analysis off. Each shown solid body is shaded by the thickness of material behind its faces: from points of its display mesh into the body along the face's inward normal to the face across, measured on the exact faces. The work is bounded (about a second on ordinary parts): on a large or filleted body the points measured are spread over every face and each face is coloured from its own, and `not_measured` says how many were left. In the desktop app the bodies are measured beside the window (Esc stops it) and `measuring` names those not done yet; run it again for their numbers. → for each body, how many points were measured, the thinnest and thickest of them ({thickness, point, face}) and how many are thinner than `min` (and thicker than `max`); the thinnest place of all, with its body; and, past 64 shown bodies, the ones left out"
```

Native metadata comparison only; runtime compatibility is not verified.
