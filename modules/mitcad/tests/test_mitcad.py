import unittest

from cad_reference_mitcad.capture import validate_names, reference_pages


class MitcadCaptureTests(unittest.TestCase):
    def test_vocabulary_validation(self):
        self.assertEqual(validate_names(["b", "a"]), ["a", "b"])
        for bad in ([], ["a","a"], ["../a"], [None]):
            with self.assertRaises(ValueError):
                validate_names(bad)

    def test_pagination_keeps_native_pages(self):
        class Fake:
            def reference(self, args):
                return {"text":"second","truncated":False} if args.get("offset") else {"text":"first","truncated":True,"next_offset":5}
        pages = reference_pages(Fake(), {"command":"a"})
        self.assertEqual([x["text"] for x in pages], ["first","second"])

    def test_nonadvancing_pagination(self):
        class Fake:
            def reference(self, args):
                return {"truncated":True,"next_offset":0}
        with self.assertRaises(ValueError):
            reference_pages(Fake(), {})
