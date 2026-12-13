import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bookings import booked_minutes, conflicts, parse, peak_occupancy

STRETCH = os.environ.get("STRETCH")


class Baseline(unittest.TestCase):
    def test_parse_valid_line(self):
        self.assertEqual(parse("atlas 09:00 10:30 priya"),
                         {"room": "atlas", "start": 540, "end": 630, "owner": "priya"})

    def test_parse_rejects_garbage_and_backwards_times(self):
        for bad in ["", "atlas 09:00", "atlas 25:00 26:00 x", "atlas 10:00 09:00 x", "atlas 09:00 09:00 x"]:
            self.assertIsNone(parse(bad), bad)

    def test_booked_minutes_without_overlaps(self):
        lines = ["atlas 09:00 10:00 a", "atlas 11:00 11:30 b", "nile 09:00 09:45 c"]
        self.assertEqual(booked_minutes(lines), {"atlas": 90, "nile": 45})

    def test_malformed_lines_are_skipped(self):
        self.assertEqual(booked_minutes(["junk", "atlas 09:00 10:00 a", ""]), {"atlas": 60})


@unittest.skipUnless(STRETCH, "needs your work: STRETCH=1 make test")
class Requirements(unittest.TestCase):
    def test_back_to_back_is_not_a_conflict(self):
        self.assertEqual(conflicts(["atlas 09:00 10:00 a", "atlas 10:00 11:00 b"]), [])

    def test_overlap_in_same_room_is_reported_by_input_position(self):
        lines = ["atlas 09:00 10:30 a", "nile 09:00 10:00 b", "atlas 10:00 11:00 c"]
        self.assertEqual(conflicts(lines), [("atlas", 0, 2)])

    def test_same_time_different_rooms_is_fine(self):
        self.assertEqual(conflicts(["atlas 09:00 10:00 a", "nile 09:00 10:00 b"]), [])

    def test_conflicts_handle_unsorted_input_and_junk(self):
        lines = ["atlas 10:00 11:00 c", "garbage", "atlas 09:30 10:30 a"]
        self.assertEqual(conflicts(lines), [("atlas", 0, 2)])

    def test_booked_minutes_counts_each_minute_once(self):
        lines = ["atlas 09:00 10:00 a", "atlas 09:30 10:30 b", "atlas 10:15 10:45 c"]
        self.assertEqual(booked_minutes(lines), {"atlas": 105})

    def test_peak_occupancy(self):
        lines = ["atlas 09:00 10:00 a", "nile 09:30 10:30 b", "zed 09:45 10:15 c", "atlas 12:00 13:00 d"]
        self.assertEqual(peak_occupancy(lines), (3, [(585, 600)]))

    def test_peak_occupancy_end_before_start_at_same_minute(self):
        lines = ["atlas 09:00 10:00 a", "nile 10:00 11:00 b"]
        self.assertEqual(peak_occupancy(lines), (1, [(540, 660)]))

    def test_peak_occupancy_empty(self):
        self.assertEqual(peak_occupancy([]), (0, []))


@unittest.skipUnless(STRETCH, "needs your work: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_free_slots(self):
        from bookings import free_slots
        lines = ["atlas 09:00 10:00 a", "atlas 12:00 13:00 b"]
        self.assertEqual(free_slots(lines, "atlas", "08:00", "14:00"),
                         [(480, 540), (600, 720), (780, 840)])

    def test_first_free_slot_of_given_length(self):
        from bookings import first_free
        lines = ["atlas 08:00 09:00 a", "atlas 09:20 12:00 b"]
        self.assertEqual(first_free(lines, "atlas", 30, "08:00", "18:00"), 720)
        self.assertEqual(first_free(lines, "atlas", 20, "08:00", "18:00"), 540)


if __name__ == "__main__":
    unittest.main()
