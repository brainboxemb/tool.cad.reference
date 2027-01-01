{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "frame.end_plate.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-frame.end_plate.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: id|name of an Endplate Connector, mating_kind?: the kind of mating face (its place in the reply's mating) to give scan lines and hole clearances for (default none: no kind's) → mark, variant (the profile and cut it fits), section: the profile's section where the member meets the end plate (the end face, or behind it for inward plates), in plate mm (outline first, then holes; from the first end that resolves), beside: the faces facing that end's plates of the nearest body in front of them (up to the plates' larger side away, at most 2000 mm, or the plates' thickness into them; each face only where no nearer one hides it), in plate mm (each region's outline, then its holes), ends: [{number, body}] (body: the end plate's, null while the end is skipped), checks: [{level: ok|info|warn|err, text, mating?, kind?}], fitting: [{body, index, point}] (member end faces, as the design is now, that would fit and no Endplate Connector has yet; at most 256), mating: [{label, ends, thickness, tube, taper, gap, outline, lines: [{from, to, runs: [{at, verdict}]}], holes: [{state, clearance}], plate: [verdict], conflicts}] (the kinds of mating face, most ends first, in plate mm; verdicts flat|root_radius|corner_radius|behind|off|open|proud; hole states clear|shared|on_root|on_corner|behind|off|no_partner|overlap); a check line of the Mating Surface's has mating: true, and kind when it is about one kind"
```

**0.79.0**

```json
"feature: id|name of an Endplate Connector, mating_kind?: the kind of mating face (its place in the reply's mating) to give scan lines and hole clearances for (default none: no kind's) → mark, variant (the profile and cut it fits), section: the profile's section where the member meets the end plate (the end face, or behind it for inward plates), in plate mm (outline first, then holes; from the first end that resolves), beside: the faces facing that end's plates of the nearest body in front of them (up to the plates' larger side away, at most 2000 mm, or the plates' thickness into them; each face only where no nearer one hides it), in plate mm (each region's outline, then its holes), ends: [{number, body, face_body, turn}] (body: the end plate's, null while the end is skipped; turn: degrees its plates are turned), checks: [{level: ok|info|warn|err, text, mating?, kind?}], fitting: [{body, index, point}] (member end faces, as the design is now, that would fit and no Endplate Connector has yet; at most 256), mating: [{label, ends, thickness, tube, taper, gap, outline, lines: [{from, to, runs: [{at, verdict}]}], holes: [{state, clearance}], plate: [verdict], conflicts}] (the kinds of mating face, most ends first, in plate mm; verdicts flat|root_radius|corner_radius|behind|off|open|proud; hole states clear|shared|on_root|on_corner|behind|off|no_partner|overlap); a check line of the Mating Surface's has mating: true, and kind when it is about one kind"
```

Native metadata comparison only; runtime compatibility is not verified.
