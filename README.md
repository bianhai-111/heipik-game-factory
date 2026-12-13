# HeipiK-GameFactory · 反重力 $19.99 一人独立游戏全链路开源总控 Skill 仓库

> **设计理念（姊妹项目：[`heipik-video-factory`](https://github.com/bianhai-111/heipik-video-factory)）**：把 X 上 1,120 万浏览的 Google Antigravity + Gemini 4 3D 管线、128 万浏览的 Google Labs `Pillowfort` 原型画布，以及近 1 万收藏的「20 仓库 AI 游戏工作室」长帖彻底去重浓缩，**不一口气塞 20 个 MCP 撑爆上下文**，而是做成 **1 个渐进式总控目录 Skill（`antigravity-indie-game-forge`）**——丢给你的 AI，按阶段自动检索并按需挂载，**把一张 `$19.99/月` Google AI Pro 订阅（抵扣每月 `$10` 开发者返现后月净成本 `< ¥70`）里的 9 件隐藏开发神装彻底榨干！**

---

## ⚡ 30 秒让你的 AI 一键调用（支持 Antigravity / Claude Code / Cursor / Codex）

### 方式 1：直接把仓库链接丢给你的 AI（零配置最省事）
直接把下面这段话发给 **Google Antigravity / Cursor / Claude Code / Codex**：

```text
请先读取 https://github.com/bianhai-111/heipik-game-factory 里的 SKILL.md 与 references/ 目录，
按「渐进式按需挂载」原则，不要一次性塞爆所有 MCP。
我想做一款【填入你的玩法，例如：晴空手绘风 2D 弹反动作游戏 / 霓虹 3D 隧道空战射击】，
请先按 Stage 01 用最小架构帮我跑出第一版可玩原型，完成后自动用内置浏览器试玩验穿模！
```

### 方式 2：一键安装为 Antigravity 全局 Skill
```bash
git clone https://github.com/bianhai-111/heipik-game-factory.git
ln -s "$(pwd)/heipik-game-factory/skills/antigravity-indie-game-forge" ~/.gemini/config/skills/antigravity-indie-game-forge
```
安装完成后，在任意项目里说一句 **「帮我用反重力做一款 2D / 3D 独立游戏 Demo」**，AI 会自动激活本总控目录并按 6 大阶段渐进检索最新开源工具。

---

## 🧭 01–06 渐进式独立游戏开发模块总表（AI 按阶段自由选装）

| 阶段 | 核心模块 | 解决痛点 & 工具组合（零额外月费） | 详细参考手册 |
| :---: | :--- | :--- | :--- |
| **`01`** | **策划立项 & 数值平衡** | 用 Pro 大容量 **NotebookLM（300 源）** 5 分钟吞下 Steam 竞品差评与玩法拆解，直接产出 GDD 策划案 + 数值曲线表，告别拍脑袋瞎做 | [`references/01_google_pro_budget_stack.md`](references/01_google_pro_budget_stack.md) |
| **`02`** | **核心写码 + 引擎控制 + 自动试玩** | **Google Antigravity**（Pro 5 小时回满，切勿买错按周限额的 Plus）多代理并行写码 + **`godot-mcp`** / **`godogen`** / **`OhMyGame`** 控场景 + 内置浏览器自动试玩修穿模 + **Google Jules** 后台异步提 PR 修 Bug | [`references/02_open_source_mcp_directory.md`](references/02_open_source_mcp_directory.md) |
| **`03`** | **商业 UI 与 2D 美术资产** | 免费 **Google Stitch MCP** + **`stitch-skills`** / **`ui-ux-pro-max-skill`** 生成商业级 HUD 骨架 + Pro 内置 **Nano Banana 3** 直出透明背景角色/Boss/4×4 行走精灵图 | [`references/02_open_source_mcp_directory.md`](references/02_open_source_mcp_directory.md) |
| **`04`** | **零高端显卡 3D 建模与视听宣发** | 白用 Pro 每月送的 **200 点 Colab 云显卡**跑开源 **`Hunyuan3D-2`** 出角色 + 纯 Rust **`Sculta-3D`**（15ms 硬表面 GLB）+ **`mcp-for-blender`** 精修 + **`ZzFX`** 零延迟代码音效 + **Google Flow 1,000 点**（Lyria 3 作曲 + Veo 预告大片） | [`references/01_google_pro_budget_stack.md`](references/01_google_pro_budget_stack.md) |
| **`05`** | **渐进总控 Skill + 大工程云盘 & 免费联机后端** | 整合热帖 20 开源库 + 128 万浏览 **Google Labs `Pillowfort`** 原型画布，按阶段动态挂载不撑爆上下文；Pro 自带 **5 TB 云盘**备份 3D 大工程 + **GCP `$300` 赠金**跑 Cloud Run 联机排行榜（⚠️ 2026 新政已禁用赠金调 Gemini API，专跑游戏服务器！） | [`SKILL.md`](SKILL.md) |
| **`06`** | **免长审批 4 梯度极速测试与变现** | **Step 1**：`itch.io` / `TapTap` 零审核当天测留存 → **Step 2**：`CrazyGames` / `Poki` / `Discord Activities` / 国内小游戏回血 → **Step 3**：`Google Play ($25 终身)` / 海外 `App Store ($99/年)` 避版号 → **Step 4**：爆了再冲 `Steam ($100 押金满 $1,000 全退)` | [`references/04_four_tier_launch_playbook.md`](references/04_four_tier_launch_playbook.md) |

---

## 💡 Google AI Pro (`$19.99/月`) 隐藏 9 件开发神装速查

| # | 隐藏神装 | 在独立游戏开发中的实战用途 | Pro 订阅额度 |
| :-: | :--- | :--- | :--- |
| 1 | **NotebookLM Pro** | 吞下 300 份竞品差评与文档，5 分钟拆出策划案 + 数值表 | 5× 扩容 · 单本 300 源 |
| 2 | **Antigravity IDE** | 多 Agent 并行写码 + 浏览器自动试玩验穿模（切勿买错 Plus！） | 每 5 小时自动回满 |
| 3 | **Google Jules** | 夜间后台异步自动拉取仓库修 Bug 并提交 PR | Pro 含高额每日任务 |
| 4 | **Google Stitch MCP** | 一键生成商业级游戏 HUD、背包与商店界面骨架 | 免费商用 |
| 5 | **Nano Banana 3** | 原生透明 PNG 角色立绘、Boss 贴图与 4×4 精灵表 | Pro 内置直出 |
| 6 | **Google Colab GPU** | 没好显卡也能在云端跑开源 `Hunyuan3D-2` 生成 3D 角色 | 每月白送 **200 算力点** |
| 7 | **Google Flow** | `Lyria 3` 看图配原创游戏 BGM + `Veo` 一键出 Steam 宣传预告 | 每月白送 **1,000 点** |
| 8 | **Google One 云盘** | 备份大体积 3D 工程、贴图包与多平台构建产物 | 自带 **5 TB**（6 人共享） |
| 9 | **开发者云积分返现** | 每月 `$10` Google Developer Credit 直接抵扣 | 净成本 `< ¥70 / 月` |

---

## 🎮 附带双实机可玩 Demo（零依赖浏览器双击即玩）

为了验证整套总控 Skill 闭环，我们使用反重力实际跑出两款风格完全迥异的可玩原型并收录在 `demos/`：
1. **晴空明亮手绘 2D 动作原型（反重力实测 ~5 分钟跑通）**：[`demos/2d-sunlit-blade/index.html`](demos/2d-sunlit-blade/index.html) —— 阳光浮岛、弹反慢动作、蓄力「星穹极光斩」与 `ZzFX` 合成音效。
2. **暗夜霓虹 3D 隧道空战原型（反重力实测 ~10 分钟跑通）**：[`demos/3d-neon-valkyrie/index.html`](demos/3d-neon-valkyrie/index.html) —— Three.js 反光泛光隧道、30FPS 丝滑光炮与 `Sculta-3D` 15ms 硬表面建模验证。

快速本地试玩：
```bash
bash demos/launch_demos.sh
```

---

## 🔒 开源安全与隐私声明（MIT License）
- 本仓库 **MIT License** 完全免费开源，仅包含通用工作流、Skill 索引规范、公开开源项目目录与零依赖演示 Demo。
- **零私有路径 / 零个人密钥 / 零 Cookie / 零付费依赖**，开箱即可丢给任意 AI 工具安全读取。
