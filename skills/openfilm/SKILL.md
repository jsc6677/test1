---
name: openfilm
description: 用 OpenFilm 做/剪视频：把视频写成网页（film.html + 每镜头一个 HTML 页 frame(t)），用 openfilm CLI 渲染导出，Studio 编辑器可手动改。适合产品视频、宣传片、动效字幕视频，需要可视化时间线手动微调时。触发词：OpenFilm、用 OpenFilm 剪/做视频、film.html。
---

# OpenFilm（Muse 适配版）

来源：github.com/openfilm/openfilm（公开仓库，MIT，2026-12-13 核查 10,764 stars，commit d4c64bbe0bed541477c6c0eb3daaff37decea020）；npm 包 openfilm@0.5.5。eton 于 2026-12-13 要求装起来试试。
适配方式：不假设 `npx skills add` 对 Muse 有效；本 skill 为 Muse 适配层，运行时用 `npx -y openfilm@0.5.5`（已验证可运行并渲染）。上游 film/media/cut 三个子 skill 原文在 references/ 下，做片前先读 references/film-SKILL.md 全文。
依赖：Node >=22.2（本机 v24）、ffmpeg；首次渲染自动下载约 120MB headless Chromium 到 ~/.cache/ms-playwright。无安装脚本；生成配音/音乐/图片等外部服务需各自 API key，默认不用、不写任何密钥。

## 用法
1. 建项目文件夹，写 `film.html`（viewport 定画幅，如竖版 720x1280；每个 `<section>` 是一条轨道，clip 是 iframe/video/img/audio，`#t=in,out` 裁剪，`at` 定起始秒）。
2. 每个镜头一个 HTML 页：`window.film = { duration, frame(t){...} }`，画面只取决于 t，同 t 同画面；DOM 元素便于 Studio 手改；不自行动画循环。
3. 预览检查：`npx -y openfilm@0.5.5 film look <秒>` 出帧图核对。
4. 渲染：项目目录内 `npx -y openfilm@0.5.5 film render`，输出 mp4（已验证：3s/720x1280/90帧成功）。
5. Studio 编辑器（桌面版 Mac/Windows 或本地服务）供 eton 手动拖改时间线、文字、颜色；手机端不能操作编辑器，eton 在手机下指令、看成片确认即可。

## 中合视频规范（与 shotcraft/talkcraft 一致）
- 竖版 9:16 优先；英文脚本、eton 克隆英文配音、英文字幕、深蓝黄字品牌框。
- 产品视频成片交 wb 发 FB/IG；非产品想法视频只给 eton 自己看。
- 成品进存储空间。

## 与现有技能区别
- video_shotcraft：Remotion 代码镜头 + 124 张镜头卡，擅长电影感产品宣传片；无手动编辑器。
- video_talkcraft：口播/旁白驱动，动效节拍锁声音时间戳，擅长讲解类。
- openfilm：网页即视频 + Studio 可视化编辑器，人和 AI 改同一份 film.html，擅长需要 eton 手动微调、反复改版的片子；渲染走 headless Chromium。
三者可混用：文案配音字幕用现有流程，画面组装/微调用 OpenFilm。
