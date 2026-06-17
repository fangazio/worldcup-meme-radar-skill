# 项目指令

## 搜索策略（强制）
遇到搜索任务（实时信息、热点话题、新闻、meme 等）时，**直接使用 `plugin:playwright` 浏览器搜索**，不要尝试以下工具：
- WebSearch — 无法返回实际结果
- WebFetch — 被网络限制阻止
- Twitter skill — Python 版本不兼容（需 3.10+，系统为 3.8）
- Reddit skill — API 返回 403

### 搜索流程
1. `browser_navigate` → Google 搜索页面
2. `browser_snapshot` → 获取结果快照
3. 从快照中提取信息
