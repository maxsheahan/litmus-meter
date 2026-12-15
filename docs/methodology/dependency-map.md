# Who reads `heat` today (must keep working)

- Shorts templates: template-meter*.html, template-dial*.html, render.mjs/render19/render23 (ticks).
- Pipeline tools: build_spec.py, compile_spec.py, check_short.py, focus_end.py, pick_focus.py, friendly_end.py, page_match.py,
  spec_diff.py, story_data.py, story_video.mjs, dom_timeline.mjs, thumb_card.mjs, and their tests.
- Cards: pipeline/cards/focus-end.html, story-deepdive.html, thumb-template.html.
- litmus-private: answer-from-short-spec.mjs reads Short specs.
- Run folders (historical, frozen).
None of these were changed. New code reads old specs through `ph.from_legacy_heat`.
