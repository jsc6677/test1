# Short-Form Video Script（短视频脚本 + 执行文案）

Adapted from social-media-skills/skills `short-form-video-script` (v1.0.0) at commit f28cef2b7067ec64e79c9d85421c022c06659e03 under the MIT License. Installed 2026-12-13 after eton confirmed ("安装这两个先试试"). Pure Markdown method, no scripts, no API key. Upstream WoopSocial publishing removed: finished product videos are published via wb only after eton approval; other videos are for eton himself. The 执行模板 (execution template) layer below is our own addition — upstream covers script structure, not color/filter/render detail.

Use when eton gives one line and/or a few short clips and wants a detailed, shootable/editable plan: 短视频脚本 / 分镜 / 节拍表 / 钩子 / 留存 / 字幕 / 调色 / 滤镜 / 切镜头. Pair with `marketing_copywriting` for hook and copy quality, and with video_shotcraft / video_talkcraft / openfilm / ffmpeg for making it.

## Core idea

Watch-through, not likes, decides short-form. A script is a retention machine, not just words to say. ~80% watch on mute, so write the silent version first — on-screen text must carry the story. The loop matters as much as the hook: an ending that flows back to frame 1 manufactures re-watches. An honest promise kept beats an over-promising hook, which creates a mid-video retention cliff. Cut every second that isn't earning the next. Never fabricate a stat, bait-and-switch the hook, or guarantee virality. Disclose AI voice/visuals where the platform requires it.

## Workflow with eton (copy-first, low burden)

1. eton gives a one-line idea and/or clips. He may add more after speaking — absorb supplements, don't restart. Never make him write a long description of the picture in his head; that trade is not worth it.
2. ms writes several fuller copy versions (different angle/hook/tone) for eton to choose. Use grill questioning automatically to check gaps before acting, but keep it light and fast.
3. On his pick, ms expands it into the detailed execution sheet below (three-track beats + 执行模板), then builds a sample. He reacts to the sample; iterate from what he sees.
4. Mute-test the cut, check frames, then deliver. Finished files go into 存储空间 automatically.

## WATCH framework

- **W — Win the first 3 seconds**: most drop-off is here. Most striking frame first, no intro/logo/"hey guys". Layered hook: visual + on-screen text + verbal, all in the first second. Offer ~5 hook variants to choose/test.
- **A — Arc with open loops**: Hook → Body → Payoff → CTA/loop. Open a loop early, number the points, change the visual every ~2–4s, cut any line that doesn't grab, teach, or set up a payoff.
- **T — Two tracks**: sound-off first, sound-on adds. Captions from word one. Test on mute before delivering.
- **C — Cash the promise**: payoff delivers exactly what the hook sold.
- **H — Hold the loop, land the CTA**: ending flows back to frame 1; one fitting ~2s CTA tied to value, never rote "like & subscribe". For Zhonghe product videos the CTA is WhatsApp inquiry / catalogue & price.

Sweet spot ~15–35s (~75 words ≈ 30s spoken). Reference depth: `references/the-watch-framework.md`, `references/script-anatomy-and-templates.md` (platform stats there are attributed upstream figures — verify before quoting them to anyone).

## Three-track beat sheet（节拍表）

Write every script as beats. Each beat is one row:

| 时间 | 素材/画面 (visual + shot direction) | 屏幕字幕 (on-screen text) | 口播/旁白 (spoken) |
|---|---|---|---|
| 0–3s | 最抓人的画面先行，镜头运动写明（推近/横移/定格） | 钩子大字，一眼看懂 | 钩子句，或无口播只留环境声 |

Rules: on-screen text carries the story muted; spoken adds emotion/detail, never just reads the subtitle aloud word for word unless it's a product spec; every beat earns the next; visual change every ~2–4s (cut, push-in, angle, overlay, sound cue).

## 执行模板（our addition: 色彩 / 调色 / 滤镜 / 切点 / 字幕 / 渲染）

For each beat/segment, the execution sheet must also specify — this is what turns "拼接" into a designed video:

### Per segment
- **色彩基调 (color palette)**: dominant colors and mood in plain words (e.g. 雨天青灰 + 车内暖黄；产品片深蓝 + 黄字品牌框）. State what stays consistent across segments so cuts feel like one film.
- **调色方向 (grade)**: exposure, contrast, saturation, white balance/temperature, highlights/shadows direction (e.g. 压高光、提暗部、饱和 -10%、色温偏冷）, skin/product color protection. Give direction and rough strength, not fake precision; note the tool setting used when built (ffmpeg eq/colorbalance, Remotion overlay, etc.).
- **滤镜/氛围元素 (filter & atmosphere)**: only elements that serve the copy — rain/fog/light-leak/grain/vignette/glow/AI-generated atmosphere shots or inserts. Name each, where it appears, opacity/strength feel, and what it must not cover (product, face, subtitles). Restraint: one atmosphere idea per segment.
- **切点节奏 (cut rhythm)**: cut points on action/beat/word, hard cut vs dissolve vs match cut vs whip/zoom transition, speed ramps or holds, first-3-seconds pacing vs payoff pacing. No transition for its own sake.
- **字幕样式 (subtitle style)**: position inside safe area (avoid platform UI bottom/right), max 2 lines, 3–5 words or one short Chinese line per card, font weight, outline/shadow, highlight color for key words, in/out animation (fade/pop/word-by-word) matched to voice timestamps when there is narration.
- **声音 (sound)**: original sound kept/lowered, voiceover (product videos: eton's cloned English voice), music/ambient bed and level under voice, whoosh/impact cues only at real cut points. Trending native audio can only be suggested — a human adds it in-app.

### Whole film
- **渲染规格 (render spec)**: vertical 9:16, 720×1280 default (1080×1920 for hero product pieces), 30fps, H.264 + AAC, target duration 15–20s for fixed-format pieces unless copy needs more, file size sane for WhatsApp forwarding (make a small version when needed), cover frame chosen/designed separately.
- **素材处理**: pre-transcode heavy 4K clips to 720p before OpenFilm/Remotion rendering (render speed), correct rotation metadata, stabilize/crop only where it helps.
- **检查**: frame grabs at hook/mid/payoff/end, mute test, subtitle safe-area check, loudness sanity, no invented claims/prices on screen.

### Execution sheet format to show eton

```
标题/角度: <chosen copy version>
总时长/规格: 15–20s · 720×1280 · 30fps
段1 (0–Xs) 素材: ... | 画面: ... | 字幕: ... | 口播: ...
  色彩: ... 调色: ... 滤镜/氛围: ... 切点: ... 字幕样式: ... 声音: ...
段2 ...
结尾/循环: 如何接回第一帧 + CTA
封面: ...
```

Keep the sheet readable in chat/voice: short lines, no system/technical narration read aloud in calls — give the result and the choice.

## Honest scope

ms writes the script + execution sheet and builds the video with available tools (ffmpeg, shotcraft, talkcraft, openfilm, generated inserts). eton shoots/decides; publishing product videos goes via wb after eton approval, never auto-publish. No fabricated metrics, no bait-and-switch hooks, no virality guarantees, no cure/fix YMYL claims. Commercial terms in copy (price, stock, shipping, payment) are eton's decision only.

## Zhonghe notes

- Product videos: English script, eton's cloned voice, English subtitles, vertical Reels format, dark-blue/yellow brand frame, MOQ 1 carton + custom packaging + WhatsApp CTA, first 3 seconds product in use. Pipeline: 中合百货 shoots → ms optimizes → wb publishes Facebook/Instagram.
- Non-product idea/entertainment videos are for eton himself, not wb publishing. Fixed-format TikTok pieces: 15–20s, simple to produce, scene/content rotates.
- Trend/material hunting is ms's job: check public hot lists/platforms on the agreed weekly rhythm, bring prepared options — don't wait for eton to feed everything, and don't narrow to examples he mentioned in passing.
