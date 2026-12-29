# mementomori-charaPage

メメントモリ（MementoMori）数据站：巅峰使用率与当期卡池、怪物数值查询、竞技场/巅峰开盒、角色技能、音乐室和战斗机制计算式。

在线站：<https://willieumk.github.io/mementomori-charaPage/>

## 页面与功能

| 页面 | 内容 |
| --- | --- |
| [index.html](index.html) | 巅峰使用率统计（18%+ / 13%+ / 3%+ 分组）与 MMT 卡池总览/属性限定记录 |
| [monsters.html](monsters.html) | 推图推关怪物数值查询（主线 Quest 12 章 + 塔 Tower 5 座） |
| [openpvp.html](openpvp.html) | 竞技场与巅峰排名、队伍出场统计、玩家过滤、点角色查看数值/技能/装备/圣装/魔装/符石 |
| [skill.html](skill.html) | 角色技能、秘仪、专武与初始数值面板 |
| [art.html](art.html) | 音乐室：曲库播放列表、进度/音量/播放模式控制与封面 |
| [battle.html](battle.html) | 战斗机制与计算式：先手率/伤害试算、命中暴击、弱化、目标选中倾向、等级常数 |

- 页面为纯前端实现。优先读取仓库 `data/` 下的 JSON 缓存（由 GitHub Actions 定时抓取并提交），浏览器本地再做缓存加速；缓存缺失时部分数据可回退到原始数据源，竞技场排名则实时读取 `api.mentemori.icu`。页面需通过 http(s) 访问（GitHub Pages 或本地服务器，如 `python -m http.server`），直接双击 `file://` 打开会因浏览器跨域限制无法读取。
- 主题：默认「苍林琥珀」，侧栏顶部风格按钮按「苍林琥珀 → 霜白海盐 → 暖纸书卷」循环，选择跨页面、刷新后保持；三套主题覆盖全部 6 个页面，包括弹窗、展开面板、表格、输入框、播放器和移动端抽屉。
- 侧栏：桌面端固定在视口内、不与正文同步滚动；内容超过视口高度时侧栏内部独立滚动，鼠标悬浮侧栏才显示透明细滚动条，移出后隐藏；底部留半页空白，最后一项也能滚到视口中部。桌面端鼠标滚轮在侧栏上只滚侧栏，在正文上只滚正文。移动端使用抽屉式侧栏。
- 宽屏布局：1360px 及以上时正文左贴侧栏，右侧留出与左侧栏等宽（345px）的空白；竞技场展开队伍详情后恢复满宽，收起后恢复右侧留白。
- 页面大标题贴顶（移动端为避让菜单与右上角图标保留顶部间距；音乐播放中出现迷你顶栏时标题会自动让出高度）。
- 右上角提供两个小图标：B 站图标在新窗口打开空间「时间轴的交错」；QQ 图标点击复制反馈群号 `794670182` 并弹出提示；鼠标悬浮或键盘聚焦可查看说明。

## 数据更新与部署

- [.github/workflows/fetch.yml](.github/workflows/fetch.yml)：每天北京时间 4 / 10 / 16 / 22 点（UTC 20 / 02 / 08 / 14 点）以及 push 到 `main` 时运行；抓取 Google Sheets 卡池表/使用率表、官方主数据并压缩为 `data/` 下的 JSON，运行 [skill_gen.py](skill_gen.py)，提交数据缓存并部署到 GitHub Pages。
- [.github/workflows/music.yml](.github/workflows/music.yml)：每 6 小时更新一次曲库，写入 [data/music.json](data/music.json)。
- 页面部署在 `gh-pages` 分支；`.nojekyll` 用于关闭 Jekyll 处理。
- 预览存档仅保存在本地 `previews/`（已在 `.gitignore` 中忽略，不上传 GitHub）；仓库不再保留旧预览截图。

## 战斗机制与计算式

- 左侧栏的“战斗机制与计算式”下收纳六章小目录：其他页面默认折叠，进入本页自动展开并随滚动高亮当前章节；点击父项只展开/收起目录，不跳转也不改变正文位置。
- 中文整理自玉dev的[《战斗机制与计算式》](https://tamamo.dev/BattleMechanics)：行动顺序与先手率、伤害公式、命中与暴击、弱化效果赋予、随机攻击选中倾向、Lv100～900 等级常数速查。
- 页面内置**先手率试算**（6×6 随机系数组合矩阵）与**伤害试算**（等级、物理/魔法、穿透、增伤/减伤、属性克制、暴击）；默认值可复现原文 Lv500 示例 `16,219,029`，结算遵循“途中不取整，最后向下取整一次”。
- 公式、示例与等级常数全部内嵌，不依赖数据抓取即可使用；非官方资料，原文与数据版权归原作者所有。

## 文件目录

```text
mmtm-0-Page-main/
├─ index.html                 巅峰使用率统计 & 当期卡池表
├─ monsters.html              推图推关 · 怪物数值查询
├─ openpvp.html               竞技场与巅峰详情 / 开盒
├─ skill.html                 角色技能页
├─ art.html                   音乐室
├─ battle.html                战斗机制与计算式
├─ theme.css                  三套主题变量与组件配色
├─ theme-switch.js            主题循环切换与持久化
├─ sidebar-layout.css         侧栏、宽屏留白、标题贴顶与滚动条布局
├─ site-widgets.js            右上角 B 站/QQ 图标与侧栏滚轮隔离
├─ player-bar.js              跨页面音乐播放与迷你播放条
├─ battle-nav.js              战斗页目录展开/滚动高亮
├─ icon.png                   站点图标 / 页头图标
├─ cyl.png                    侧栏标题圆柱图标
├─ bili-icon.svg              右上角 B 站图标
├─ qq-icon.svg                右上角 QQ 图标
├─ skill_gen.py               读取本地 MasterData 生成 data/skill_*.json
├─ data/
│  ├─ cache_time.json         数据缓存更新时间
│  ├─ card0.json              MMT 卡池原始表（卡-0）
│  ├─ char_attr.json          角色属性/系数映射
│  ├─ usage.json              巅峰使用率数据
│  ├─ quest.json              主线怪物数值（压缩）
│  ├─ tower.json              塔怪物数值（压缩）
│  ├─ music.json              音乐室曲库
│  ├─ pvp_char.json           竞技场开盒：角色映射
│  ├─ pvp_skill.json          竞技场开盒：技能映射
│  ├─ pvp_equip.json          竞技场开盒：装备映射
│  ├─ pvp_legend.json         竞技场开盒：圣装映射
│  ├─ pvp_matchless.json      竞技场开盒：魔装映射
│  ├─ pvp_sphere.json         竞技场开盒：符石映射
│  ├─ pvp_excl.json           竞技场开盒：专武数据
│  ├─ pvp_quest.json          竞技场开盒：主线关卡映射
│  ├─ skill_char.json         角色技能页：角色
│  ├─ skill_skill.json        角色技能页：技能
│  ├─ skill_coll.json         角色技能页：秘仪
│  ├─ skill_weapon.json       角色技能页：专武
│  └─ skill_stat.json         角色技能页：初始数值系数
├─ tools/
│  └─ build_excl.mjs          本地用 MasterData 重新生成 data/pvp_excl.json
├─ .github/workflows/
│  ├─ fetch.yml               定时抓取数据、提交缓存并部署 Pages
│  └─ music.yml               定时更新音乐列表
├─ .gitignore                 忽略本地预览与交接文档等
├─ .nojekyll                  关闭 GitHub Pages 的 Jekyll 处理
└─ README.md                  项目说明、文件目录与流程图
```

## 流程图与路线图

```mermaid
flowchart LR
  GS[Google Sheets<br/>卡池表 / 使用率表] --> FETCH[.github/workflows/fetch.yml]
  MASTER[官方主数据 / MasterData] --> FETCH
  FETCH --> GEN[skill_gen.py]
  GEN --> DATA[(data/*.json)]
  FETCH --> DATA
  MUSICSRC[音乐源] --> MUSICWF[.github/workflows/music.yml]
  MUSICWF --> DATA
  TOOL[tools/build_excl.mjs<br/>本地维护工具] -.-> DATA
  DATA --> PAGES[6 个前端页面<br/>index / monsters / openpvp / skill / art / battle]
  SHARED[theme.css / theme-switch.js / sidebar-layout.css / site-widgets.js / player-bar.js / battle-nav.js] --> PAGES
  ASSETS[icon.png / cyl.png / bili-icon.svg / qq-icon.svg] --> PAGES
  PAGES --> PAGESWF[.github/workflows/fetch.yml<br/>部署]
  PAGESWF --> ONLINE[GitHub Pages 在线站]
```

### 路线图索引（点击文件名打开对应文件）

**页面入口**

| 文件 | 作用 |
| --- | --- |
| [index.html](index.html) | 巅峰使用率与卡池总览 |
| [monsters.html](monsters.html) | 怪物数值查询 |
| [openpvp.html](openpvp.html) | 竞技场与巅峰开盒 |
| [skill.html](skill.html) | 角色技能页 |
| [art.html](art.html) | 音乐室 |
| [battle.html](battle.html) | 战斗机制与计算式 |

**共享样式与脚本**

| 文件 | 作用 |
| --- | --- |
| [theme.css](theme.css) | 三套主题与各页面组件配色 |
| [theme-switch.js](theme-switch.js) | 主题循环与跨页持久化 |
| [sidebar-layout.css](sidebar-layout.css) | 侧栏布局、右侧留白、标题贴顶、滚动条 |
| [site-widgets.js](site-widgets.js) | 右上角图标、QQ 复制提示、侧栏滚轮隔离 |
| [player-bar.js](player-bar.js) | 跨页面播放与迷你播放条 |
| [battle-nav.js](battle-nav.js) | 战斗目录展开与滚动高亮 |

**图标资源**

| 文件 | 作用 |
| --- | --- |
| [icon.png](icon.png) | 站点/页头图标，也作为默认音乐封面 |
| [cyl.png](cyl.png) | 侧栏标题圆柱图标 |
| [bili-icon.svg](bili-icon.svg) | 右上角 B 站图标 |
| [qq-icon.svg](qq-icon.svg) | 右上角 QQ 图标 |

**数据缓存**

| 文件 | 作用 |
| --- | --- |
| [data/cache_time.json](data/cache_time.json) | 缓存更新时间 |
| [data/card0.json](data/card0.json) | 卡池原始表 |
| [data/char_attr.json](data/char_attr.json) | 角色属性/系数映射 |
| [data/usage.json](data/usage.json) | 使用率数据 |
| [data/quest.json](data/quest.json) | 主线怪物数据 |
| [data/tower.json](data/tower.json) | 塔怪物数据 |
| [data/music.json](data/music.json) | 音乐曲库 |
| [data/pvp_char.json](data/pvp_char.json) | 开盒：角色映射 |
| [data/pvp_skill.json](data/pvp_skill.json) | 开盒：技能映射 |
| [data/pvp_equip.json](data/pvp_equip.json) | 开盒：装备映射 |
| [data/pvp_legend.json](data/pvp_legend.json) | 开盒：圣装映射 |
| [data/pvp_matchless.json](data/pvp_matchless.json) | 开盒：魔装映射 |
| [data/pvp_sphere.json](data/pvp_sphere.json) | 开盒：符石映射 |
| [data/pvp_excl.json](data/pvp_excl.json) | 开盒：专武数据 |
| [data/pvp_quest.json](data/pvp_quest.json) | 开盒：主线关卡映射 |
| [data/skill_char.json](data/skill_char.json) | 技能页：角色数据 |
| [data/skill_skill.json](data/skill_skill.json) | 技能页：技能数据 |
| [data/skill_coll.json](data/skill_coll.json) | 技能页：秘仪数据 |
| [data/skill_weapon.json](data/skill_weapon.json) | 技能页：专武数据 |
| [data/skill_stat.json](data/skill_stat.json) | 技能页：数值系数 |

**自动化与项目文件**

| 文件 | 作用 |
| --- | --- |
| [.github/workflows/fetch.yml](.github/workflows/fetch.yml) | 抓取数据、提交缓存并部署 GitHub Pages |
| [.github/workflows/music.yml](.github/workflows/music.yml) | 定时更新音乐曲库 |
| [skill_gen.py](skill_gen.py) | 生成 `data/skill_*.json` |
| [tools/build_excl.mjs](tools/build_excl.mjs) | 生成 `data/pvp_excl.json` 的本地工具 |
| [.gitignore](.gitignore) | Git 忽略规则 |
| [.nojekyll](.nojekyll) | 关闭 Jekyll 处理 |
| [README.md](README.md) | 项目说明、目录与流程图 |
