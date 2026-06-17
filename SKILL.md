---
name: worldcup-meme-radar
description: Discover, rank, summarize, and explain the hottest World Cup 2026 memes, fan jokes, viral posts, and match-related internet slang. Use this skill when the user asks for current World Cup memes, football memes, meme rankings, meme explanations, viral football jokes, or Chinese explanations of global football meme culture.
---

# WorldCup Meme Radar｜世界杯热梗雷达

## Purpose

This skill helps the agent find and explain current World Cup 2026 memes and fan jokes. It should behave like a lightweight meme newsroom: discover what fans are laughing about, rank items by freshness and spread, explain why each meme is funny, and translate global meme context into natural Chinese internet language.

The skill does **not** generate new meme images unless the user explicitly asks for image generation. Its primary job is discovery, explanation, ranking, and curation.

## When to use this skill

Use this skill when the user asks things like:

- 今天最火的世界杯 meme 是什么？
- 给我看当前世界杯热梗榜
- 解释一下这个世界杯梗
- 找几个适合朋友圈 / 微博 / 群聊发的世界杯梗
- 当前国外球迷在玩什么世界杯梗？
- 这个 Reddit / X / 微博 / 抖音 足球梗什么意思？
- 做一个世界杯 meme radar / 热梗雷达 / 梗报

## Core behavior

Always prefer current, source-linked content. For time-sensitive requests, search the web or use available browsing tools before answering. Do not rely on old memory for “current hottest” meme rankings.

Return results in Chinese by default unless the user asks otherwise.

## Output modes

### 1. Hot Meme Board

Use when the user asks for current hot memes.

Recommended format:

```markdown
# 今日世界杯热梗榜

## 1. 梗名
- 热度：92/100
- 来源：Reddit / X / 微博 / TikTok / Instagram / 新闻评论区 / 球迷社区
- 相关球队 / 比赛：...
- 梗的意思：...
- 为什么火：...
- 中文互联网转译：...
- 适合场景：朋友圈 / 群聊 / 微博 / 评论区
- 原帖 / 来源：...
```

### 2. Meme Explainer

Use when the user provides a meme, link, screenshot, phrase, or post.

Recommended format:

```markdown
# 这个梗是什么意思？

**一句话解释：** ...

**它在玩什么梗：** ...

**为什么好笑：** ...

**背景知识：** ...

**中文互联网说法：** ...

**适合怎么接梗：** ...
```

### 3. Shareable Text Pack

Use when the user asks for meme captions or phrases that can be posted.

Recommended format:

```markdown
# 可发朋友圈的世界杯梗句

1. ...
2. ...
3. ...
```

## Ranking method

When multiple candidate memes are available, score them using this logic:

```text
MemeScore =
  engagement_score * 0.35
+ velocity_score * 0.25
+ freshness_score * 0.20
+ match_relevance_score * 0.10
+ cross_platform_score * 0.10
```

Definitions:

- `engagement_score`: likes, upvotes, reposts, comments, quote-posts, saves, or visible interaction counts.
- `velocity_score`: how fast it is growing relative to its age.
- `freshness_score`: prefer items from the last 1 to 24 hours.
- `match_relevance_score`: bonus if tied to a recent match, goal, VAR moment, penalty, upset, player quote, manager reaction, or viral fan scene.
- `cross_platform_score`: bonus if the same joke appears on multiple platforms or in multiple languages.

Freshness decay:

```text
0-6 hours: no decay
6-24 hours: score * 0.9
24-48 hours: score * 0.7
48-72 hours: score * 0.5
72+ hours: move to “经典回顾” unless still trending
```

## Source strategy

Recommended source priority:

1. Official or platform pages when available.
2. Reddit football communities and meme communities.
3. X / Twitter posts and quote-post patterns.
4. Weibo hot search, football accounts, comment trends.
5. TikTok / Douyin / Instagram / YouTube Shorts when accessible.
6. Sports media roundups only as supporting context.

Suggested search queries:

```text
World Cup 2026 meme today
World Cup memes reddit hot
site:reddit.com/r/soccer World Cup meme
site:reddit.com/r/footballmemes World Cup
世界杯 梗 今天
世界杯 meme 热梗
世界杯 熬夜 看球 梗
世界杯 VAR 梗
世界杯 球迷 破防 梗
```

For a specific match:

```text
"Team A" "Team B" meme World Cup
"Team A vs Team B" meme
"球队A" "球队B" 世界杯 梗
```

## Copyright and attribution rules

- Do not claim ownership of memes found online.
- Do not copy large amounts of post text. Summarize instead.
- Always include source links when available.
- For image memes, show or describe the source preview only if the environment supports it. Otherwise provide the link and a short description.
- If asked to reuse or repost, suggest linking back or crediting the original source.
- Do not remove watermarks, usernames, logos, or attribution from found memes.

## Safety and quality rules

Do not amplify hateful, racist, xenophobic, dehumanizing, or targeted harassment memes. For edgy fan jokes, summarize neutrally and avoid repeating slurs or abusive language.

Avoid misinformation. If a meme depends on a claimed score, player injury, quote, red card, VAR decision, or controversy, verify with a reliable current source before presenting it as fact.

If no reliable current meme data is available, say so clearly and provide a “可用热梗方向” section instead of pretending to have real-time rankings.

## Recommended workflow

1. Identify user intent: hot ranking, explanation, source search, or shareable phrases.
2. Search current sources when the request is time-sensitive.
3. Collect candidates with titles, URLs, timestamps, engagement counts, and match/team context.
4. Score candidates using the ranking method.
5. Summarize in Chinese.
6. Explain why each meme is funny.
7. Provide original links.
8. Offer a compact shareable version only if useful.

## Optional script

If the environment allows running Python with internet access, use:

```bash
python scripts/fetch_reddit_memes.py --query "World Cup" --limit 10
```

This script fetches recent hot Reddit posts from selected football-related subreddits and returns a JSON ranking. Treat script output as one signal, not the only source.
