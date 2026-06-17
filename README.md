# WorldCup Meme Radar｜世界杯热梗雷达

这是一个可安装的 Agent Skill，用于发现、排序、解释和中文化转译当前最热的 2026 世界杯 meme、梗图、球迷段子和社交平台热帖。

## 安装

将整个 `worldcup-meme-radar` 文件夹放入支持 Agent Skills 的 skills 目录，或将 ZIP 包上传到支持自定义 Skills 的平台。

正确结构：

```text
worldcup-meme-radar/
├── SKILL.md
├── README.md
├── scripts/
│   └── fetch_reddit_memes.py
├── references/
│   ├── output-templates.md
│   ├── source-strategy.md
│   └── safety-and-copyright.md
└── assets/
    └── sample_memes.json
```

## 使用示例

```text
今天最火的世界杯 meme 是什么？
```

```text
帮我整理 10 个当前世界杯热梗，并解释为什么火。
```

```text
解释一下这个国外世界杯梗。
```

```text
给我几个适合朋友圈发的世界杯梗句。
```

## 可选脚本

如果运行环境可以访问互联网，可以执行：

```bash
python scripts/fetch_reddit_memes.py --query "World Cup" --limit 10
```

脚本会从 Reddit 足球相关社区获取候选热帖并输出 JSON。它不是唯一数据源，只是辅助信号。
