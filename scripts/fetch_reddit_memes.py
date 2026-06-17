#!/usr/bin/env python3
"""
Fetch and rank recent Reddit posts that may contain World Cup memes.

This script uses only Python standard library. It does not require API keys,
but Reddit may rate-limit or block unauthenticated requests in some environments.
Use the output as one signal alongside web search and platform-native browsing.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Iterable

DEFAULT_SUBREDDITS = [
    "soccer",
    "footballmemes",
    "worldcup",
    "football",
]

MEME_KEYWORDS = [
    "meme", "memes", "funny", "joke", "banter", "reaction", "shitpost",
    "world cup", "worldcup", "fifa", "2026", "var", "penalty", "goal",
]

@dataclass
class MemeCandidate:
    title: str
    subreddit: str
    url: str
    permalink: str
    created_utc: float
    score: int
    comments: int
    upvote_ratio: float | None
    author: str | None
    meme_score: float
    age_hours: float
    matched_keywords: list[str]


def reddit_get(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "worldcup-meme-radar/1.0 by skill-user",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def iter_posts(subreddit: str, listing: str = "hot", limit: int = 25) -> Iterable[dict]:
    url = f"https://www.reddit.com/r/{urllib.parse.quote(subreddit)}/{listing}.json?limit={limit}"
    data = reddit_get(url)
    for child in data.get("data", {}).get("children", []):
        post = child.get("data", {})
        if post:
            yield post


def keyword_matches(title: str, selftext: str = "") -> list[str]:
    haystack = f"{title} {selftext}".lower()
    return [kw for kw in MEME_KEYWORDS if kw in haystack]


def score_post(post: dict, matches: list[str]) -> tuple[float, float]:
    now = time.time()
    created = float(post.get("created_utc") or now)
    age_hours = max((now - created) / 3600, 0.1)

    reddit_score = max(int(post.get("score") or 0), 0)
    comments = max(int(post.get("num_comments") or 0), 0)
    engagement = math.log1p(reddit_score) * 35 + math.log1p(comments) * 18
    velocity = engagement / (age_hours ** 0.55)
    keyword_bonus = min(len(matches), 6) * 8

    if age_hours <= 6:
        freshness = 30
    elif age_hours <= 24:
        freshness = 22
    elif age_hours <= 48:
        freshness = 14
    elif age_hours <= 72:
        freshness = 8
    else:
        freshness = 2

    meme_score = engagement * 0.45 + velocity * 0.30 + freshness + keyword_bonus
    return round(meme_score, 2), round(age_hours, 2)


def collect(subreddits: list[str], query: str, limit_per_subreddit: int) -> list[MemeCandidate]:
    out: list[MemeCandidate] = []
    query_l = query.lower().strip()

    for sub in subreddits:
        try:
            posts = list(iter_posts(sub, "hot", limit_per_subreddit))
        except Exception as exc:  # noqa: BLE001
            print(f"Warning: failed to fetch r/{sub}: {exc}", file=sys.stderr)
            continue

        for post in posts:
            title = post.get("title") or ""
            selftext = post.get("selftext") or ""
            matches = keyword_matches(title, selftext)

            if query_l and query_l not in f"{title} {selftext}".lower() and not matches:
                continue
            if not matches and "world" not in title.lower() and "cup" not in title.lower():
                continue

            meme_score, age_hours = score_post(post, matches)
            permalink = "https://www.reddit.com" + (post.get("permalink") or "")
            out.append(
                MemeCandidate(
                    title=title,
                    subreddit=sub,
                    url=post.get("url") or permalink,
                    permalink=permalink,
                    created_utc=float(post.get("created_utc") or 0),
                    score=int(post.get("score") or 0),
                    comments=int(post.get("num_comments") or 0),
                    upvote_ratio=post.get("upvote_ratio"),
                    author=post.get("author"),
                    meme_score=meme_score,
                    age_hours=age_hours,
                    matched_keywords=matches,
                )
            )

    out.sort(key=lambda item: item.meme_score, reverse=True)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch World Cup meme candidates from Reddit.")
    parser.add_argument("--query", default="World Cup", help="Keyword filter, e.g. 'World Cup' or 'VAR'.")
    parser.add_argument("--subreddits", default=",".join(DEFAULT_SUBREDDITS), help="Comma-separated subreddit list.")
    parser.add_argument("--limit", type=int, default=10, help="Number of ranked items to print.")
    parser.add_argument("--limit-per-subreddit", type=int, default=30, help="Fetch limit per subreddit.")
    args = parser.parse_args()

    subreddits = [s.strip().lstrip("r/") for s in args.subreddits.split(",") if s.strip()]
    candidates = collect(subreddits, args.query, args.limit_per_subreddit)[: args.limit]

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "query": args.query,
        "source": "reddit",
        "items": [asdict(c) for c in candidates],
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
