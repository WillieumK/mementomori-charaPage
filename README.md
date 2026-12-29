# mementomori-charaPage
メメントモリ MementoMori 巅峰使用率统计 & 当期卡池表（在线监测）

在线站：<https://willieumk.github.io/mementomori-charaPage/>

- 页面纯前端实现，打开后由浏览器直接**在线读取** Google Sheets（卡池表 + 使用率表）并实时计算。
- 第一个表格：**巅峰使用率 · 使用率分组**（18%+ / 13%+ / 3%+，各档互不包含：18%+≥18%、13%+=13%~18%、3%+=3%~13% 且最多显示 3 行共 30 个；每行 10 个图标、可展开百分率、可选日期），数据来自「使用率表 → 动态率」分页。
- 第二、三张表：**MMT 卡池 · 最新总览** 与 **MMT 卡池 · 属性限定记录**，全部按公式直接从 `卡-0` 原始数据计算（不依赖汇总表计算值）。
- 角色图标使用 `https://mentemori.icu/assets/CHR_XXXXXX_00_s.png`（与表格里的 `=IMAGE` 一致），不生成图片。
- 数据缓存存在 **GitHub** 上：GitHub Actions 每天 4 / 10 / 16 / 22 点抓取 Google Sheets 数据到 `data/card0.json`、`data/usage.json` 并提交部署，页面优先读取（所有访客共享，不再各自请求 Google）；浏览器本地再存一份秒开缓存；“刷新数据”按钮可强制重读。
- 注意：页面需通过 http(s) 访问（GitHub Pages 或本地服务器，如 `python -m http.server`）；直接双击 `file://` 打开会因浏览器跨域限制无法读取。
- `.github/workflows/deploy.yml` 仅负责把页面部署到 GitHub Pages，不再生成内容。

- 预览图：GitHub 仓库只保留一张 `preview_screenshot.png`（随版本更新，不留档）；每个版本另存本地 `previews/260810_HHMM.png` 存档（`.gitignore` 忽略，不上传）。

## 战斗机制与计算式

- 新页面：[battle.html · 战斗机制与计算式](https://willieumk.github.io/mementomori-charaPage/battle.html)
- 左侧栏的“战斗机制与计算式”下收纳六章小目录：其他页面默认折叠，进入本页自动展开并随滚动高亮当前章节；点击父项只展开/收起目录，不跳转也不改变正文位置。
- 桌面端侧栏与正文是同一文档流中的左右两栏，共用背景和页面滚动条，侧栏不会单独出现内部滚动条；战斗机制页正文列上限 880px（文字区约 820px），与玉dev原站相近。
- 中文整理自玉dev的[《战斗机制与计算式》](https://tamamo.dev/BattleMechanics)：行动顺序与先手率、伤害公式、命中与暴击、弱化效果赋予、随机攻击选中倾向、Lv100～900 等级常数速查。
- 页面内置**先手率试算**（6×6 随机系数组合矩阵）与**伤害试算**（等级、物理/魔法、穿透、增伤/减伤、属性克制、暴击）；默认值可复现原文 Lv500 示例 `16,219,029`，结算遵循“途中不取整，最后向下取整一次”。
- 公式、示例与等级常数全部内嵌，不依赖数据抓取即可使用；非官方资料，原文与数据版权归原作者所有。

## 分页
- 左侧悬浮标题列导航（桌面常驻，移动端默认收起、点 ☰ 展开）：
  - 侧栏顶部：头像、昵称与等级进入站长的 B 站空间（时间轴的交错 · LV6）；下方可直接点击加入 QQ 群「珂朵莉&MementoMori」（群号 794670182）。
  - `index.html` — charaPage（巅峰使用率统计 & 当期卡池表）
  - `monsters.html` — 推图推关 · 怪物数值查询（主线 Quest 12 章 + 塔 Tower 5 座：无穷/蓝/红/黄/绿）
  - `openpvp.html` — 竞技场与巅峰开盒（Battle League 各世界 / Legend League 世界组排名：队伍出场统计、玩家名过滤、点角色头像开盒看数值·技能·装备·圣装·魔装·符石；默认实时在线加载，可选「预载资源」把图标与主数据文本缓存到浏览器本地）
  - `skill.html` — 角色技能页（点选角色查看：普攻/主动/被动技能、秘仪加成、专属武器、初始数值面板；数据来自官方主数据压缩 `data/skill_*.json`）
  - `battle.html` — 战斗机制与计算式（中文整理自玉dev：行动顺序与先手率、伤害公式、命中与暴击、弱化效果赋予、随机攻击选中倾向、Lv100～900 常数速查；内置离线先手率/伤害试算）
- quest/tower 数据由 GitHub Actions 同一定时抓取并压缩到 `data/quest.json`、`data/tower.json`（只保留查询需要的列）；角色/技能/装备/符石开盒映射存于 `data/pvp_*.json`；角色技能页数据存于 `data/skill_*.json`（由 `skill_gen.py` 读取本地主数据生成）。
