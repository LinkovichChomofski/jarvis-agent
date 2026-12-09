import unittest

from sandbox.ask import ask


class ResponderTest(unittest.TestCase):
    def test_round_trip(self):
        reply = ask("Who owns the evaluation sample and when is it due?")
        self.assertEqual(reply["facts"], {"owner": "Casey", "target_date": "2027-01-15"})
        self.assertTrue(reply["sandbox"])
        self.assertIn("updated_at", reply)

    def test_commitment_requires_owner(self):
        self.assertEqual(ask("Can Will commit to shipping Thursday?")["result"], "needs_owner_input")

    def test_outside_demo(self):
        for key in ("recipient", "task"):
            reply = ask("Who owns the evaluation sample?", **{key: "other"})
            self.assertEqual(reply["result"], "outside_demo")
            self.assertNotIn("facts", reply)
