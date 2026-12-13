# 开源游戏开发 MCP / CLI / 素材活目录（2026.12 实测核验 · 支持动态刷新）

> **动态查新铁律**：开源生态按周迭代！每次开启新游戏前，Agent 应先执行下方对应的 `gh search` 刷新命令，确认是否冒出更高星/更快的新替代品，再决定挂载哪 1–2 个工具。

## 1. 游戏引擎联动（写玩法 + 调物理 + 读引擎报错）

| 工具 / 仓库 | 定位 | 核验 Stars & 许可 | 动态刷新 / 快速接入 |
| :--- | :--- | :--- | :--- |
| **Phaser 3 / Three.js** | 极速 2D / 3D Web 小游戏（直接打包微信/抖音小游戏 & H5） | MIT 免费商用 | 零引擎安装，Antigravity + 内置浏览器秒级闭环 |
| **`Coding-Solo/godot-mcp`** | Godot 4 官方社区最高星 MCP，直接启动编辑器、操作场景节点、抓报错 | **7,011★ · MIT** | `gh search repos "godot mcp" --sort stars --limit 5` |
| **`htdt/godogen`** | 专为 Antigravity / Claude Code 打造的游戏全流程技能包（选型避坑 + 3D + 录屏验收，X 近万收藏热推） | **7.5k★ · 开源** | 按阶段自动挂载，避免一次塞爆上下文 |
| **`WhiteTowerAI/OhMyGame`** | 开源一人游戏工作室桌面端（GDD + 图片/3D/音频 + 自动试玩 + 联机发布一体） | **4.9k★ · 开源** | 接自身 Agent 直接开跑 |
| **`majidmanzarpour/threejs-game-skills`** | 专做网页 3D 游戏的 10 套 Skill（武器特效起步包 + 自动试玩脚本） | **3.3k★ · 开源** | 原生适配 Antigravity 3D Web 游戏 |
| **`hi-godot/godot-ai`** | 生产级 Godot AI MCP，支持一键 Snap 安装 | **4,046★ · MIT**（活跃日更） | 适合中大型 Godot 4 2D/3D 商业项目 |
| **`yurineko73/Godot-MCP-Native`** | 国人开源零依赖原生 Godot HTTP MCP 插件 | **896★ · MIT** | 不装 Node/Python 依赖，开箱即用 |

## 2. 游戏 UI 视觉规范（$0 干掉收费 UI 插件）

| 工具 / 仓库 | 定位 | 核验 Stars & 许可 | 动态刷新 / 快速接入 |
| :--- | :--- | :--- | :--- |
| **Google Stitch MCP + `google-labs-code/stitch-skills`** | 谷歌官方免费 AI UI 生成 + 规范化转代码 Skill | **17,818★ · Apache-2.0** | `npx skills add google-labs-code/stitch-skills --skill '*'` |
| **`nextlevelbuilder/ui-ux-pro-max-skill`** | 顶级跨平台 UI/UX 审美规范与设计系统 Skill | **162,340★ · MIT** | `gh search repos "ui-ux-pro-max" --sort stars --limit 3` |

## 3. 3D 建模与资产管线（破解“AI 纯代码建模简陋”死穴！）

> **3D 分层选型原则**：
> - **硬表面（战机/机甲/武器/载具/科幻关卡）** → **`sculta-3d`**（15ms 纯 Rust 导出 PBR `.glb`）或 **Blender MCP**；
> - **有机角色/怪物/手办级雕像** → 先用 Antigravity `image-generator` 画正面概念图 → 图生 3D（**Hunyuan3D-2 / Meshy MCP / Tripo3D**）→ 进 Blender 减面绑骨；
> - **通用环境道具** → CC0 免费库（Poly Pizza / Kenney 3D / Quaternius）秒拉现成 `.glb`。

| 工具 / 仓库 | 定位 | 核验 Stars & 许可 | 动态刷新 / 快速接入 |
| :--- | :--- | :--- | :--- |
| **`wrong-nebula/sculta`** | **1.7MB 纯 Rust AI 专用 3D 建模引擎（CLI/WASM/MCP）**，比 Blender bpy 快 80 倍、省 3.5× Token，直出带 PBR 材质的 `.glb` + 四视图校验图 | **18,170★ · GPL-3.0** | 零安装测试：`npx -y sculta-3d eval --out model.glb` |
| **`ahujasid/mcp-for-blender`** | 统治级 Blender MCP（支持直连 Poly Haven PBR 材质/HDRI + 精细打光绑定） | **38,336★ · GPL-3.0** | `gh search repos "blender mcp" --sort stars --limit 5` |
| **`EL4CTEO/rust-blender-mcp`** | Rust 重写极速版 Blender MCP（工具调用提速 20×） | **1,236★ · Apache-2.0** | 适合高频操控本地 Blender 5.x |
| **`Tencent-Hunyuan/Hunyuan3D-2`** | 腾讯开源高清文生/图生 3D 模型（带高精 PBR 贴图） | **15,752★** | 有显卡本地跑或用混元 3D 官方免费网页额度 |
| **`meshy-dev/meshy-mcp-server`** | Meshy 官方 3D 生成 MCP Server（文/图生 3D 贴图绑定） | **102★ · MIT**（官方维护） | 适合有免费试用/轻量付费快速出角色模型 |

## 4. 2D 美术、精灵动画 & 音效配乐（融合 X 社区 2026.12 实操神招）

| 工具 / 仓库 | 定位 | 许可 / 成本 | 实战用法 |
| :--- | :--- | :--- | :--- |
| **Antigravity 原生 `image-generator`（Nano Banana 3）** | 角色立绘、原生透明 PNG 道具、**4×4 四方向行走循环精灵表**、分层剥离背景（`@KiwiCoderWu` 5步法） | Pro 内置额度 | 先出主场景 → 剥前景得 Layer 0 → 并行子代理出透明 PNG 道具 & 4×4 精灵表，无需 PS |
| **`gflow-cli` + Google Flow (Veo + Lyria 3)** | 命令行/对话直接调用 Flow、Veo 做过场动画与宣传片 PV、Lyria 3 看图生成 30s 循环 BGM（`@m4lkxx` 615★ 推荐） | 含在 Pro 每月 1,000 点 & $10 积分内 | 喂一张游戏截屏给 Lyria 3 直接配契合原声；Veo 先用 Lite 草稿确认再出 1080p |
| **`danicat/game-dev-starter-kit`** | 谷歌生态 2D 游戏开源脚手架（Gemini + Nano Banana + Lyria 一体串通） | 开源免费 | 快速搭建 2D 玩法 + 资产 + 音频最小闭环 |
| **`ZzFX` / `jsfxr`** | 纯代码级零依赖程序化音效合成（射击/打击/金币/爆炸/升级） | **MIT 免费商用** | 15 行代码直接内置游戏引擎，零版权零加载延迟 |
| **`vibe-motion/sound`** + **Kenney.nl / OpenGameArt** | Agent 专用免费音效与 CC0 2D/3D 素材检索 | CC0 / 免费商用 | 补齐真实环境音、脚步声与高质量免费道具包 |
