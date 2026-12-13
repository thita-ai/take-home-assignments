"""Service-bay scheduler (practice task, not Tesla's assignment).

Input is CSV text with the header: job_id,start,end
- start and end are integer minutes since the start of the shift; a job occupies a bay from start up to, but not
  including, end (half-open), so a job ending at 60 and one starting at 60 can share a bay.
Goal: assign every job to a bay so that no two jobs in one bay overlap, using as few bays as possible.
"""
import csv
import io


def schedule(csv_text):
    """Return {"bays": int, "assignment": {job_id: bay_number}} with bays numbered from 0.

    Baseline: assumes every row is well formed and rows arrive sorted by start time. It scans
    the open bays linearly for each job.
    """
    free_at = []  # free_at[i] = minute at which bay i becomes free
    assignment = {}
    for row in csv.DictReader(io.StringIO(csv_text)):
        start, end = int(row["start"]), int(row["end"])
        for i, t in enumerate(free_at):
            if t <= start:
                free_at[i] = end
                assignment[row["job_id"]] = i
                break
        else:
            free_at.append(end)
            assignment[row["job_id"]] = len(free_at) - 1
    return {"bays": len(free_at), "assignment": assignment}
