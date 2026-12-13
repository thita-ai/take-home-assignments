import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bays import schedule  # noqa: E402

CLEAN = "job_id,start,end\na,0,60\nb,30,90\nc,60,120\n"


class Baseline(unittest.TestCase):
    def test_overlap_needs_two_bays(self):
        self.assertEqual(schedule(CLEAN)["bays"], 2)

    def test_touching_jobs_share_a_bay(self):
        r = schedule(CLEAN)["assignment"]
        self.assertEqual(r["a"], r["c"])
        self.assertNotEqual(r["a"], r["b"])

    def test_every_job_is_assigned(self):
        self.assertEqual(sorted(schedule(CLEAN)["assignment"]), ["a", "b", "c"])


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_unsorted_rows(self):
        text = "job_id,start,end\nc,60,120\na,0,60\nb,30,90\n"
        self.assertEqual(schedule(text)["bays"], 2)

    def test_bad_rows_are_skipped_and_counted(self):
        text = "job_id,start,end\na,0,60\nb,xx,90\nc,,30\nd,50,40\ne,60,120\n"
        r = schedule(text)
        self.assertEqual(sorted(r["assignment"]), ["a", "e"])
        self.assertEqual(r["skipped"], 3)

    def test_no_bay_ever_double_booked(self):
        lines = ["job_id,start,end"] + [f"j{i},{i % 50},{i % 50 + 30}" for i in range(500)]
        r = schedule("\n".join(lines) + "\n")
        by_bay = {}
        for jid, b in r["assignment"].items():
            i = int(jid[1:])
            by_bay.setdefault(b, []).append((i % 50, i % 50 + 30))
        for jobs in by_bay.values():
            jobs.sort()
            for (s0, e0), (s1, e1) in zip(jobs, jobs[1:]):
                self.assertLessEqual(e0, s1)

    def test_large_input_is_not_quadratic(self):
        # Work is measured in executed lines of the starter code, not seconds, so it is the same on any machine.
        here = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        n, limit = [0], 400000

        class Over(Exception):
            pass

        def tracer(frame, event, arg):
            if not os.path.abspath(frame.f_code.co_filename).startswith(here):
                return None

            def local(frame, event, arg):
                if event == "line":
                    n[0] += 1
                    if n[0] > limit:
                        raise Over()
                return local
            return local

        lines = ["job_id,start,end"] + [f"j{i},{i},{i + 100000}" for i in range(3000)]
        sys.settrace(tracer)
        try:
            r = schedule("\n".join(lines) + "\n")
        except Over:
            self.fail("more than 400,000 lines executed for 3,000 jobs: still scanning every open bay per job")
        finally:
            sys.settrace(None)
        self.assertEqual(r["bays"], 3000)


if __name__ == "__main__":
    unittest.main()
