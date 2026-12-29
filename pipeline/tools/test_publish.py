#!/usr/bin/env python3
"""Tests for the unlisted-then-public-at-6-PM rule (Max, 2026-12-09). Run: python3 pipeline/tools/test_publish.py"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from publish_due import due_ids, pacific_date, public_status  # noqa: E402
from upload_youtube import upload_privacy, upload_tags  # noqa: E402


def video(vid, privacy, published, tags=("litmus-auto",)):
    return {"id": vid, "snippet": {"tags": list(tags), "publishedAt": published}, "status": {"privacyStatus": privacy}}


class UploadPrivacy(unittest.TestCase):
    def test_default_is_private(self):
        self.assertEqual(upload_privacy({}), "private")

    def test_unlisted_allowed(self):
        self.assertEqual(upload_privacy({"LITMUS_UPLOAD_PRIVACY": " Unlisted "}), "unlisted")

    def test_public_only_for_a_clean_deep_dive(self):
        # Max 2026-12-29 reversed "never public" for the Daily Deep Dive only; every other package is still refused.
        from upload_youtube import public_problems
        self.assertTrue(public_problems({"title": "Kennedy vs. Lutnick", "rubric": "headlines", "story": "s", "alarms": []}, {}))


class DueIds(unittest.TestCase):
    def test_pacific_date_crosses_midnight_utc(self):
        # 2026-12-10 03:00 UTC is 2026-12-09 19:00 Pacific.
        self.assertEqual(pacific_date("2026-12-10T03:00:00Z"), "2026-12-09")

    def test_only_unlisted_auto_tagged_from_today(self):
        vids = [
            video("today_unlisted", "unlisted", "2026-12-09T10:20:00Z"),
            video("today_private", "private", "2026-12-09T18:00:00Z"),       # waiting on Max's review
            video("yesterday_unlisted", "unlisted", "2026-12-08T20:00:00Z"),
            video("already_public", "public", "2026-12-09T11:00:00Z"),
            video("not_ours", "unlisted", "2026-12-09T11:00:00Z", tags=("other",)),
        ]
        self.assertEqual(due_ids(vids, "2026-12-09"), ["today_unlisted"])

    def test_ids_limit_the_run(self):
        vids = [video("slot1", "unlisted", "2026-12-09T10:20:00Z"), video("slot2", "unlisted", "2026-12-09T11:20:00Z"),
                video("old", "unlisted", "2026-12-01T11:20:00Z")]
        self.assertEqual(due_ids(vids, "2026-12-09", {"slot1", "old"}), ["slot1"])

    def test_held_video_skipped_by_the_sweep(self):
        vids = [video("daily", "unlisted", "2026-12-09T10:20:00Z"),
                video("held", "unlisted", "2026-12-09T11:20:00Z", tags=("litmus-auto", "litmus-hold"))]
        self.assertEqual(due_ids(vids, "2026-12-09"), ["daily"])
        self.assertEqual(due_ids(vids, "2026-12-09", {"daily"}), ["daily"])

    def test_held_video_published_only_when_named(self):
        vids = [video("held", "unlisted", "2026-12-09T11:20:00Z", tags=("litmus-auto", "litmus-hold"))]
        self.assertEqual(due_ids(vids, "2026-12-09", {"held"}), ["held"])

    def test_upload_tags_hold(self):
        self.assertEqual(upload_tags(["x", "litmus-auto"], {}), ["x", "litmus-auto"])
        self.assertEqual(upload_tags(["x"], {"LITMUS_UPLOAD_HOLD": "1"}), ["x", "litmus-auto", "litmus-hold"])
        self.assertEqual(upload_tags(["litmus-hold"], {}), ["litmus-auto"])

    def test_public_status_keeps_other_fields(self):
        body = public_status({"privacyStatus": "unlisted", "embeddable": True, "containsSyntheticMedia": True,
                              "uploadStatus": "processed"})
        self.assertEqual(body, {"privacyStatus": "public", "embeddable": True, "containsSyntheticMedia": True,
                                "selfDeclaredMadeForKids": False})


if __name__ == "__main__":
    unittest.main()
