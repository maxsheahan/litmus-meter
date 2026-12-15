# Cost

Landry (7:02 segment, 5 exchanges): 5 model calls, about 57,500 input tokens in total (recorded `est_tokens_in`) and about
25,000 output tokens (102 KB of JSON answers). At Sonnet 5.5 list prices ($2 in, $10 out per million tokens,
platform.claude.com pricing page, checked 2026-12-15) that is about $0.12 + $0.25 = **about $0.37 per interview**.
The system prompt repeats in every call, so prompt caching would cut most of the input cost; batch halves both.
Not measured: the current meter's per-Short cost, so no like-for-like comparison yet.
