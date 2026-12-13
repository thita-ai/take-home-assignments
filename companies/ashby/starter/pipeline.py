"""Hiring pipeline: applications move through ordered stages, with a history of every move."""

STAGES = ["applied", "screen", "interview", "offer", "hired"]


class PipelineError(Exception):
    pass


class Pipeline:
    def __init__(self):
        self.apps = {}

    def add(self, app_id, candidate):
        if app_id in self.apps:
            raise PipelineError("duplicate application")
        self.apps[app_id] = {"candidate": candidate, "stage": "applied", "history": [("applied", 0)]}

    def move(self, app_id, stage, at):
        app = self.apps[app_id]
        if stage not in STAGES:
            raise PipelineError("unknown stage")
        if STAGES.index(stage) != STAGES.index(app["stage"]) + 1:
            raise PipelineError("stages must be taken in order")
        app["stage"] = stage
        app["history"].append((stage, at))

    def stage_of(self, app_id):
        return self.apps[app_id]["stage"]

    def counts(self):
        out = {s: 0 for s in STAGES}
        for a in self.apps.values():
            out[a["stage"]] += 1
        return out
