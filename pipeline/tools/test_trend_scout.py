import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trend_scout as ts

GT = """<rss><channel><title>Daily Search Trends</title>
<item><title>al-ittihad vs al-shabab</title><ht:approx_traffic>500+</ht:approx_traffic>
<ht:news_item><ht:news_item_title>Preview: Al Ittihad vs Al Shabab</ht:news_item_title><ht:news_item_url>https://x.co/a</ht:news_item_url><ht:news_item_source>Sports Mole</ht:news_item_source></ht:news_item></item>
<item><title>trump accounts</title><ht:approx_traffic>5,000+</ht:approx_traffic>
<ht:news_item><ht:news_item_title>What to know about Trump Accounts &amp; their $1,000 gift</ht:news_item_title><ht:news_item_url>https://www.cbsnews.com/a</ht:news_item_url><ht:news_item_source>CBS News</ht:news_item_source></ht:news_item></item>
<item><title>frankie valli</title><ht:approx_traffic>20K+</ht:approx_traffic>
<ht:news_item><ht:news_item_title>Frankie Valli tour dates</ht:news_item_title><ht:news_item_url>https://e.com</ht:news_item_url><ht:news_item_source>E!</ht:news_item_source></ht:news_item></item>
</channel></rss>"""

T24 = ('<h3 class=title data-timestamp=1>now</h3><ol class=trend-card__list>'
       '<li><span class=trend-name><a href="#" class=trend-link>Ben Sasse</a><span class=tweet-count data-count=""></span></span></li>'
       '<li><span class=trend-name><a href="#" class=trend-link>Good Monday</a><span class=tweet-count data-count=38984>39K</span></span></li>'
       '</ol><h3 class=title>an hour ago</h3><ol class=trend-card__list>'
       '<li><span class=trend-name><a href="#" class=trend-link>Old Trend</a><span class=tweet-count data-count=5>5</span></span></li></ol>')

GN = """<rss><channel>
<item><title>Trump gloats over Ben Sasse - Raw Story</title><source url="https://www.rawstory.com">Raw Story</source></item>
<item><title>Sasse reacts - New York Post</title><source url="https://nypost.com">New York Post</source></item>
<item><title>Sasse story - The Washington Post</title><source url="https://www.washingtonpost.com">The Washington Post</source></item>
<item><title>Sasse again - The New Republic</title><source url="https://newrepublic.com">The New Republic</source></item>
</channel></rss>"""

LEANS = {"rawstory": "left", "newyorkpost": "right", "washingtonpost": "center-left", "newrepublic": "left", "thehill": "center"}


def test_parse_google_trends_reads_topics_traffic_and_headlines():
    rows = ts.parse_google_trends(GT)
    assert [r["topic"] for r in rows] == ["al-ittihad vs al-shabab", "trump accounts", "frankie valli"]
    assert rows[1]["traffic"] == 5000 and rows[2]["traffic"] == 20000
    assert rows[1]["headlines"][0] == {"title": "What to know about Trump Accounts & their $1,000 gift", "source": "CBS News",
                                       "url": "https://www.cbsnews.com/a"}


def test_trends24_reads_only_the_newest_hour():
    rows = ts.parse_trends24(T24)
    assert [r["topic"] for r in rows] == ["Ben Sasse", "Good Monday"]
    assert rows[1]["tweets"] == 38984 and rows[0]["tweets"] == 0


def test_gnews_strips_outlet_suffix():
    rows = ts.parse_gnews(GN)
    assert rows[0] == {"title": "Trump gloats over Ben Sasse", "source": "Raw Story", "url": "https://www.rawstory.com"}


def test_wheelhouse_keeps_politics_and_drops_sports_and_shows():
    rows = ts.parse_google_trends(GT)
    assert ts.political_hits(rows[0]) == []            # a match ("vs") never counts, even with a "president" headline
    assert "trump" in ts.political_hits(rows[1])
    assert ts.political_hits(rows[2]) == []
    bare = {"topic": "Ben Sasse", "headlines": [{"title": "Trump gloats over GOP senators"}, {"title": "Senate tributes"}]}
    assert ts.political_hits(bare)                    # two political headlines carry a bare name
    one = {"topic": "Ben Sasse", "headlines": [{"title": "Trump gloats"}, {"title": "A memoir"}]}
    assert ts.political_hits(one) == []               # one headline is not enough


def test_merge_keeps_every_platform():
    rows = ts.merge_trends([{"topic": "Ben Sasse", "headlines": [], "from": ["x"], "tweets": 10}],
                           [{"topic": "#bensasse", "headlines": [], "from": ["tiktok_cc"]}])
    assert len(rows) == 1 and rows[0]["from"] == ["tiktok_cc", "x"]


def test_lean_split_counts_outlets_per_side_and_flags_uneven():
    s = ts.lean_split(ts.parse_gnews(GN), LEANS)
    assert (s["left"], s["right"], s["uneven"]) == (3, 1, True)
    even = ts.lean_split([{"source": "Raw Story"}, {"source": "New York Post"}, {"source": "The Hill"}], LEANS)
    assert even["uneven"] is False


COV = {"topic": "Trump Ben Sasse", "reports_24h": 11, "lean": {"left": 3, "right": 1}, "tiktok_videos_max": 365}
PICK = {"topic": "Trump Ben Sasse", "people": ["Donald Trump", "Ben Sasse"], "why_wheelhouse": "x",
        "heat_line": "graveyard", "heat_source_url": "https://www.rawstory.com/a", "reports_24h": 11, "lean_left": 3,
        "lean_right": 1, "tiktok_videos": 365, "underserved": "365 TikToks", "hook": "Trump gloats over Ben Sasse's 'graveyard'"}
NOON = dt.datetime(2026, 12, 21, 12, 0, tzinfo=ts.PT)


def test_gate_passes_a_clean_pick():
    assert ts.gate(PICK, COV, t=NOON) == []


def test_gate_quiet_hours():
    assert any("quiet hours" in p for p in ts.gate(PICK, COV, t=NOON.replace(hour=6, minute=59)))
    assert ts.gate(PICK, COV, t=NOON.replace(hour=21, minute=59)) == []
    assert any("quiet hours" in p for p in ts.gate(PICK, COV, t=NOON.replace(hour=22)))


def test_gate_refuses_a_build_in_picks_week_and_any_post():
    assert any("picks only" in p for p in ts.gate(dict(PICK, build=True), COV, t=NOON, mode="picks"))
    assert ts.gate(dict(PICK, build=True), COV, t=NOON, mode="build") == []
    assert any("posts or uploads" in p for p in ts.gate(dict(PICK, post=True), COV, t=NOON, mode="build"))


def test_gate_numbers_are_copied_not_typed():
    probs = ts.gate(dict(PICK, reports_24h=30), COV, t=NOON)
    assert any("reports_24h is 30 but the coverage file measured 11" in p for p in probs)


def test_gate_hook_names_people_and_is_not_vague():
    assert any("name at least one" in p for p in ts.gate(dict(PICK, hook="A senator's graveyard"), COV, t=NOON))
    assert any("vague pronoun" in p for p in ts.gate(dict(PICK, hook="His graveyard: Trump on Sasse"), COV, t=NOON))
    assert any("full names" in p for p in ts.gate(dict(PICK, people=["Trump"]), COV, t=NOON))


def test_gate_needs_coverage_tiktok_and_enough_reports():
    assert any("no coverage file" in p for p in ts.gate(PICK, None, t=NOON))
    assert any("not measured" in p for p in ts.gate(PICK, dict(COV, tiktok_videos_max=None), t=NOON))
    assert any("not enough coverage" in p for p in ts.gate(dict(PICK, reports_24h=3), dict(COV, reports_24h=3), t=NOON))


def test_gate_dedupes_the_last_day():
    probs = ts.gate(PICK, COV, ["trend pick: Trump Ben Sasse (2026-12-21 10:05 PT)"], t=NOON)
    assert any("already sent" in p for p in probs)


# 12-21 7:11 PM PT: the Red Cross / Trump library story came back under a new title and the title-only check missed it.
RED_CROSS_206 = {"title": "trend pick: Trump library Red Cross headquarters (2026-12-21 17:13 PT)",
                 "body": 'Trend pick\n\n```json\n{"topic": "Trump library Red Cross headquarters", "people": ["Donald Trump", '
                         '"Eric Trump", "Cliff Holtz"], "heat_source_url": "https://www.mediaite.com/politics/trump/red-cross/"}\n```'}
SASSE_198 = {"title": "trend pick: Trump graveyard Sasse (2026-12-21 10:10 PT)",
             "body": '```json\n{"topic": "Trump graveyard Sasse", "people": ["Donald Trump", "Ben Sasse"], '
                     '"heat_source_url": "https://www.rawstory.com/sasse/"}\n```'}
RETITLED = dict(PICK, topic="Red Cross building sold to Trump presidential library", people=["Donald Trump", "Cliff Holtz"],
                heat_source_url="https://www.washingtonpost.com/politics/red-cross-trump-library/")


def test_same_story_under_a_new_title_is_a_repeat():
    assert ts.same_story(RETITLED, RED_CROSS_206)
    probs = ts.gate(RETITLED, dict(COV, topic=RETITLED["topic"]), [SASSE_198, RED_CROSS_206], t=NOON)
    assert any("already sent" in p and "Red Cross" in p for p in probs)


def test_a_different_story_about_the_same_person_is_not_a_repeat():
    boebert = dict(PICK, topic="Trump pardons Tina Peters", people=["Donald Trump", "Tina Peters"],
                   heat_source_url="https://www.foxnews.com/politics/peters")
    assert ts.same_story(boebert, RED_CROSS_206) == ""
    assert ts.same_story(boebert, SASSE_198) == ""
    assert ts.gate(boebert, dict(COV, topic=boebert["topic"]), [RED_CROSS_206, SASSE_198], t=NOON) == []


def test_same_link_is_a_repeat_and_bare_titles_still_work():
    assert ts.same_story(dict(RETITLED, topic="GSA sale"), dict(RED_CROSS_206, body=RED_CROSS_206["body"].replace(
        "https://www.mediaite.com/politics/trump/red-cross/", RETITLED["heat_source_url"]))) == "same source link"
    assert ts.same_story(RETITLED, "trend pick: Trump library Red Cross headquarters (2026-12-21 17:13 PT)")
