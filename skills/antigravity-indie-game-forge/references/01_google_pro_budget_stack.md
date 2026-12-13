# Google AI Pro ($19.99) 独立游戏省钱账本与避坑手册（2026.12 实测核验）

## 1. 会员档位避坑：别买错成 Plus！

| 档位 | 价格 | Antigravity 额度刷新机制 | 附带游戏开发隐藏权益 | 推荐结论 |
| :--- | :--- | :--- | :--- | :--- |
| **Free 免费版** | $0/月 | 按周刷新基础池，限基础模型 | 仅基础试玩 | 仅够轻体验，写游戏易卡壳 |
| **Google AI Plus** | $4.99/月 | ⚠️ **和免费版一样按周刷新**，限基础模型 | 仅消费级小额云盘/功能 | ❌ **做游戏千万别买这个！** |
| **Google AI Pro** | **$19.99/月**（≈¥145） | ✅ **每 5 小时自动回血刷新**（约 4× 配额，解锁旗舰模型 + 多 Agent） | ✅ **9 件隐藏开发神装 + 1 件官方新画布全打包**：<br>① **Antigravity 2.0**（5h回血+多代理+内置浏览器试玩）<br>② **Google Jules**（异步后台自动修 Bug 提 PR）<br>③ **Gemini Notebook / NotebookLM**（5×容量，单本 300 份竞品做 GDD 策划与数值）<br>④ **Google Stitch MCP**（官方免费商业级 UI 设计台）<br>⑤ **Nano Banana 3**（原生透明 PNG 精灵 + 4×4 行走表）<br>⑥ **200 点 Google Colab 云端 GPU/月**（无本地高端显卡也能云端跑开源混元 3D-2！）<br>⑦ **1,000 点 Google Flow/月**（Veo 宣传片/CG + Lyria 3 作曲）<br>⑧ **每月返 $10 开发者云积分**（AI Studio 领取，直接抵扣 API 费 → **净成本不到 ¥70/月**）<br>⑨ **5 TB Google 云盘**（支持 5 人共享，存 3D 工程素材库）<br>➕ **Google Labs `Pillowfort`**（2026-12-04 官方新发 128 万浏览，草图秒出可玩 2D/3D 原型并导出 ZIP！） | 🔥 **唯一性价比甜点档！抵扣 $10 开发者积分后净成本不到 ¥70/月** |
| **Google AI Ultra** | $99.99–$199.99/月 | 5×–20× Pro 配额 | 更高 Flow 额度 | 仅工作室/高强度商业产能才考虑 |

> **一句话算账**：同样掏 $20/月，Cursor 只给一个代码编辑器，UI 和画图还要另外订阅；**Google AI Pro $19.99/月** 把代码（Antigravity）、画图（Nano Banana）、宣传片（Veo）、配乐（Lyria）、5TB 备份盘全打包，再倒返 $10/月开发者积分。

---

## 2. 重大排雷：Google Cloud $300 新用户赠金（2026.11.16 最新政策）

### ❌ 不能干什么（99% 旧教程还在误导！）
- **不能**用来给 Google Antigravity 会员买单；
- **2026 年 11 月 16 日起**，新开或升级的 Google Cloud $300 免费试用赠金（90 天有效），**官方已明确禁止用于 Gemini API 和 Vertex AI / Gemini 平台调用**！

### ✅ 正确白嫖姿势（把 $300 花在游戏上线基建上！）
1. **Cloud Run**：零运维托管联机对战房间、全球排行榜 API、防作弊校验接口；
2. **Cloud Storage + Cloud CDN**：存放小游戏/手游远程热更新资源包（AssetBundle / `.pck` / `.glb`）；
3. **Firebase（Firestore / Auth）**：玩家匿名/谷歌一键登录、云端存档同步；
4. **Compute Engine 云主机**：临时开高配 Linux 云机跑 Blender 批量渲染或自动化构建打包。

### ✅ 想白嫖/省钱调 AI API（游戏内 AI NPC / 动态音乐）怎么走？
1. **Google AI Studio 免费档 API**：不绑卡即可按限频免费调 Gemini Flash；
2. **Google AI Pro 附带的 $10/月开发者云积分**：在 Google AI Studio 领取后，**真金白银支持抵扣 Gemini API / Lyria 3 音乐 API / Imagen API**！

> **顺带排雷**：旧教程常提的 `Firebase Studio` 已官宣停服（2026-06-22 禁用新建、2027-03-22 永久关停），开发主力统一使用 **Google Antigravity + Google AI Studio**（Firebase 后端数据库/Auth 服务永久正常可用）。

---

## 3. 谷歌官方免费神装：Google Stitch MCP（零元平替付费游戏 UI 插件）

1. 访问 `https://stitch.withgoogle.com`（免费，每日 UTC 0 点刷新额度）→ 右上角头像 → `Stitch Settings` → `API Key` → `Create Key`；
2. 打开 **Antigravity IDE** → 右侧 Agent 面板点 `...` → `MCP Servers` → 搜索 **Stitch** 点击 Install 并填入 Key；
3. 或写入 `~/.gemini/config/mcp_config.json`（端点 `https://stitch.googleapis.com/mcp`，Header `X-Goog-Api-Key`）；
4. 配套安装谷歌官方开源 UI 转化 Skill（17,818★ Apache-2.0）：
   ```bash
   npx skills add google-labs-code/stitch-skills --skill '*'
   ```
5. 实操流程：让 Antigravity 把游戏美术风格与 HUD 需求发给 Stitch → 生成商业级商店/背包/主界面 → 导出 Tailwind/HTML 或分层 Figma 直接落进游戏 UI 层。
