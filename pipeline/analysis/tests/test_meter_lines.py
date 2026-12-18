import copy, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from litmus_analysis import dashboard

PENDING = {"exchange": "E1", "ph": {"pending": True}, "emphasis": {"pending": True}, "appeal": {"pending": True},
           "fallacy": {"label": "PENDING", "null": True}, "answer": {"label": "PENDING", "final": False, "state": "pending"}, "evidence": {"label": "PENDING", "null": True}}
ANALYSIS = {"exchange": "E1", "ph": {"display": 8.0, "band": "Mixed Signals", "unit": "E1.a2"}, "emphasis": {"pos": 0.62, "direction": "overplay", "target": "x", "basis": "observable_language"},
            "appeal": {"label": "NONE IDENTIFIED", "lit": []}, "fallacy": {"label": "NO ARGUMENT YET", "null": True},
            "answer": {"label": "REJECTED THE PREMISE", "final": True, "state": "challenged_premise"}, "evidence": {"label": "NONE OFFERED", "null": True}}


def dash():
    words = [{"i": i, "w": w, "t0": 1.0 + i * 0.5, "t1": 1.4 + i * 0.5} for i, w in enumerate("stop quoting fake news please".split())]
    return {"modes": [{"mode": "interviewer", "t0": 0.0}, {"mode": "guest", "t0": 1.0}],
            "pages": [{"role": "guest", "t0": 1.0, "t1": 4.0, "words": words}],
            "timeline": [{"t": 0.0, "src": 0.0, "guest": None}, {"t": 1.0, "src": 1.0, "guest": copy.deepcopy(PENDING)}, {"t": 3.0, "src": 3.0, "guest": copy.deepcopy(ANALYSIS)}],
            "highlights": [{"w0": 2, "w1": 3, "kind": "overplay", "at": 3.0, "label": None}], "tally": []}


def meter(call="downplaying", chips=None):
    return {"lines": [{"text": "Stop quoting fake news.", "at": 1.0, "until": 3.0, "call": call, "heat": 3.7, "chips": chips or [],
                       "marks": [{"words": "fake news", "at0": 2.0, "at1": 3.0}]}]}


class MeterLines(unittest.TestCase):
    def test_panel_underline_and_counter_follow_the_meter(self):
        out = dashboard.apply_meter_lines(dash(), meter())
        g = [e["guest"] for e in out["timeline"] if (e["guest"] or {}).get("ph", {}).get("unit")][-1]
        self.assertEqual(g["emphasis"]["direction"], "downplay")
        self.assertEqual(g["answer"]["label"], "ANSWERED")           # the analysis said REJECTED THE PREMISE (DUCKED); the meter has no duck
        kinds = [h["kind"] for h in out["highlights"]]
        self.assertEqual(kinds, ["downplay"])
        self.assertEqual((out["highlights"][0]["w0"], out["highlights"][0]["w1"]), (2, 3))
        self.assertEqual(out["tally"][-1]["down"], 1)
        self.assertEqual(out["tally"][-1]["up"], 0)

    def test_a_duck_chip_is_the_only_thing_that_ducks(self):
        out = dashboard.apply_meter_lines(dash(), meter(chips=[{"kind": "duck", "label": "Ducked the question"}]))
        g = [e["guest"] for e in out["timeline"] if (e["guest"] or {}).get("ph", {}).get("unit")][-1]
        self.assertEqual(g["answer"]["label"], "DEFLECTED")
        self.assertEqual(out["tally"][-1]["ducked"], 1)

    def test_a_ducked_straight_line_counts_as_ducked_only(self):
        out = dashboard.apply_meter_lines(dash(), meter(call="straight", chips=[{"kind": "duck", "label": "Ducked the question"}]))
        last = out["tally"][-1]
        self.assertEqual((last["ducked"], last["straight"], last["down"]), (1, 0, 0))

    def test_a_ducked_played_down_line_counts_in_both(self):
        out = dashboard.apply_meter_lines(dash(), meter(chips=[{"kind": "duck", "label": "Ducked the question"}]))
        last = out["tally"][-1]
        self.assertEqual((last["ducked"], last["down"], last["straight"]), (1, 1, 0))

    def test_no_reading_before_the_first_line_closes(self):
        out = dashboard.apply_meter_lines(dash(), meter())
        early = [e for e in out["timeline"] if e["t"] < 3.0 and e["guest"]]
        self.assertTrue(all((e["guest"].get("ph") or {}).get("pending") for e in early))

    def test_offset_moves_the_counter(self):
        out = dashboard.apply_meter_lines(dash(), meter(), offset=-0.5)
        self.assertEqual(out["tally"][-1]["t"], 2.5)


if __name__ == "__main__":
    unittest.main()
