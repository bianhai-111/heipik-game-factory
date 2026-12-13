---
name: antigravity-indie-game-forge
description: >-
  Google Antigravity ($19.99 AI Pro) 全链路独立游戏开发总控目录与路由 Skill（2D & 3D 通用）。
  当用户说“用反重力做一款游戏 / 一句话生成 2D 或 3D 游戏 Demo / 查最新省钱独立游戏工具栈 / 配游戏开发 MCP”时激活。
  采用渐进式按需加载（Progressive Disclosure），不一次性塞爆 MCP 上下文；内置动态搜索路由，按阶段自动检索最新高星开源工具与免费资产并串联完成从立项、建模、美术 UI、音效、自动试玩到 4 梯度发行的完整闭环。
---

# Antigravity Indie Game Forge · 独立游戏全链路总控目录（Router Skill）

> **核心理念**：不要一口气往 Antigravity 里塞 20 个 MCP 把上下文撑炸！本 Skill 是一份**活目录 + 6 阶段总控路由器**——每进入一个阶段，只按需读取对应的 1 份 `references/*.md`，动态搜索核验当下最新最强的免费开源工具，按需挂载 1–2 个工具干活，干完即闭环验证。

---

## 🗺️ 总控目录（按需读取，绝不一次全读！）

| 阶段 | 你的目标 | 按需读取的子手册 | 默认核心工具（Google AI Pro $19.99 全家桶 + 免费开源） |
| :--- | :--- | :--- | :--- |
| **Phase 0** | 需求分诊 & 预算账本对齐 | [references/01_google_pro_budget_stack.md](references/01_google_pro_budget_stack.md) | Google AI Pro ($19.99/月, 5h回血 + Flow 1000点 + $10开发者积分) + GCP $300 联机基建 |
| **Phase 1** | **动态工具搜索 & 按需挂载** | [references/02_open_source_mcp_directory.md](references/02_open_source_mcp_directory.md) | 实时 `gh search` 刷新最新高星 MIT/Apache 游戏 MCP 与 CC0 素材 |
| **Phase 2** | 核心玩法白盒 & 引擎搭建 | [references/02_open_source_mcp_directory.md](references/02_open_source_mcp_directory.md) | 轻2D/Web小游戏: Phaser / Three.js ｜ 中大型: Godot 4 + `Coding-Solo/godot-mcp` 或 `hi-godot/godot-ai` |
| **Phase 3** | **视觉升维：UI + 2D/3D 资产 + 音效** | [references/03_game_juice_and_qa_checklist.md](references/03_game_juice_and_qa_checklist.md) | **UI**: Google Stitch MCP + `stitch-skills` / `ui-ux-pro-max` ｜ **2D**: 原生 `image-generator` / Flow Nano Banana ｜ **3D**: `sculta-3d` (Rust GLB) / Blender MCP / 图生3D (Hunyuan3D/Meshy) ｜ **音频**: `ZzFX` + Lyria 3 |
| **Phase 4** | 自动试玩 QA & 手感 Juice 打磨 | [references/03_game_juice_and_qa_checklist.md](references/03_game_juice_and_qa_checklist.md) | Antigravity 内置 `browser` 子 Agent 实机试玩 + 截图查错 + Hitstop/Bloom/震屏调优 |
| **Phase 5** | 4 梯度发行打包与变现自检 | [references/04_four_tier_launch_playbook.md](references/04_four_tier_launch_playbook.md) | TapTap (¥0) → 微信/抖音小游戏 (¥0) → 海外 iOS ($99/年) → Steam ($100 满 $1000 全退) |

---

## ⚡ 执行协议（每次启动新游戏必须严格走这 6 步）

### Step 1 · 30 秒需求分诊（Phase 0）
先用最多 3 个简短问题（若用户已给“一句话想法”则直接推断默认值并立刻开干，不啰嗦！）锁定：
1. **维度与品类**：`2D 动作/肉鸽/卡牌/休闲` 还是 `3D 射击/竞速/低模冒险`？
2. **目标形态**：`10 分钟酷炫可玩 Web Demo（Three.js / Canvas，零安装打开即玩）` 还是 `完整跨平台工程（Godot 4）`？
3. **美术基调**：锁定 1 套高对比电影级配色（如 `赛博霓虹青品红` / `水墨烫金暗黑` / `高饱和暖阳奇幻`），**严禁丑陋默认纯灰/纯黑无质感底色**！

### Step 2 · 动态搜索与工具刷新（Phase 1 · 永不过时引擎）
在写第一行代码前，**优先按当前游戏类型执行一次定向实时查新**（不要死背旧仓库名）：
- 做 **Godot** 游戏 → 跑 `gh search repos "godot mcp" --sort stars --limit 5` 核验当前最活跃的 MIT MCP；
- 做 **3D** 游戏 → 跑 `gh search repos "blender mcp OR sculta OR meshy mcp" --sort stars --limit 5` 并确认本机是否有 `sculta-3d` / `blender`；
- 做 **UI** → 确认已连 **Google Stitch MCP**（`https://stitch.googleapis.com/mcp`）或已加载 `google-labs-code/stitch-skills` / `nextlevelbuilder/ui-ux-pro-max-skill`；
- 找 **CC0 免费 3D/2D/音效资产** → 检索 Poly Pizza / Kenney.nl / OpenGameArt / `vibe-motion/sound`。
- **防上下文爆炸铁律**：单个阶段**同时只启用 <= 3 个外部 MCP**，做完本阶段产出即切下一阶段。

### Step 3 · 拒绝丑陋 Demo！资产先行与核心玩法并进（Phase 2 & 3）
> **铁律：绝不允许交出“纯色方块打纯色圆球”的玩具级成品！**
- **2D 游戏视觉底线**：
  1. 用 Antigravity 原生 `image-generator`（或 Google Flow Nano Banana）生成**风格统一的英雄、敌人、Boss、技能图标与视差背景图**，并做干净透明抠底；
  2. 叠加程序化粒子、拖尾残影、动态光晕、暴击飘字、受击闪白（Hit Flash）与顿帧（Hitstop）。
- **3D 游戏视觉底线（破解“AI 纯代码建模一般”死穴！）**：
  1. **硬表面载具/武器/建筑/机甲**：优先用 **`npx -y sculta-3d`**（1.7MB 纯 Rust 引擎，15ms 导出带 PBR 材质的 `.glb`）或本机 **Blender (`mcp-for-blender`)** 建精细多部件倒角模型导出 `.glb`；
  2. **有机角色/怪物**：先用 `image-generator` 出正视图概念图 → 喂给 **Hunyuan3D-2（开源）/ Meshy MCP / Tripo3D** 生成带贴图的 `.glb` → Blender MCP 减面修轴心；
  3. **渲染画质升维**：Three.js / Godot 必开 **PBR 环境光（PMREM/HDRI）+ ACES Filmic 色调映射 + UnrealBloom 泛光 + 动态跟随相机 + 景深/雾效 + 激光粒子拖尾**！
- **UI 质感底线**：
  - 使用 **Google Stitch MCP** 或 `ui-ux-pro-max` 规范设计商业级 HUD（磨砂玻璃/斜切科幻血条/能量条/连击倍乘器/极简留白开始界面），砍掉多余解释性废话文字！
- **音频闭环底线**：
  - 必内置 **`ZzFX`** 轻量代码合成打击/射击/拾取/爆炸/升级音效（零外部音频依赖、零版权），搭配 **Google Flow Music / Lyria 3** 生成 30 秒无缝循环 BGM！

### Step 4 · 自动试玩与肉眼 QA（Phase 4）
- 启动本地预览服务（如 `npx serve` / Python `http.server` / Godot run）；
- 必须调用 **Antigravity 内置 `browser` 自动化工具或无头录屏检查**：验证 **① 首屏 0 报错加载 ② 键盘/鼠标操作流畅响应 ③ UI 无遮挡无溢出 ④ 帧率与粒子视觉震撼度**；发现穿模或贴图异常当场自修再交付！
- 为方便视频展示/宣传片录制，每个 Demo 建议内置 **`AUTO DEMO` 自动 AI 炫技演示模式切换键**（如按 `T` 键或勾选演示模式，自动闪避、开火、放终极大招）。

### Step 5 · 4 梯度零浪费发行与服务器白嫖（Phase 5）
交付可玩版本后，按 [references/04_four_tier_launch_playbook.md](references/04_four_tier_launch_playbook.md) 输出对应打包脚本与上架自检清单：
1. **TapTap**（¥0 认证免费传，测留存）
2. **微信 / 抖音小游戏**（¥0 成本，广告分红回血）
3. **海外 iOS App Store**（$99/年发无限款，个人避开国内版号直接赚美金）
4. **Steam**（$100 押金，销售额满 $1,000 官方全额退还）
- 如需联机/排行榜/云存档，按 [references/01_google_pro_budget_stack.md](references/01_google_pro_budget_stack.md) 用 **GCP $300 新用户赠金**白嫖 Cloud Run + Firebase，**切勿误用 $300 赠金去调 Gemini API（2026.11.16 新政已禁用）**！
