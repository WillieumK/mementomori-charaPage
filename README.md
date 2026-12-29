# mementomori-charaPage

メメントモリ（MementoMori）数据站：巅峰使用率与当期卡池、怪物数值查询、竞技场/巅峰开盒、角色技能、音乐室和战斗机制计算式。

在线站：<https://willieumk.github.io/mementomori-charaPage/>

## 页面与功能

| 页面 | 内容 |
| --- | --- |
| [index.html](index.html) | 巅峰使用率统计（18%+ / 13%+ / 3%+ 分组）、MMT 卡池总览/当前卡池秘仪/属性限定记录 |
| [monsters.html](monsters.html) | 推图推关怪物数值查询（主线 Quest 12 章 + 塔 Tower 5 座） |
| [openpvp.html](openpvp.html) | 竞技场与巅峰排名、队伍出场统计、玩家名/角色名过滤（不依赖角色名可见）、排名队伍头像默认只显示图标且名字不占位、图片加载失败时在头像框内显示角色名、点角色查看数值/技能/装备/圣装/魔装/符石；装备稀有度边框与文字颜色在浅色主题按 Edge「Maintenance Mori Helper」用户脚本的 D~LR 原色显示，深色主题使用提亮的同色系保证可见 |
| [skill.html](skill.html) | 角色技能、秘仪、专武与初始数值面板；专武强化描述按“强化对应技能”并入相应主动/被动技能行（不单独占一行、不标注专武名，已有描述不重复），默认显示最新新增角色，自动过滤未翻译的技能占位文本，并对 `DescriptionKey` 为 `*` 的 Ex2 描述按 SkillId+OrderNumber 回退读取本地化译文 |
| [art.html](art.html) | 音乐室：曲库播放列表、进度/音量/播放模式控制与封面 |
| [battle.html](battle.html) | 战斗机制与计算式：先手率/伤害试算、命中暴击、弱化、目标选中倾向、等级常数 |

- 页面为纯前端实现。优先读取仓库 `data/` 下的 JSON 缓存（由 GitHub Actions 定时抓取并提交），浏览器本地再做缓存加速；缓存缺失时部分数据可回退到原始数据源，竞技场排名则实时读取 `api.mentemori.icu`。页面需通过 http(s) 访问（GitHub Pages 或本地服务器，如 `python -m http.server`），直接双击 `file://` 打开会因浏览器跨域限制无法读取。
- 主题：默认「苍林琥珀」，侧栏顶部风格按钮按「苍林琥珀 → 霜白海盐 → 暖纸书卷」循环，选择跨页面、刷新后保持；三套主题覆盖全部 6 个页面，包括弹窗、展开面板、表格、输入框、播放器和移动端抽屉。
- 侧栏：桌面端固定在视口内、不与正文同步滚动；内容超过视口高度时侧栏内部独立滚动，鼠标悬浮侧栏才显示透明细滚动条，移出后隐藏；底部留半页空白，最后一项也能滚到视口中部。桌面端鼠标滚轮在侧栏上只滚侧栏，在正文上只滚正文。移动端使用抽屉式侧栏。侧栏的展开/收起状态与滚动位置会记忆，跳转页面后保持不变。
- 宽屏布局：1360px 及以上时正文左贴侧栏，右侧留出与左侧栏等宽（345px）的空白；竞技场展开队伍详情后恢复满宽，收起后恢复右侧留白。
- 页面大标题贴顶（移动端为避让菜单与右上角图标保留顶部间距；音乐播放中出现迷你顶栏时标题会自动让出高度）。
- 右上角提供两个小图标：B 站图标在新窗口打开空间「时间轴的交错」；QQ 图标点击复制反馈群号 `794670182` 并弹出提示；鼠标悬浮或键盘聚焦可查看说明。

## 网址规则

- 页面地址不带 `.html`：`/index`、`/monsters`、`/openpvp`、`/skill`、`/art`、`/battle`。
- 首页分成三页：`/index?page=1` 显示巅峰使用率；`/index?page=2` 显示当前卡池总览与当前卡池秘仪；`/index?page=3` 显示属性轮档记录。根地址 `/` 默认显示 `page=1`。
- 音乐室曲目使用从 1 开始的序号：`/art?id=1`、`/art?id=2` …… 对应 `data/music.json` 的曲库顺序；旧 `#chrXXXXXX` 链接仍可兼容跳转。无 `id` 时继续上次曲目或默认第 1 首。
- 战斗机制页章节锚点：`/battle#bm-order`、`#bm-damage`、`#bm-hit`、`#bm-debuff`、`#bm-target`、`#bm-constants`。
- 本地用 `python -m http.server` 预览时服务器不支持无扩展名映射，可改访问对应 `.html` 文件（带同样的查询参数）测试；GitHub Pages 线上直接使用上面的无 `.html` 地址。

## 数据更新与部署

- [.github/workflows/fetch.yml](.github/workflows/fetch.yml)：每天北京时间 4 / 10 / 16 / 22 点（UTC 20 / 02 / 08 / 14 点）以及 push 到 `main` 时运行；抓取 Google Sheets 卡池表/使用率表、官方主数据并压缩为 `data/` 下的 JSON，运行 [skill_gen.py](skill_gen.py) 与 [pools_gen.py](pools_gen.py)，提交数据缓存并部署到 GitHub Pages。
- 首页“MMT 卡池 · 最新总览”中的新角色 / 新复刻 / 新星辰使用 [data/current_pools.json](data/current_pools.json)，其后的“当前卡池秘仪”使用 [data/current_collections.json](data/current_collections.json)（均由 [pools_gen.py](pools_gen.py) 从官方 MasterData 生成）；秘仪表第一列显示秘仪名，按“每个角色 × 每条秘仪”一行展示，第一个头像固定为当前卡池角色，其余头像为解锁该秘仪所需角色。页面显示的角色名以卡-0 表格为准。
- [.github/workflows/music.yml](.github/workflows/music.yml)：每 6 小时更新一次曲库，写入 [data/music.json](data/music.json)。
- 页面部署在 `gh-pages` 分支；`.nojekyll` 用于关闭 Jekyll 处理。
- 旧预览截图已清理；后续如需本地预览，可重新生成到 `previews/`（已在 `.gitignore` 中忽略，不上传 GitHub）。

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
├─ pools_gen.py               从 MasterData 生成首页当前卡池与秘仪数据
├─ data/
│  ├─ cache_time.json         数据缓存更新时间
│  ├─ current_pools.json      当前新角色/新复刻/新星辰（官方 MasterData）
│  ├─ current_collections.json 当前卡池秘仪属性矩阵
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

下表同时标注每个文件主要编辑/改动区域；改配色优先改 `theme.css`，不要在页面内硬编码。

**页面入口**

| 文件 | 作用 | 主要编辑/改动区域 |
| --- | --- | --- |
| [index.html](index.html) | 巅峰使用率与卡池总览 | 页面结构在 `<body>` 的三张 `section.card`；数据常量与加载/刷新逻辑在底部 `<script>` |
| [monsters.html](monsters.html) | 怪物数值查询 | 查询条件 `.toolbar/.qrow`；结果表与筛选/渲染逻辑在 `<body>` 和底部 `<script>` |
| [openpvp.html](openpvp.html) | 竞技场与巅峰开盒 | 查询/统计/排名在 `<body>`；开盒在 `openChar()`/`renderCharBody()`；展开满宽样式找 `#sec-rank.split` |
| [skill.html](skill.html) | 角色技能页 | 顶部 `.tabs` 与四个 `.tab-pane`；各面板渲染在 `renderSkills/renderColl/renderWeapon/renderStat()` |
| [art.html](art.html) | 音乐室 | 完整播放器在 `#player-root`；页面专用样式在顶部 `<style>`；播放行为主要由 `player-bar.js` 提供 |
| [battle.html](battle.html) | 战斗机制与计算式 | 六章正文找 `section#bm-order` 等；试算面板与逻辑在 `<body>` 后半部和底部 `<script>` |

**共享样式与脚本**

| 文件 | 作用 | 主要编辑/改动区域 |
| --- | --- | --- |
| [theme.css](theme.css) | 三套主题与各页面组件配色 | 文件开头三个 `html[data-theme]` 变量块；后面按侧栏/表格/竞技场/技能/战斗/音乐室分区覆盖 |
| [theme-switch.js](theme-switch.js) | 主题循环与跨页持久化 | 顶部 `THEMES`、`KEY`；切换/保存逻辑在 `paint()`/`bind()` |
| [sidebar-layout.css](sidebar-layout.css) | 侧栏布局、右侧留白、标题贴顶、滚动条 | 桌面布局在 `@media (min-width:769px)`；右侧 345px 留白在 `min-width:1360px`；滚动条在 `.side::-webkit-scrollbar*` |
| [site-widgets.js](site-widgets.js) | 右上角图标、QQ 复制提示、侧栏滚轮隔离、侧栏状态记忆 | 顶部 `GROUP`/`BILI_URL`；`initSideState()` 管开合与滚动位置记忆；`initSideWheel()` 管滚轮；`init()` 注入图标与提示 |
| [player-bar.js](player-bar.js) | 跨页面播放与迷你播放条 | 曲库与状态在文件顶部；迷你顶栏在 `buildBar()/refreshBar()`；播放控制与封面可视化在下半部 |
| [battle-nav.js](battle-nav.js) | 战斗目录展开与滚动高亮 | 侧栏目录按钮展开/收起与当前章节高亮 |

**图标资源**

| 文件 | 作用 | 主要编辑/改动区域 |
| --- | --- | --- |
| [icon.png](icon.png) | 站点/页头图标，也作为默认音乐封面 | 替换图片即可；引用在页面 `<link rel="icon">`、页头 `<img>` 与 `player-bar.js` 默认封面 |
| [cyl.png](cyl.png) | 侧栏标题圆柱图标 | 侧栏 `.side-title .cyl` 的 CSS `mask` 图，替换时保持文件名 |
| [bili-icon.svg](bili-icon.svg) | 右上角 B 站图标 | `site-widgets.js` 注入；跳转地址在 `BILI_URL` |
| [qq-icon.svg](qq-icon.svg) | 右上角 QQ 图标 | `site-widgets.js` 注入；群号在 `GROUP` |

**数据缓存**

| 文件 | 作用 | 主要编辑/改动区域 |
| --- | --- | --- |
| [data/cache_time.json](data/cache_time.json) | 缓存更新时间 | 由 `fetch.yml` 写入，无需手改 |
| [data/current_pools.json](data/current_pools.json) | 当前新角色/新复刻/新星辰 | 由 `pools_gen.py` 生成（规则同 MementoPPT）；`index.html` 优先读取 |
| [data/current_collections.json](data/current_collections.json) | 当前卡池秘仪属性矩阵 | 由 `pools_gen.py` 生成（规则同秘仪属性表.py）；`index.html` 读取并按表格角色名显示 |
| [data/card0.json](data/card0.json) | 卡池原始表 | 由 `fetch.yml` 抓取 Google Sheets；页面读 `DATA_CARD0` |
| [data/char_attr.json](data/char_attr.json) | 角色属性/系数映射 | 由 `fetch.yml` 生成；页面读 `DATA_CHAR_ATTR` |
| [data/usage.json](data/usage.json) | 使用率数据 | 由 `fetch.yml` 抓取 Google Sheets；页面读 `DATA_USAGE` |
| [data/quest.json](data/quest.json) | 主线怪物数据 | 由 `fetch.yml` 从官方主数据压缩生成；`monsters.html`/`openpvp.html` 读取 |
| [data/tower.json](data/tower.json) | 塔怪物数据 | 由 `fetch.yml` 从官方主数据压缩生成；`monsters.html` 读取 |
| [data/music.json](data/music.json) | 音乐曲库 | 由 `music.yml` 定时更新；`player-bar.js` 读取 |
| [data/pvp_char.json](data/pvp_char.json) | 开盒：角色映射 | 由 `fetch.yml` 生成；`openpvp.html` 开盒加载 |
| [data/pvp_skill.json](data/pvp_skill.json) | 开盒：技能映射 | 由 `fetch.yml` 生成；`openpvp.html` 开盒加载 |
| [data/pvp_equip.json](data/pvp_equip.json) | 开盒：装备映射 | 由 `fetch.yml` 生成；`openpvp.html` 开盒加载 |
| [data/pvp_legend.json](data/pvp_legend.json) | 开盒：圣装映射 | 由 `fetch.yml` 生成；`openpvp.html` 开盒加载 |
| [data/pvp_matchless.json](data/pvp_matchless.json) | 开盒：魔装映射 | 由 `fetch.yml` 生成；`openpvp.html` 开盒加载 |
| [data/pvp_sphere.json](data/pvp_sphere.json) | 开盒：符石映射 | 由 `fetch.yml` 生成；`openpvp.html` 开盒加载 |
| [data/pvp_excl.json](data/pvp_excl.json) | 开盒：专武数据 | 由 `fetch.yml` 或 `tools/build_excl.mjs` 生成；`openpvp.html` 读取 |
| [data/pvp_quest.json](data/pvp_quest.json) | 开盒：主线关卡映射 | 由 `fetch.yml` 生成；`openpvp.html` 读取 |
| [data/skill_char.json](data/skill_char.json) | 技能页：角色数据 | 由 `skill_gen.py` 生成；`skill.html` 读取；改主数据后重跑生成 |
| [data/skill_skill.json](data/skill_skill.json) | 技能页：技能数据 | 由 `skill_gen.py` 生成；`skill.html` 读取 |
| [data/skill_coll.json](data/skill_coll.json) | 技能页：秘仪数据 | 由 `skill_gen.py` 生成；`skill.html` 读取 |
| [data/skill_weapon.json](data/skill_weapon.json) | 技能页：专武数据 | 由 `skill_gen.py` 生成；`skill.html` 读取 |
| [data/skill_stat.json](data/skill_stat.json) | 技能页：数值系数 | 由 `skill_gen.py` 生成；`skill.html` 读取 |

**自动化与项目文件**

| 文件 | 作用 | 主要编辑/改动区域 |
| --- | --- | --- |
| [.github/workflows/fetch.yml](.github/workflows/fetch.yml) | 抓取数据、提交缓存并部署 GitHub Pages | `on.schedule` 改定时；按 `name` 分步改各抓取/生成步骤；部署步骤在末尾 |
| [.github/workflows/music.yml](.github/workflows/music.yml) | 定时更新音乐曲库 | `on.schedule` 改定时；“生成音乐列表”步骤改曲库来源与输出 |
| [skill_gen.py](skill_gen.py) | 生成 `data/skill_*.json` | 顶部 `MASTER_DIR`/`OUT_DIR`；下方各映射生成函数与输出字段 |
| [pools_gen.py](pools_gen.py) | 生成 `data/current_pools.json` 与 `data/current_collections.json` | 顶部 `MASTER_DIR`/`OUT`；下方新角色、复刻、星辰及“角色 × 每条秘仪”的头像/属性规则 |
| [tools/build_excl.mjs](tools/build_excl.mjs) | 生成 `data/pvp_excl.json` 的本地工具 | 顶部注释有用法；脚本内是各主数据表到输出字段的映射 |
| [.gitignore](.gitignore) | Git 忽略规则 | 新增本地临时文件/预览目录时在此追加 |
| [.nojekyll](.nojekyll) | 关闭 Jekyll 处理 | 空文件，保持存在即可 |
| [README.md](README.md) | 项目说明、目录与流程图 | 增删文件后同步更新“文件目录”“路线图索引”两节 |
