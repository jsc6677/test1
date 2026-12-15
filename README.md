# AI Skills — 统一技能仓库

这是 eton 所有 AI 工具共用的技能唯一源头。新增或修改技能，只改这里一份，其他工具从这里同步，不再每个工具手动添加。

## 结构

- `skills/` — 每个技能一个文件夹，里面是 `SKILL.md`（Agent Skills 开放格式，Claude Code / Codex / Cursor / Gemini CLI 等都认）
- `context/` — 共用上下文：生意背景、规矩，所有 AI 读同一份
- `video-templates/` — 视频模板库：eton 给的参照视频反向分析成的可复用模板（目前手提包多场景、水杯宣传片两条），做视频前先读索引 README
- `AGENTS.md` — 给所有 AI 的总说明

## 已有技能

- `zhonghe-export-workflow` — 义乌中和外贸流程：询盘、背调、开发信、WhatsApp 接待、报价跟进
- `find-skills` — 去 GitHub 找技能、核实来源后再安装
- `voice-clone-tts` — 用一小段参考音频克隆声音说话（VoxCPM2，免费）；含 TTS 导演层（情绪节拍/断句停顿/加重，配音前先导演文案，见 skills/voice-clone-tts/references/tts-director.md，不用付费模型）；预置游戏角色声音包为二进制/版权文件，未放进本仓库，只在 ms 本地技能里
- `video-shotcraft` — 用 Remotion + 镜头配方卡做电影感产品/网站宣传片（Vincentwei1021/video-shotcraft，Apache-2.0）；本仓库只放 SKILL.md，完整资产（镜头卡、demo、模板、音效，约 49MB）只在 ms 本地技能 `~/workspace/custom-skills/video_shotcraft/`，其他工具要用请从上游仓库克隆
- `video-talkcraft` — 口播/旁白视频：稿子+成品配音→字级时间戳→分镜→Remotion 成片，108 张动效卡（Vincentwei1021/video-talkcraft）；本仓库只放 SKILL.md，完整资产（动效卡、demo、模板、脚本，约 38MB）只在 ms 本地技能 `~/workspace/custom-skills/video_talkcraft/`，其他工具要用请从上游仓库克隆
- `openfilm` — 网页即视频：film.html + 每镜头 HTML 页，Studio 编辑器可手动改，`npx -y openfilm@0.5.5 film render` 渲染（openfilm/openfilm，MIT）；本仓库只放 SKILL.md
- `grill-me` — 质询方案排查漏洞：决策树分轮提问，每问给推荐答案，事实 AI 自己查、决策 eton 定（mattpocock/skills，MIT）
- `grill-with-docs` — 质询同时记录结论：术语随定随记进 GLOSSARY.md，难逆转的决策写 ADR 到 docs/adr/（mattpocock/skills，MIT）
- `marketing-copywriting` — 受欢迎的文案：钩子公式、标题、去 AI 味、社媒内容支柱与 FB/IG/TikTok 打法（coreyhaines31/marketingskills social + copywriting，MIT）
- `short-form-video-script` — 短视频详细执行文案：WATCH 框架、三轨节拍表，外加色彩/调色/滤镜/切点/字幕/渲染执行模板（social-media-skills/skills，MIT；执行模板为自加层）
- `qiqing-liuyu` — 七情六欲适配版：更有感情、更人性化的表达层（先接情绪、有观点不骑墙、去 AI 味、中国化说话）；灵感来自 Lniosy/qiqing-liuyu，ms 自行重写，不带心率联动，服从 SOUL 与 eton 偏好

## 怎么同步到各工具

1. 先把本仓库克隆到电脑上：`git clone https://github.com/jsc6677/test1.git`
2. 支持本地技能文件夹的工具（Cursor 等）：把 `skills/` 里的技能文件夹软链接到该工具的技能目录，改源头一处、处处生效。
3. Muse（ms）：跟 ms 说一声，ms 会把新技能同步进自己的 custom-skills。
4. 封闭工具（ChatGPT 网页版、WorkBuddy 等）：让它读本仓库的 `AGENTS.md` 和对应 `SKILL.md`，或把内容粘贴进去。

## 规矩

- 不往仓库里放密码、密钥、验证码、个人邮箱密码等秘密。
- 价格、库存、发货、付款等承诺，必须 eton 确认后才能对客人说。
