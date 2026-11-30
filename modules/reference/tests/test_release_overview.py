import unittest

from cad_reference.release_overview import release_overview


class ReleaseOverviewTests(unittest.TestCase):
    def test_baseline_unavailable_and_zero_change_are_distinct(self):
        versions = [
            {"version": "1.0", "registry": True},
            {"version": "2.0", "registry": True},
            {"version": "3.0", "registry": True, "compared_to": "2.0",
             "changes": {"added": 0, "removed": 0, "changed": 0}},
        ]
        counts = {v["version"]: [{"name": "solid", "count": 1}] for v in versions}
        body = "\n".join(release_overview("solidcraft", versions, counts))
        self.assertIn("[1.0](1.0/_index.md) | 1 | Not captured | Baseline | Baseline", body)
        self.assertIn("[2.0](2.0/_index.md) | 1 | Not captured | Not compared | Not compared", body)
        self.assertIn("[2.0: +0 / −0 / 0 changed](3.0/changes.md)", body)
        self.assertLess(body.index("[3.0]"), body.index("[1.0]"))

    def test_mitcad_second_release_uses_native_counts(self):
        versions = [
            {"version": "1.0", "native_reference": True, "source": {"command_schema_count": 3}},
            {"version": "2.0", "native_reference": True, "source": {"command_schema_count": 4},
             "native_compared_to": "1.0", "native_changes": {
                 "commands": {"added": 1, "removed": 0, "changed": 2},
                 "queries": {"added": 0, "removed": 1, "changed": 1}}},
        ]
        counts = {v["version"]: [{"name": key, "count": value} for key, value in
                                  (("commands", 5), ("queries", 2), ("features", 1), ("tools", 3))]
                  for v in versions}
        body = "\n".join(release_overview("mitcad", versions, counts, prefix="mitcad/"))
        self.assertIn("[2.0](mitcad/2.0/_index.md) | 5 / 4 | 2 | 1 | 3 | [1.0: +1 / −1 / 3 changed](mitcad/2.0/_index.md)", body)
        self.assertIn("[1.0](mitcad/1.0/_index.md) | 5 / 3 | 2 | 1 | 3 | Baseline", body)
