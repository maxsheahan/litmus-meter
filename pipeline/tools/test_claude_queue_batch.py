"""claude-queue.py --batch (Massie lesson 9: batch per run, not one subagent per call). Run: python3 -m pytest pipeline/tools/test_claude_queue_batch.py"""
import importlib.util, json, os, tempfile
spec = importlib.util.spec_from_file_location("cq", os.path.join(os.path.dirname(os.path.abspath(__file__)), "claude-queue.py"))
cq = importlib.util.module_from_spec(spec); spec.loader.exec_module(cq)


def q_with(n):
    d = tempfile.mkdtemp()
    ids = [cq.enqueue(d, {"model": "opus", "system": "s", "schema": {"required": ["score"]}, "user": f"line {i}"}) for i in range(n)]
    return d, ids


def test_one_bundle_holds_every_pending_request_and_claims_them():
    d, ids = q_with(5)
    out = os.path.join(d, "b.json")
    assert cq.bundle(d, out) == 5
    b = json.load(open(out))["requests"]
    assert sorted(r["id"] for r in b) == sorted(ids) and b[0]["user"].startswith("line")
    assert os.listdir(os.path.join(d, "pending")) == [] and cq.bundle(d, os.path.join(d, "b2.json")) == 0


def test_answers_are_split_per_request_and_checked_for_required_keys():
    d, ids = q_with(2)
    cq.bundle(d, os.path.join(d, "b.json"))
    w, bad = cq.answer(d, {ids[0]: {"score": 2.0}, ids[1]: {"nope": 1}, "ghost": {"score": 1}})
    assert w == 1 and len(bad) == 2
    assert json.load(open(os.path.join(d, "done", ids[0] + ".json")))["score"] == 2.0
    assert not os.path.exists(os.path.join(d, "done", ids[1] + ".json"))
