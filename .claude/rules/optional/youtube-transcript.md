---
name: youtube-transcript
description: YouTube 视频转录技能。用于获取 YouTube 视频字幕、生成摘要、提取关键信息。当用户需要获取视频内容、生成视频摘要或分析视频内容时使用此技能。
triggers:
  - youtube
  - 视频转录
  - 字幕
  - transcript
  - 视频摘要
---

# YouTube 转录技能

## 概述

本技能用于获取 YouTube 视频的转录文本，并进行内容分析、摘要生成和关键信息提取。

## 核心能力

| 能力 | 说明 |
|------|------|
| 字幕获取 | 提取视频字幕/转录文本 |
| 内容摘要 | 生成视频内容摘要 |
| 关键点提取 | 提取核心观点和要点 |
| 时间戳标记 | 标记重要内容的时间点 |

## 获取转录方法

### 方法 1: youtube-transcript-api (Python)

```python
from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id):
    """获取视频转录"""
    transcript = YouTubeTranscriptApi.get_transcript(
        video_id,
        languages=['zh-Hans', 'zh', 'en']
    )
    return transcript
```

### 方法 2: yt-dlp 命令行

```bash
# 下载字幕
yt-dlp --write-sub --sub-lang zh,en --skip-download "VIDEO_URL"

# 仅获取字幕文本
yt-dlp --write-auto-sub --sub-format txt --skip-download "VIDEO_URL"
```

## 输出模板

### 视频摘要模板

```markdown
# 视频摘要

**标题**: [视频标题]
**链接**: [URL]
**时长**: [XX:XX]
**发布日期**: [日期]

## 📋 内容概要

[2-3 句话概括视频主要内容]

## 🎯 关键要点

1. [要点1] (时间戳: XX:XX)
2. [要点2] (时间戳: XX:XX)
3. [要点3] (时间戳: XX:XX)

## 📝 详细笔记

### [章节1] (00:00 - XX:XX)
- [内容要点]

### [章节2] (XX:XX - XX:XX)
- [内容要点]

##💡 核心观点

- [观点1]
- [观点2]

## 🔗 相关资源

- [提到的链接/资源]
```

## 分析流程

```
1. 获取视频ID
2. 提取转录文本
3. 分段处理内容
4. 识别关键时间点
5. 生成结构化摘要
```

## 最佳实践

### ✅ DO

- 保留时间戳便于定位
- 区分自动生成和人工字幕
- 处理多语言字幕
- 标记不确定的转录内容

### ❌ DON'T

- 不要忽略字幕质量问题
- 不要遗漏重要时间节点
- 不要过度压缩内容

## 与其他技能集成

- **@doc-generator**: 生成学习笔记
- **@content-research-writer**: 内容研究
- **@meeting-analyzer**: 视频会议分析

---

> 💡 **提示**: 自动生成的字幕可能有错误，建议对关键内容进行人工校验。