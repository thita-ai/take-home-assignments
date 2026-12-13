import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import pipeline  # noqa: E402
from pipeline import Pipeline, PipelineError  # noqa: E402

STRETCH = os.environ.get("STRETCH")


class Basics(unittest.TestCase):
    def test_new_application_starts_applied(self):
        p = Pipeline()
        p.add("a1", "Ada")
        self.assertEqual(p.stage_of("a1"), "applied")

    def test_duplicate_rejected(self):
        p = Pipeline()
        p.add("a1", "Ada")
        with self.assertRaises(PipelineError):
            p.add("a1", "Ada")

    def test_move_forward_in_order(self):
        p = Pipeline()
        p.add("a1", "Ada")
        p.move("a1", "screen", 5)
        p.move("a1", "interview", 9)
        self.assertEqual(p.stage_of("a1"), "interview")

    def test_skipping_a_stage_fails(self):
        p = Pipeline()
        p.add("a1", "Ada")
        with self.assertRaises(PipelineError):
            p.move("a1", "offer", 3)

    def test_counts(self):
        p = Pipeline()
        p.add("a1", "Ada")
        p.add("a2", "Bo")
        p.move("a2", "screen", 2)
        self.assertEqual(p.counts()["applied"], 1)
        self.assertEqual(p.counts()["screen"], 1)


class Stretch(unittest.TestCase):
    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_reject_from_any_stage_and_terminal(self):
        p = Pipeline()
        p.add("a1", "Ada")
        p.move("a1", "screen", 2)
        p.reject("a1", "no fit", 3)
        self.assertEqual(p.stage_of("a1"), "rejected")
        with self.assertRaises(PipelineError):
            p.move("a1", "interview", 4)

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_undo_last_move_restores_history(self):
        p = Pipeline()
        p.add("a1", "Ada")
        p.move("a1", "screen", 2)
        p.undo("a1")
        self.assertEqual(p.stage_of("a1"), "applied")
        self.assertEqual(len(p.apps["a1"]["history"]), 1)

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_interview_requires_feedback_before_offer(self):
        p = Pipeline()
        p.add("a1", "Ada")
        p.move("a1", "screen", 1)
        p.move("a1", "interview", 2)
        with self.assertRaises(PipelineError):
            p.move("a1", "offer", 3)
        p.add_feedback("a1", "strong yes")
        p.move("a1", "offer", 4)
        self.assertEqual(p.stage_of("a1"), "offer")


if __name__ == "__main__":
    unittest.main()
