---
name: relax-audio-miniprogram
description: 从零构建并上线一个「音频放松类」原生微信小程序（冥想/白噪音/颂钵/ASMR/睡眠/阿尔法波等），包含原生小程序前端、零依赖 Node API 服务、独立 Web 管理后台、封面图与主题图的批量生产、以及不买新域名的上线部署与审核流程。当用户要做一个音频/音乐/白噪音/冥想类小程序、要给小程序配管理后台、要批量生成封面图/主题图、要把小程序部署上线（自有服务器或云托管）时使用本技能。
agent_created: true
---

# 音频放松类微信小程序 · 开发到上线全流程

## 适用场景与产出

用一套可复刻的工程结构，把一个「音频放松」类微信小程序从需求做到线上审核通过。默认技术选型：

| 层 | 选型 | 理由 |
|---|---|---|
| 前端 | 原生微信小程序（WXML/WXSS/JS，无框架） | 包体小、音频 API 直用、审核风险低 |
| 后端 | 单文件零依赖 Node HTTP 服务 + JSON 文件存储 | 不起数据库也能跑，改数据即时生效 |
| 媒体 | 自有静态目录 `/media/{audio,covers,themes}`，全部 webp 除音频 | 省流量、首屏快、可缓存 |
| 后台 | 独立单文件 HTML（`/admin`），浏览器操作 | 不进小程序包，不占审核面 |
| 生产 | 云服务器 + nginx 443 反代 API + 免费证书 | 可控、便宜、HTTPS 合规 |

配置项一律用占位符，落到具体项目时替换：`<APPID>`、`<API_DOMAIN>`、`<SERVER_IP>`、`<IMAGE_API_BASE>`、`<IMAGE_API_KEY>`、`<ADMIN_PASSWORD>`。

## 工作流程

按以下 6 个阶段顺序推进，每阶段结束先验收再进入下一阶段。

### 阶段 0 · 需求定盘（先问清再动手）

一次问清这 6 件事，避免后期返工：

1. **分类与曲目量**：3–5 个分类，每类 20–80 首；确认音频文件所在目录与格式（mp3/m4a/flac）。
2. **素材来源与授权**：用户自有/已购/公共领域。提醒用户确认可商用授权，审核可能要求说明来源。
3. **视觉气质**：放松类统一走「护眼、低饱和、无强刺激」——暖米色/雾绿/夜空蓝/奶咖四种方向，浅色底 + 低对比强调色，不用高饱和渐变与弹跳动画。
4. **是否需要风格切换**：不切换则固定一套配色；切换则用「4 套主题 token + CSS 变量」实现整套换肤（见 `references/02-frontend-patterns.md`）。
5. **是否需要管理后台**：需要则默认给独立 Web 后台（分类增删改、曲目增删改、拖拽排序、上传音频、上传封面、播放统计、改密码）。
6. **上线方式**：自有服务器 / 云托管 / 仅体验版。**只需体验版时不买域名也能跑**；正式发布才必须 HTTPS 域名并进白名单。

### 阶段 1 · 素材工程（一次做完，后面省事）

1. **每首一条记录，不要复制粘贴手写**：写一个可重入的导入脚本（幂等，按文件名 hash 或已有 id 去重），从音频目录批量生成 `db.json`：`id / categoryId / title / duration（解析音频文件头或解码计算）/ file / cover / order`。
2. **唯一封面图**：每首曲目一张独立封面。两种来源：
   - 批量走文生图接口（提示词模板见 `references/02-frontend-patterns.md` 的封面生成规范），并发 3–5，失败重试，已存在则跳过（断点续跑）。
   - 无接口时用程序化生成（渐变 + 主题色 + 文字），保证每张不重复。
3. **统一转 webp**：图片全部转 webp（封面 300–400px 宽，主题大图 720–1080px 宽，缩略 200px），音频不动。转换脚本直接复用 `scripts/convert_webp.js`，并把 `db.json` 内路径同步替换，旧图删除。
4. **额外素材**：小程序图标、4 张主题背景图、每个主题一张耳机头像（切换主题时头像跟着换，是成本极低的记忆点）。
5. 素材落位约定：音频 `/media/audio/<trackId>.mp3`，封面 `/media/covers/<trackId>.webp`，分类头图 `/media/covers/cat-<id>.webp`，主题 `/media/themes/<themeId>.webp`。

### 阶段 2 · 后端与后台（数据先行，前端后接）

1. **单文件 Node 服务**（`server/server.js`，只用内置 `http/fs/path/url`，不要 express）。职责：
   - 静态分发 `/media/*`（必须支持 `Range` 请求，否则音频拖动与部分机型播放失败）
   - `GET /api/catalog`：一次返回 `settings + categories + tracks`（一次网络往返，懒加载只靠前端分段）
   - `POST /api/events/play`：播放上报，写 `history.json` 供后台看
   - `/api/admin/*`：登录、分类/曲目 CRUD、上传、总览、设置、历史
   - `/admin`：返回单文件 HTML 后台
   - 健康检查 `/api/health`
   - 路由与字段契约见 `references/01-architecture.md`
2. **存储用 JSON 文件 + 内存缓存**：启动读入内存，写操作先写临时文件再 `rename`（原子替换），避免写坏。
3. **Web 后台**（`server/admin/index.html` 单文件，零构建）：
   - 登录态用 `HttpOnly` Cookie + 随机 token，服务端内存保存；所有写接口都校验。
   - 列表页直接改字段、上下移动排序、删除前二次确认；上传用前端 canvas 压缩并转 webp 再提交。
   - 「AI 生成封面」按钮依赖图片接口：**接口只在本地/内网可达时，线上要隐藏该按钮或用「上传封面」替代**，不要让线上报错。
   - 细节见 `references/03-admin.md`。

### 阶段 3 · 原生小程序前端

页面只保留 3 个，结构越少审核越顺：

| 页面 | 职责 | 关键点 |
|---|---|---|
| `pages/index/index` | 首页 | 耳机头像（随主题切换）、主题背景 + 遮罩渐变、今日推荐（手动左右滑切，滑到哪首就播哪首）、3 个「懒加载」栏目（滚动/翻页分批渲染，营造曲库很大） |
| `pages/category/category` | 分类页 | 头图卡 + 「播放全部」「随机听」+ 榜单式曲目列表 + 底部悬浮播放条 |
| `pages/player/player` | 播放页 | 按 `category.playerStyle` 切换动态样式：`disc` 旋转唱片 / `mind` 发光环形进度（`conic-gradient` 百分比进度） |

- **全局配置放在 `utils/config.js`**：`MODE`、`TARGET`、`BASE_URL`、`APP_NAME`，并保留 `process.env` 覆盖能力供本地预览脚本注入，避免改地址时到处改代码。
- **请求封装 `utils/api.js`**：统一拼 `mediaUrl()`（相对路径 `/media/...` 转绝对地址）、统一错误提示、统一 `reportPlay()`。
- **播放管理 `utils/player.js`**：单例 `BackgroundAudioManager`，`setTrack()` 切歌、进度回调、出错自动下一首，页面卸载不打断。
- **主题系统 `utils/theme.js`**：4 套 token（`bg/bg2/ink/inkSoft/accent/card/image/thumb/avatar/scrim/isDark`），`varsOf()` 转成内联 CSS 变量串，页面根节点 `style="{{themeVars}}"`，WXSS 全用 `var(--xxx)`。切换方式：按钮 + 首页下拉手势轮播，切换时 `setStorage` 记住并同步换头像。
- **播放器样式按分类走**：`catalog` 返回的 `playerStyle` 决定播放页模板分支，新增玩法只加分支不改主流程。
- **性能**：图片全 webp 且给 `mode="aspectFill"` 与懒加载；首页栏目分批 setData；不在 `onShow` 重拉全量数据（有缓存用缓存）。
- 代码模板与提示词见 `references/02-frontend-patterns.md`。

### 阶段 4 · 本地预览与验收（不开开发者工具也能自查）

1. 自写一个最小 WXML→HTML 渲染器 + 截图脚本（puppeteer 或等价方案），把小程序页面渲染成 HTML 截图。
2. 目的：改样式后 10 秒看到效果，不用每次打开开发者工具。
3. **必须覆盖的验收项**：
   - 首页 4 套主题各截一张，检查对比度（正文与背景 ≥ 4.5:1）
   - 分类页可返回首页（返回按钮逻辑用 `getCurrentPages()` 兜底，别只靠 `navigateBack`）
   - 播放页 `disc` 与 `mind` 两种分支都能渲染出进度
   - 接口 `GET /api/catalog` 返回 200 且分类数、曲目数正确；音频 `Range` 返回 206
4. 渲染器常见问题：`rpx` 换算、CSS 变量注入、`swiper/swiper-item` 要转成横向布局，否则截图跟真机差很多。

### 阶段 5 · 部署上线

1. 服务器准备：Node 16+、nginx 1.22+、静态目录 `/www/wwwroot/.../sound/media`。
2. 上传：代码 + `db.json` + `media/`；`media` 体积大（数百 MB）用 `rsync`/`scp` 传目录，不要打进 git。
3. 进程守护：`systemd`（模板 `assets/templates/sound-api.service`）或 pm2，开机自启，崩了自动重启。
4. nginx：443 监听，`/` 反代 API 端口，静态 `/media` 可直接由 nginx serve（更快，支持 Range）；HTTP 自动跳 HTTPS。配置模板见 `assets/templates/nginx-api.conf`。
5. 证书：用 acme.sh / certbot 签免费证书，自动续期。**注意**：部分 CA 拒签 ec-256，改 `--keylength ec-384` 即可；安装脚本被网络劫持时从 GitHub raw 下载。
6. 域名：优先在**已有备案的主域名下开二级子域名**并单独签证书——不必为新域名重新走备案；确认小程序白名单与该子域名一致。
7. 小程序后台配置：`request` 与 `downloadFile` 合法域名都加上 `https://<API_DOMAIN>`；**开发版可以勾「不校验合法域名」，但体验版/正式版必须白名单齐全**。
8. 提交审核：版本号 `1.0.0`，服务类目选最保守的「工具 → 效率」类，备案与服务名称不要用容易触发驳回的行业词（如"音频""医疗""疗愈"），侧重"素材整理/学习笔记/效率工具"。

### 阶段 6 · 交接与待办清单

上线前逐项打勾：

- [ ] `/api/catalog` 200，分类/曲目数符合预期，`playerStyle` 正确
- [ ] 音频 Range 206，暂停/拖动/后台播放正常
- [ ] 所有封面、主题图、头像都是 webp 且线上 200
- [ ] `/admin` 能登录，能新增分类、改曲目、传封面、看播放记录
- [ ] 四套主题切换头像跟着变，刷新后保持
- [ ] 平台侧：AppID 已配、白名单已加、隐私协议已勾选、备案已通过、类目已选
- [ ] **前端改动必须重新上传并提审才生效；后台/接口改动实时生效**——向用户说清这条，避免"改了看不到"

## 关键设计原则

- **放松产品的界面审美**：留白多、圆角大、阴影淡、色彩低饱和；文字可读性优先于装饰；深色主题单独设计而不是简单反色。
- **数据只信服务端**：小程序不内置曲库 JSON（内置会增加包体且改数据要重审），一切走接口。
- **一次网络往返**：`catalog` 合并返回，懒加载交给前端分批渲染。
- **能降级就降级**：AI 图接口不可达时用上传或程序化生成兜底；云托管不可用时用自有服务器兜底。
- **信息隔离**：不把服务器账号、密钥、后台密码、AppID 写进给第三方看的文档或技能里；代码内一律读环境变量或配置占位符。

## 常见坑速查

| 现象 | 原因 | 处理 |
|---|---|---|
| 音频拖不动 / 部分机型不播 | 静态服务不支持 `Range`，返回 200 全量 | 补 `Accept-Ranges` 与 206 分片响应，或交给 nginx 直出 |
| 小程序报「不在合法域名列表」 | 只用开发版「不校验」在测，正式版没配白名单 | `request` + `downloadFile` 都加域名，确认是 https 且证书有效 |
| 「宿主属性尚未确认」/ 操作无响应 | 开发者工具以游客身份登录 | 用管理员微信扫码登录 |
| 分类页回不到首页 | 绝对定位头图盖住导航，或页面栈只有一层时 `navigateBack` 失败 | 头图改文档流卡片；返回用 `getCurrentPages()` 判断栈深后 `reLaunch` |
| CSS 变量在预览里不生效 | 渲染器把 `.page {` 误替换成 `body{` 导致变量挂错节点 | 只替换整行匹配，变量注入到容器而非 body |
| 证书签发失败 | CA 拒签 ec-256 或安装脚本拿到的是重定向页 | 改 `ec-384`，脚本从原始仓库下载 |
| nginx 启动报 `"location" directive is not allowed here` | include 文件被通配加载到了 http 块而非 server 块 | 把 location 片段移出自动通配目录 |
| AI 生图线上报错 | 图片接口只在内网可达 | 线上隐藏按钮，改用上传封面 |
| 页面预览正常、真机 404 | config 默认指向线上但线上未部署 / 或反之 | 用 `process.env` 覆盖目标环境，并分别验证两种环境 |
| 备案/审核被驳回 | 未接核实电话、服务名称含敏感行业词、类目选错 | 接听电话，改名换类目重提 |

更完整的踩坑记录见 `references/05-pitfalls.md`。

## 资源索引

- `references/01-architecture.md` — 目录结构、数据模型、API 契约（接口表 + 字段说明）
- `references/02-frontend-patterns.md` — 主题 token、页面结构、播放器双样式、封面提示词模板、预览渲染要点
- `references/03-admin.md` — 零依赖 Node 服务实现要点、单文件 Web 后台安全与交互
- `references/04-deploy-launch.md` — 服务器部署、nginx、证书、白名单、提审材料
- `references/05-pitfalls.md` — 按阶段整理的踩坑与修复
- `scripts/convert_webp.js` — 批量转 webp 并同步更新 `db.json`（需 `sharp`）
- `assets/templates/nginx-api.conf` — nginx 反代 + 静态媒体 + Range 模板
- `assets/templates/sound-api.service` — systemd 守护模板
- `assets/templates/db.schema.json` — `db.json` 结构示例
