import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_comparison.registry import compare, load_registry
from cad_reference.render import build

ROOT = Path(__file__).resolve().parents[3]


class ReferenceTests(unittest.TestCase):
    def test_change_classes(self):
        old = {"a": {"id": "a", "x": None}, "b": {"id": "b"}, "d": {"id": "d"}}
        new = {"a": {"id": "a"}, "c": {"id": "c"}, "d": {"id": "d"}}
        diff = compare(old, new)
        self.assertEqual(list(diff["added"]), ["c"])
        self.assertEqual(list(diff["removed"]), ["b"])
        self.assertEqual(diff["unchanged"], 1)
        self.assertEqual(diff["changed"]["a"]["x"]["before"], {"present": True, "value": None})
        self.assertFalse(diff["changed"]["a"]["x"]["after"]["present"])

    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "commands.json"
            path.write_text('[{"id":"a"},{"id":"a"}]')
            with self.assertRaises(ValueError):
                load_registry(path)

    def test_real_snapshots_and_determinism(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a", Path(temp) / "b"
            build(ROOT / "reference", a)
            build(ROOT / "reference", b)
            index = json.loads((a / "index.json").read_text())
            versions = {x["version"]: x for x in index["solidcraft"]}
            self.assertTrue({"0.42.0", "0.45.0", "0.48.1", "0.49.0", "0.50.0"} <= versions.keys())
            self.assertTrue(versions["0.42.0"]["registry"])
            self.assertTrue((a / "solidcraft/0.42.0/HISTORICAL_SOURCE.md").is_file())
            self.assertTrue(versions["0.43.0"]["registry"])
            self.assertEqual(versions["0.43.0"]["compared_to"], "0.42.0")
            self.assertEqual(versions["0.45.0"]["compared_to"], "0.43.0")
            for version, count in (("0.42.0", 647), ("0.43.0", 658)):
                self.assertEqual(len(json.loads((a / f"solidcraft/{version}/index.json").read_text())), count)
            self.assertEqual(len(json.loads((a / "solidcraft/0.50.0/index.json").read_text())), 930)
            self.assertTrue((a / "solidcraft/0.50.0/commands/solid.box.json").is_file())
            self.assertTrue(any((a / "solidcraft/0.50.0").glob("changes-from-*.json")))
            expected = {"0.42.0":647,"0.43.0":658,"0.45.0":819,"0.48.1":866,"0.49.0":886,"0.50.0":930,"0.52.0":994,"0.53.0":1012,"0.54.1":1028,"0.56.0":1078,"0.57.0":1090,"0.61.0":1144}
            previous = None
            for version, count in expected.items():
                entry = versions[version]
                self.assertEqual(entry["describe"]["command_count"], count)
                base = a / "solidcraft" / version
                self.assertEqual(len(list((base / "describe").glob("*.json"))), count)
                if previous:
                    self.assertEqual(entry["schema_compared_to"], previous)
                    delta = json.loads((base / f"schema-changes-from-{previous}.json").read_text())
                    self.assertEqual(entry["schema_changes"]["changed"], len(delta["changed"]))
                    self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["added"]), count)
                previous = version
            self.assertEqual(json.loads((a / "REFERENCE_FORMAT.json").read_text()), {"content":"markdown","version":1})
            self.assertFalse(list(a.rglob("*.html")))
            nav = json.loads((a / "data/reference_navigation.json").read_text())
            self.assertEqual(sum(row["count"] for row in nav["solidcraft"]["categories"]["0.50.0"]), 930)
            for page, prefix in ((a / "content/_index.md", "solidcraft/"),
                                 (a / "content/solidcraft/_index.md", "")):
                overview = page.read_text()
                self.assertIn(f"[0.50.0]({prefix}0.50.0/_index.md) | 930 | 864 / 862", overview)
                self.assertIn(f"[0.49.0: +44 / −0 / 72 changed]({prefix}0.50.0/changes.md)", overview)
                self.assertIn(f"[0.49.0: +44 / −0 / 81 changed]({prefix}0.50.0/changes.md)", overview)
                self.assertIn(f"[0.42.0]({prefix}0.42.0/_index.md) | 647 | 612 / 612 | Baseline | Baseline", overview)
                self.assertLess(overview.index("[0.50.0]"), overview.index("[0.42.0]"))
            latest = versions["0.52.0"]
            self.assertEqual(latest["compared_to"], "0.50.0")
            self.assertEqual(latest["schema_compared_to"], "0.50.0")
            self.assertEqual(latest["describe"]["input_schema_count"], 929)
            self.assertEqual(latest["describe"]["output_schema_count"], 927)
            self.assertEqual(latest["changes"]["added"] - latest["changes"]["removed"], 64)
            for page, prefix in ((a / "content/_index.md", "solidcraft/"),
                                 (a / "content/solidcraft/_index.md", "")):
                overview = page.read_text()
                self.assertIn(f"[0.52.0]({prefix}0.52.0/_index.md) | 994 | 929 / 927", overview)
                self.assertLess(overview.index("[0.52.0]"), overview.index("[0.50.0]"))
                for field in ("changes", "schema_changes"):
                    delta = latest[field]
                    self.assertIn(f"[0.50.0: +{delta['added']} / −{delta['removed']} / {delta['changed']} changed]({prefix}0.52.0/changes.md)", overview)
            newest = versions["0.53.0"]
            self.assertEqual(newest["compared_to"], "0.52.0")
            self.assertEqual(newest["schema_compared_to"], "0.52.0")
            self.assertEqual(newest["describe"]["input_schema_count"], 947)
            self.assertEqual(newest["describe"]["output_schema_count"], 945)
            self.assertEqual(newest["changes"]["added"] - newest["changes"]["removed"], 18)
            for page, prefix in ((a / "content/_index.md", "solidcraft/"),
                                 (a / "content/solidcraft/_index.md", "")):
                overview = page.read_text()
                self.assertIn(f"[0.53.0]({prefix}0.53.0/_index.md) | 1012 | 947 / 945", overview)
                self.assertLess(overview.index("[0.53.0]"), overview.index("[0.52.0]"))
                for field in ("changes", "schema_changes"):
                    delta = newest[field]
                    self.assertIn(f"[0.52.0: +{delta['added']} / −{delta['removed']} / {delta['changed']} changed]({prefix}0.53.0/changes.md)", overview)
            release = versions["0.54.1"]
            self.assertEqual(release["compared_to"], "0.53.0")
            self.assertEqual(release["schema_compared_to"], "0.53.0")
            self.assertEqual(release["describe"]["input_schema_count"], 963)
            self.assertEqual(release["describe"]["output_schema_count"], 961)
            self.assertEqual(release["changes"], {"added": 16, "removed": 0, "changed": 63})
            for page, prefix in ((a / "content/_index.md", "solidcraft/"),
                                 (a / "content/solidcraft/_index.md", "")):
                overview = page.read_text()
                self.assertIn(f"[0.54.1]({prefix}0.54.1/_index.md) | 1028 | 963 / 961", overview)
                self.assertLess(overview.index("[0.54.1]"), overview.index("[0.53.0]"))
                for field in ("changes", "schema_changes"):
                    delta = release[field]
                    self.assertIn(f"[0.53.0: +{delta['added']} / −{delta['removed']} / {delta['changed']} changed]({prefix}0.54.1/changes.md)", overview)
            release = versions["0.56.0"]
            self.assertEqual(release["compared_to"], "0.54.1")
            self.assertEqual(release["schema_compared_to"], "0.54.1")
            self.assertEqual(release["describe"]["input_schema_count"], 1013)
            self.assertEqual(release["describe"]["output_schema_count"], 1011)
            self.assertEqual(release["changes"], {"added": 50, "removed": 0, "changed": 69})
            for page, prefix in ((a / "content/_index.md", "solidcraft/"),
                                 (a / "content/solidcraft/_index.md", "")):
                overview = page.read_text()
                self.assertIn(f"[0.56.0]({prefix}0.56.0/_index.md) | 1078 | 1013 / 1011", overview)
                self.assertLess(overview.index("[0.56.0]"), overview.index("[0.54.1]"))
                for field in ("changes", "schema_changes"):
                    delta = release[field]
                    self.assertIn(f"[0.54.1: +{delta['added']} / −{delta['removed']} / {delta['changed']} changed]({prefix}0.56.0/changes.md)", overview)
            release = versions["0.57.0"]
            self.assertEqual(release["compared_to"], "0.56.0")
            self.assertEqual(release["schema_compared_to"], "0.56.0")
            self.assertEqual(release["describe"]["input_schema_count"], 1025)
            self.assertEqual(release["describe"]["output_schema_count"], 1023)
            self.assertEqual(release["changes"]["added"], 12)
            self.assertEqual(release["changes"]["removed"], 0)
            for page, prefix in ((a / "content/_index.md", "solidcraft/"),
                                 (a / "content/solidcraft/_index.md", "")):
                overview = page.read_text()
                self.assertIn(f"[0.57.0]({prefix}0.57.0/_index.md) | 1090 | 1025 / 1023", overview)
                self.assertLess(overview.index("[0.57.0]"), overview.index("[0.56.0]"))
                for field in ("changes", "schema_changes"):
                    delta = release[field]
                    self.assertIn(f"[0.56.0: +{delta['added']} / −{delta['removed']} / {delta['changed']} changed]({prefix}0.57.0/changes.md)", overview)
            release = versions["0.61.0"]
            self.assertEqual(release["compared_to"], "0.57.0")
            self.assertEqual(release["schema_compared_to"], "0.57.0")
            self.assertEqual(release["describe"]["input_schema_count"], 1080)
            self.assertEqual(release["describe"]["output_schema_count"], 1078)
            self.assertEqual(release["changes"]["added"] - release["changes"]["removed"], 54)
            for page, prefix in ((a / "content/_index.md", "solidcraft/"),
                                 (a / "content/solidcraft/_index.md", "")):
                overview = page.read_text()
                self.assertIn(f"[0.61.0]({prefix}0.61.0/_index.md) | 1144 | 1080 / 1078", overview)
                self.assertLess(overview.index("[0.61.0]"), overview.index("[0.57.0]"))
                for field in ("changes", "schema_changes"):
                    delta = release[field]
                    self.assertIn(f"[0.57.0: +{delta['added']} / −{delta['removed']} / {delta['changed']} changed]({prefix}0.61.0/changes.md)", overview)
            mitcad = (a / "content/mitcad/_index.md").read_text()
            newer = next(item for item in index["mitcad"] if item["version"] == "0.77.0")
            self.assertEqual(newer["native_compared_to"], "0.70.0")
            self.assertEqual(newer["source"]["counts"], {"commands":378,"queries":201,"features":132})
            self.assertEqual(newer["source"]["command_schema_count"], 376)
            self.assertEqual(newer["source"]["tool_count"], 10)
            native_diff = json.loads((a / "mitcad/0.77.0/native-changes-from-0.70.0.json").read_text())
            self.assertEqual(set(native_diff), {"commands", "queries", "features", "tools"})
            old_counts = {"commands":345,"queries":177,"features":118,"tools":10}
            new_counts = {"commands":378,"queries":201,"features":132,"tools":10}
            for kind, delta in native_diff.items():
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["removed"]), old_counts[kind])
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["added"]), new_counts[kind])
                self.assertEqual(newer["native_changes"][kind], {key: len(delta[key]) for key in ("added", "removed", "changed")})
            totals = {key: sum(delta[key] for delta in newer["native_changes"].values()) for key in ("added", "removed", "changed")}
            self.assertIn(f"[0.77.0](0.77.0/_index.md) | 378 / 376 | 201 | 132 | 10 | [0.70.0: +{totals['added']} / −{totals['removed']} / {totals['changed']} changed](0.77.0/_index.md)", mitcad)
            self.assertLess(mitcad.index("[0.77.0]"), mitcad.index("[0.70.0]"))
            newest_mitcad = next(item for item in index["mitcad"] if item["version"] == "0.79.0")
            self.assertEqual(newest_mitcad["native_compared_to"], "0.77.0")
            self.assertEqual(newest_mitcad["source"]["counts"], {"commands":389,"queries":214,"features":132})
            self.assertEqual(newest_mitcad["source"]["command_schema_count"], 387)
            self.assertEqual(newest_mitcad["source"]["tool_count"], 11)
            self.assertEqual(len(newest_mitcad["source"]["lookup_gaps"]["queries"]), 5)
            self.assertEqual(len(newest_mitcad["source"]["lookup_gaps"]["features"]), 2)
            native_diff = json.loads((a / "mitcad/0.79.0/native-changes-from-0.77.0.json").read_text())
            self.assertEqual(set(native_diff), {"commands", "queries", "features", "tools"})
            newest_counts = {"commands":389,"queries":214,"features":132,"tools":11}
            for kind, delta in native_diff.items():
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["removed"]), new_counts[kind])
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["added"]), newest_counts[kind])
                self.assertEqual(newest_mitcad["native_changes"][kind], {key: len(delta[key]) for key in ("added", "removed", "changed")})
            totals = {key: sum(delta[key] for delta in newest_mitcad["native_changes"].values()) for key in ("added", "removed", "changed")}
            self.assertIn(f"[0.79.0](0.79.0/_index.md) | 389 / 387 | 214 | 132 | 11 | [0.77.0: +{totals['added']} / −{totals['removed']} / {totals['changed']} changed](0.79.0/_index.md)", mitcad)
            self.assertLess(mitcad.index("[0.79.0]"), mitcad.index("[0.77.0]"))
            latest_mitcad = next(item for item in index["mitcad"] if item["version"] == "0.82.0")
            self.assertEqual(latest_mitcad["native_compared_to"], "0.79.0")
            self.assertEqual(latest_mitcad["source"]["counts"], {"commands":412,"queries":237,"features":147})
            self.assertEqual(latest_mitcad["source"]["command_schema_count"], 410)
            self.assertEqual(latest_mitcad["source"]["tool_count"], 11)
            self.assertEqual(len(latest_mitcad["source"]["lookup_gaps"]["queries"]), 4)
            self.assertEqual(len(latest_mitcad["source"]["lookup_gaps"]["features"]), 3)
            native_diff = json.loads((a / "mitcad/0.82.0/native-changes-from-0.79.0.json").read_text())
            self.assertEqual(set(native_diff), {"commands", "queries", "features", "tools"})
            latest_counts = {"commands":412,"queries":237,"features":147,"tools":11}
            for kind, delta in native_diff.items():
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["removed"]), newest_counts[kind])
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["added"]), latest_counts[kind])
                self.assertEqual(latest_mitcad["native_changes"][kind], {key: len(delta[key]) for key in ("added", "removed", "changed")})
            totals = {key: sum(delta[key] for delta in latest_mitcad["native_changes"].values()) for key in ("added", "removed", "changed")}
            self.assertIn(f"[0.82.0](0.82.0/_index.md) | 412 / 410 | 237 | 147 | 11 | [0.79.0: +{totals['added']} / −{totals['removed']} / {totals['changed']} changed](0.82.0/_index.md)", mitcad)
            self.assertLess(mitcad.index("[0.82.0]"), mitcad.index("[0.79.0]"))
            release_mitcad = next(item for item in index["mitcad"] if item["version"] == "0.83.0")
            self.assertEqual(release_mitcad["native_compared_to"], "0.82.0")
            self.assertEqual(release_mitcad["source"]["counts"], {"commands":412,"queries":239,"features":147})
            self.assertEqual(release_mitcad["source"]["command_schema_count"], 410)
            self.assertEqual(release_mitcad["source"]["tool_count"], 11)
            self.assertEqual(len(release_mitcad["source"]["lookup_gaps"]["queries"]), 4)
            self.assertEqual(len(release_mitcad["source"]["lookup_gaps"]["features"]), 3)
            native_diff = json.loads((a / "mitcad/0.83.0/native-changes-from-0.82.0.json").read_text())
            self.assertEqual(set(native_diff), {"commands", "queries", "features", "tools"})
            release_counts = {"commands":412,"queries":239,"features":147,"tools":11}
            for kind, delta in native_diff.items():
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["removed"]), latest_counts[kind])
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["added"]), release_counts[kind])
                self.assertEqual(release_mitcad["native_changes"][kind], {key: len(delta[key]) for key in ("added", "removed", "changed")})
            self.assertEqual(len(native_diff["queries"]["added"]), 2)
            totals = {key: sum(delta[key] for delta in release_mitcad["native_changes"].values()) for key in ("added", "removed", "changed")}
            self.assertIn(f"[0.83.0](0.83.0/_index.md) | 412 / 410 | 239 | 147 | 11 | [0.82.0: +{totals['added']} / −{totals['removed']} / {totals['changed']} changed](0.83.0/_index.md)", mitcad)
            self.assertLess(mitcad.index("[0.83.0]"), mitcad.index("[0.82.0]"))
            release_mitcad = next(item for item in index["mitcad"] if item["version"] == "0.86.0")
            self.assertEqual(release_mitcad["native_compared_to"], "0.83.0")
            self.assertEqual(release_mitcad["source"]["counts"], {"commands":436,"queries":252,"features":152})
            self.assertEqual(release_mitcad["source"]["command_schema_count"], 434)
            self.assertEqual(release_mitcad["source"]["tool_count"], 11)
            self.assertEqual(len(release_mitcad["source"]["lookup_gaps"]["queries"]), 4)
            self.assertEqual(len(release_mitcad["source"]["lookup_gaps"]["features"]), 3)
            native_diff = json.loads((a / "mitcad/0.86.0/native-changes-from-0.83.0.json").read_text())
            self.assertEqual(set(native_diff), {"commands", "queries", "features", "tools"})
            new_counts = {"commands":436,"queries":252,"features":152,"tools":11}
            for kind, delta in native_diff.items():
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["removed"]), release_counts[kind])
                self.assertEqual(delta["unchanged"] + len(delta["changed"]) + len(delta["added"]), new_counts[kind])
                self.assertEqual(release_mitcad["native_changes"][kind], {key: len(delta[key]) for key in ("added", "removed", "changed")})
            totals = {key: sum(delta[key] for delta in release_mitcad["native_changes"].values()) for key in ("added", "removed", "changed")}
            self.assertIn(f"[0.86.0](0.86.0/_index.md) | 436 / 434 | 252 | 152 | 11 | [0.83.0: +{totals['added']} / −{totals['removed']} / {totals['changed']} changed](0.86.0/_index.md)", mitcad)
            self.assertLess(mitcad.index("[0.86.0]"), mitcad.index("[0.83.0]"))
            self.assertIn("[0.70.0](0.70.0/_index.md) | 345 / 343 | 177 | 118 | 10 | Baseline", mitcad)
            self.assertIn("[0.70.0](mitcad/0.70.0/_index.md)", (a / "content/_index.md").read_text())
            solid = (a / "content/solidcraft/_index.md").read_text()
            for body, native, official in (
                (solid, "solidcraft-cli commands", "https://docs.solidcraft.io/reference/commands.html"),
                (mitcad, "mitcad://reference/commands", "https://github.com/mitcad/Mitcad/blob/main/docs/mcp.md"),
            ):
                self.assertIn("## Where does this information come from?", body)
                self.assertIn(native, body)
                self.assertIn(official, body)
                self.assertIn("may describe a newer release", body)
                self.assertLess(body.index("| Version |"), body.index("## Where does this information come from?"))
            self.assertIn("engine.describe", solid)
            self.assertIn("model_reference", mitcad)
            for backend, version, commit in (
                ("solidcraft", "0.50.0", "eeb366c2ff276987a15c043d63b9072b58274703"),
                ("mitcad", "0.70.0", "806a4210126ab977ba678708dd476496ddbd2968"),
                ("solidcraft", "0.52.0", "4ae1032cb75d15c45d07621107834ada04294aa7"),
                ("mitcad", "0.77.0", "929511303975fca2ebf5e2c23c62d466b876a35a"),
                ("solidcraft", "0.53.0", "3e72c48cab23928618506027d7832d0477d56b56"),
                ("solidcraft", "0.54.1", "c8cf30aafdb524964e11f46a48bc2ccd4009da0f"),
                ("mitcad", "0.79.0", "d32d956e13ca9d1210e384ea6d89c56c5a747bff"),
                ("solidcraft", "0.56.0", "9082bdfef0073346e35d19725976fed1b00f9495"),
                ("mitcad", "0.82.0", "d94338d53541b8646ca81004765d50da76aa769a"),
                ("solidcraft", "0.57.0", "7e2995b7b28dc8bde00ff9159c191839a95634f6"),
                ("mitcad", "0.83.0", "ab8bc64c756322cf4a6231696b8ef215fb8b25b5"),
                ("solidcraft", "0.61.0", "4779e45a4dc7e81bded1b43a708281fc55cd3988"),
                ("mitcad", "0.86.0", "0aac068e57630ff8189792266a720de7d63dc0e8"),
            ):
                catalog = (a / f"content/{backend}/{version}/_index.md").read_text()
                self.assertIn("/tree/" + commit, catalog)
            for backend, version, topic, record in (
                ("solidcraft", "0.50.0", "box-dimensions", "describe/solid.box.json"),
                ("mitcad", "0.70.0", "box-dimensions", "features/box.json"),
                ("solidcraft", "0.52.0", "sketch-to-solid", "describe/solid.extrude.json"),
                ("mitcad", "0.77.0", "sketch-to-solid", "features/extrude.json"),
            ):
                name = f"{version}-{topic}.md"
                overview = (a / f"content/{backend}/_index.md").read_text()
                self.assertIn("## Engineering reference", overview)
                self.assertIn(f"(research/{name})", overview)
                research = a / f"content/{backend}/research/{name}"
                metadata, end = json.JSONDecoder().raw_decode(research.read_text())
                self.assertEqual(metadata["referenceVersion"], version)
                self.assertEqual(metadata["referenceKind"], "research")
                self.assertIn("## Interpretation and limitations", research.read_text()[end:])
                self.assertIn(f"(../../../{backend}/{version}/{record})", research.read_text()[end:])
                self.assertTrue((research.parent / f"../../../{backend}/{version}/{record}").resolve().is_file())
            self.assertEqual(len(list((a / "content/solidcraft/0.50.0/commands").glob("*.md"))), 930)
            self.assertEqual(len(list((a / "content/mitcad/0.70.0/features").glob("*.md"))), 118)
            doc = a / "content/solidcraft/0.50.0/commands/solid.box.md"
            front, end = json.JSONDecoder().raw_decode(doc.read_text())
            self.assertEqual(front["url"], "/solidcraft/0.50.0/commands/solid.box.html")
            self.assertNotIn("referenceBody", front)
            body = doc.read_text()[end:]
            for needle in ("## Input JSON Schema", "## Output JSON Schema", "## Version history", "LengthExpr", "Required here"):
                self.assertIn(needle, body)
            self.assertNotIn("<table", body)
            self.assertNotIn("Derived parameter reference", body)
            for version in ("0.43.0", "0.54.1"):
                base = a / "solidcraft" / version
                catalog = (a / "content/solidcraft" / version / "_index.md").read_text()
                for key in ("solid.hole", "solid.loft"):
                    native = base / "describe" / f"{key}.json"
                    original = ROOT / "reference/solidcraft/versions" / version / "describe" / f"{key}.json"
                    self.assertEqual(native.read_bytes(), original.read_bytes())
                    command = (a / "content/solidcraft" / version / "commands" / f"{key}.md").read_text()
                    self.assertIn("## Derived parameter reference", command)
                    self.assertIn("| Group | Native parameter declaration |", command)
                    self.assertIn("Input — Native null; Output — Native null.", command)
                    self.assertIn("Recorded upstream source", command)
                    self.assertIn(f"| [{key}](commands/{key}.md) | Native null | Native null |", catalog)
                    self.assertIn("Upstream returned null", command)
                    self.assertIn("## Registry metadata", command)
            self.assertTrue((doc.parent / "../../../../solidcraft/0.50.0/describe/solid.box.json").resolve().is_file())
            files = sorted(p.relative_to(a) for p in a.rglob("*") if p.is_file())
            self.assertEqual(files, sorted(p.relative_to(b) for p in b.rglob("*") if p.is_file()))
            for path in files:
                self.assertEqual((a / path).read_bytes(), (b / path).read_bytes())


if __name__ == "__main__":
    unittest.main()
