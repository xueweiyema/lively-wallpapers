# Lively Wallpaper 动态壁纸 · 矢量像素格

![Lively Wallpaper](https://img.shields.io/badge/Lively%20Wallpaper-Web%20Wallpaper-2ea44f?style=flat-square)
![Platform](https://img.shields.io/badge/Windows-10%20%2F%2011-0078d4?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

给 **Lively Wallpaper** 用的动态壁纸合集：纯 Canvas 2D **矢量 / 程序化实时渲染**，没有视频、没有位图素材，任意分辨率、任意宽高比、任意高 DPI 都保持锐利。

<p align="center">
  <img src="macintosh/preview.gif" width="49%" alt="Macintosh · 经典像素 预览">
  <img src="pixel-flow/preview.gif" width="49%" alt="Pixel Flow · 像素流 预览">
</p>

| 壁纸 | 成品包 | 一句话 |
| --- | --- | --- |
| **Macintosh · 经典像素** | [`dist/Macintosh.zip`](dist/Macintosh.zip) | 仿 macOS「Macintosh」壁纸：512×342 的 1-bit 位图铺在倾斜的立体像素块上，开机笑脸、图标花园、MacPaint、MacWrite、控制面板、计算器、访达、关机对话框轮番登场 |
| **Pixel Flow · 像素流** | [`dist/PixelFlow.zip`](dist/PixelFlow.zip) | 一条发光的「极光带」在方形像素格上缓慢流过，周围是深色网格与零星闪烁的像素星星 |

---

## 先装 Lively Wallpaper

这两款壁纸是 **Lively Wallpaper 的网页壁纸（Type 1）**，需要先安装 Lively。Lively 是免费开源的 Windows 动态桌面软件，支持 Windows 10 / 11：

- 官网：<https://www.rocksdanister.com/lively/>
- **官方下载（GitHub Releases）**：<https://github.com/lively-community/lively/releases>
- 源码仓库：<https://github.com/lively-community/lively>

## 安装壁纸

1. 下载上表对应的 zip（或在本仓库页面直接点 `dist/Macintosh.zip`、`dist/PixelFlow.zip` 后按下载按钮）。
2. 把 zip **直接拖进 Lively 窗口**，等待导入完成。
3. 在 Lively 壁纸库里点击它即可设为桌面壁纸。
4. 在壁纸库中**右键 → Customise**，可以调整全部参数（Lively 会按每台显示器分别记住你的设置）。

> 也可以直接双击 `macintosh/index.html` 或 `pixel-flow/index.html` 在浏览器里预览，页面上带一个滑杆预览面板，按 `H` 隐藏/显示。
> 把 `index.html` 单文件拖进 Lively 也能用，但会使用代码里写死的默认值且没有自定义菜单；想要完整功能请用 zip。

---

## 一、Macintosh · 经典像素

![Macintosh 预览](macintosh/preview.gif)

![Macintosh 缩略图](macintosh/thumbnail.png)

### Win11动态壁纸

macOS 15 Sequoia 起系统里自带一张叫「Macintosh」的动态壁纸（macOS 26 Tahoe 起保留）：它不是视频，而是把一张 512×342 的 1-bit 位图（Macintosh 电脑的原始屏幕分辨率）实时画成一块块带阴影的小方砖，再用倾斜 45° 的正交相机缓慢推拉摇移，配色跟随系统强调色与深浅外观。

这是**原创复刻**：画面里的每个像素都是脚本现画的（逻辑位图 → 立体瓦片 → 柔和投影 → 渐变背景），没有使用任何 Apple 素材；点阵字体是自绘的 5×7 字体，不是原版 Chicago / Geneva。它复刻的是那种「经典 Mac 屏幕在你桌上慢慢巡航」的观感。

### 八个场景（自动轮播）

| # | 场景 | 时长 | 内容 |
| --- | --- | --- | --- |
| 1 | 开机画面 | 9.2 s | Happy Mac 笑脸先给特写，镜头拉开到「Welcome to Macintosh」整行 |
| 2 | 图标花园 | 12.8 s | 6×4 的 32×32 像素图标阵列：Mac、笑脸、炸弹、软盘、文件夹、废纸篓、文档、时钟、苹果、⌘、硬盘、喇叭；光标巡视并逐个框选 |
| 3 | MacPaint | 15.2 s | 菜单栏 + 双列工具面板 + 6 种图案 + 滚动条；镜头跟着笔尖一笔一画写出连笔「hello」，写完再拉远看全貌 |
| 4 | MacWrite | 13.9 s | 「January 24, 1984 / Dear Macintosh, …」逐字敲出，光标闪烁，最后反白拖选「with ease.」 |
| 5 | 控制面板 | 11.4 s | 三根滑块（Speaker Volume / Mouse Speed / Key Repeat）被光标依次拖动，镜头跟着滑块走 |
| 6 | 计算器 | 10.6 s | 依次按下 1、9、8、4 显示 **1984**，按键按下时反白，最后推进到特写 |
| 7 | 访达 | 12.4 s | 桌面上的 Macintosh HD 与废纸篓；窗口文件列表选中 System → MacPaint；拉开 Special 菜单悬停 Shut Down… |
| 8 | 关机 | 4.0 s | 经典关机确认对话框，光标移到 Shut Down 按钮并按下 |

场景之间用「瓦片擦除」转场：整屏的方砖按对角线方向依次缩到消失再长回来，而不是简单叠化。

### 桌面静止（仿 macOS 的锁屏动 / 桌面静）

macOS 里这张壁纸在锁屏、屏保时播放，回到桌面后只留下静止的一帧。Windows 的锁屏界面由系统独占，Lively 壁纸无法画到锁屏上，所以这里用「桌面静止」模式复刻它的观感，默认开启：

- **静止**：定格在每个场景构图完整的一帧（倾斜的整块 512×342 经典 Mac 屏幕居中浮在渐变背景上），不重绘、不占 GPU。
- **离开后自己动**：无鼠标键盘操作超过「离开后开始轮播」秒数（默认 60 s）后，后台自动恢复连续轮播——对应锁屏 / 屏保期间壁纸一直在动。
- **回到桌面动一下**：一碰鼠标键盘、全屏应用退出、窗口重新可见或从休眠 / 长时间停帧恢复时，切到下一个场景播「唤醒动画时长」（默认 3 s，镜头边演边拉远），播完立刻定格，等下一次离开。
- 想完全保持原版连续轮播，把「播放方式」改成 **连续轮播** 即可。

### 进场动一下后静止（随机）
第三种更省心的玩法：每次进入桌面时，壁纸从随机挑中的一个场景、随机的一段进度开始播放，先动「进场动画时长」（默认 10 s），镜头在最后 1.5 s 拉远到完整构图后定格，之后不再响应鼠标键盘，也不会空闲自动轮播。

- **每次都不一样**：在「自动轮播」下会从 8 个场景里随机选一个作为定格目标，并避开上一次选过的场景；起点由「目标定格帧往前推 introSec 秒」在时间线上循环求得，所以每次进入看到的第一帧、途中经过的场景、最终定格的画面都不同。
- **定格画面**与「桌面静止」模式的定格帧完全一致（倾斜的整屏 512×342 经典 Mac 居中浮在渐变背景上），定格后 0 重绘。
- **何时算「进入桌面」**：壁纸首次加载（Lively 启动 / 开机）、Lively 暂停后恢复（全屏应用退出等）、窗口重新可见、休眠或长时间停帧（> 2.5 s 没有帧）恢复。停帧期间 `introSec` 计墙钟秒数，不受「速度」滑块影响。
- 固定了「场景」时会只在那一个场景里循环播放，最后仍定格在它的完整构图帧；想每次随机请保持「自动轮播」。
- 想更接近 macOS 那种「锁屏一直在动、回桌面动一下」用上面的 **桌面静止**；只想「进桌面先动一会儿然后静止」用这个模式即可。

> 锁屏期间 Lively 壁纸本身是被 Windows 盖住的，你看不到那一段；能看到的「动一下再定格」发生在解锁回到桌面之后。如果 Lively 没有把鼠标事件传进壁纸，静止后就不会再被唤醒轮播，此时用「连续轮播」或按 Lively 的暂停 / 恢复触发唤醒即可。

### 自定义项（Lively 右键 → Customise）

| 键名 | 控件 | 默认 | 范围 | 说明 |
| --- | --- | --- | --- | --- |
| `sceneMode` | 下拉 | 自动轮播 | 自动轮播 / 开机画面 / 图标花园 / MacPaint / MacWrite / 控制面板 / 计算器 / 访达 / 关机 | 固定某个场景时只循环播放它 |
| `motionMode` | 下拉 | 桌面静止 | 连续轮播 / 桌面静止（仿 macOS） / 进场动一下后静止（随机） | 连续轮播 = 一直播放；桌面静止 = 离开时轮播、回到桌面时动一下再定格；进场随机 = 每次进入桌面随机挑场景与起点，先动 introSec 秒再定格 |
| `wakeSec` | 滑块 | 3 s | 1.5–6 s | 回到桌面时「动一下」的时长（仅桌面静止模式） |
| `idleSec` | 滑块 | 60 s | 10–600 s | 无操作多久后恢复连续轮播（仅桌面静止模式） |
| `introSec` | 滑块 | 10 s | 3–60 s | 进入桌面后先动多久再定格（仅进场随机模式；墙钟秒数，定格帧与桌面静止模式相同） |
| `scheme` | 下拉 | 光谱 | 光谱 / 强调色 / 蓝 / 红 / 紫 / 黄 / 深灰 / 灰 / 绿 / 橙 / 随机 | 「光谱」色相缓慢循环，「随机」每个场景换一种颜色，其余为固定色 |
| `darkMode` | 勾选 | 关 | — | 深色外观：背景与瓦片整体压暗（约 30%），更像暗色模式 |
| `contrast` | 滑块 | 20 % | 10–70 % | 墨点瓦片相对背景的深浅；20% 是桌面壁纸的默认克制感，调高更像黑墨 |
| `shadow` | 滑块 | 38 % | 0–80 % | 每块方砖下方柔和投影的峰值不透明度，0 关闭 |
| `zoom` | 滑块 | 100 % | 75–130 % | 整体放大 / 缩小 |
| `speed` | 滑块 | 100 % | 25–300 % | 镜头运动与场景播放速度 |

### 实现要点

- **1-bit 逻辑网格（不是位图素材）**：`Uint8Array(512×342)` 只是「哪些格子有墨」的逻辑坐标网格，和 Macintosh 原机屏幕同尺寸；`pt / rect / frame / line / disc / ring / arc / rrectFill / rrectFrame / pattern` 往里写 0/1；文字是 5×7 点阵字体（A–Z、a–z、0–9 与常用标点，可整数倍放大、可反白）。没有任何图片被栅格化后放大。
- **全矢量绘制 / 任意 DPI**：画布按 `devicePixelRatio` 全量分配物理像素（不截断到 2×）；每个墨点最终都是经相机矩阵变换的矢量正方形，统一装进 `Path2D` 一次性 `fill`，由浏览器按当前设备像素实时光栅化。DPI、窗口尺寸、放大倍率怎么变，都按新的像素网格重算，不会出现位图放大糊边。
- **立体瓦片**：相机是正交投影——先绕 Z 轴滚转 ±22.5°，再绕 X 轴倾斜 45°；每个墨点画成宽 0.9 bit 的正方形，同一个仿射变换一次 `fill(Path2D)` 画完。
- **柔和阴影**：阴影不是模糊滤镜，而是把墨点投到浮点缓冲里做可分离 5 抽头卷积（权重 `0.0351, 0.5828, 1.0, 0.5828, 0.0351`，对应 2.25× 瓦片大小的盒子阴影），再转成同色半透明层贴回画布——每个墨点有自己的一块柔边影子。阴影网格的密度随设备像素自适应（每 bit 2–8 格，约 2–4.5 设备像素一格，细网格上双线性撒点），高 DPI 下阴影同样是平滑渐变。
- **背景**：上下线性渐变（底色向白色混 26%；深色外观混 9%），瓦片颜色 = 底色 × 对比度。
- **转场**：`wipeK(x,y)` 以相机为中心的归一化距离决定每块瓦片当前的缩放比例 `k`，`k` 从 1 渐变到 0 再回来，就得到「方砖波浪式溶解」的擦除效果。
- **省电**：约 30fps 上限，声明 `--pause-event true`；Lively 暂停时不再推进时间，只在参数或窗口尺寸变化时重画一帧。

---

## 二、Pixel Flow · 像素流

![Pixel Flow 预览](pixel-flow/preview.gif)

![Pixel Flow 缩略图](pixel-flow/thumbnail.png)

### 这是什么

整屏被分成 `gridCount` × 比例的方形像素格，一条扭曲的「极光带」在场里缓慢流动，亮处的格子发光、暗处的格子沉入深色网格，附近还有按哈希决定、偶尔闪烁的像素星星。五套手工调校的配色，可选 Bayer 4×4 抖动做复古像素渐变。

### 自定义项（Lively 右键 → Customise）

| 键名 | 控件 | 默认 | 范围 | 说明 |
| --- | --- | --- | --- | --- |
| `gridCount` | 滑块 | 64 | 16–128 | 长边上的格子数量，越大越细密 |
| `cellGap` | 滑块 | 18 | 0–50 % | 格子之间的空隙占格距的比例，0 为无缝 |
| `cornerRound` | 滑块 | 20 | 0–50 | 0 为直角像素块，50 为正圆点 |
| `speed` | 滑块 | 100 | 0–300 % | 极光带流动速度，0 为静止 |
| `brightness` | 滑块 | 100 | 40–160 % | 整体发光强度 |
| `palette` | 下拉 | 极光 | 极光 / 暮色 / 樱 / 星云 / 墨玉 | 五套手工调校的配色 |
| `dither` | 勾选 | 关 | — | Bayer 4×4 有序抖动，复古像素渐变 |
| `vignette` | 勾选 | 开 | — | 暗角，让视线更集中 |

### 实现要点

- **任意分辨率 / 任意 DPI**：长边固定为 `gridCount` 格，短边按屏幕比例四舍五入；列/行均匀铺满整屏，每格始终是正方形，坐标取整到设备像素。画布严格按 `devicePixelRatio` 全量分配物理像素（1.25× / 1.5× / 2× / 3×…都不截断，仅当超过 8K 画布面积时按比例兜底），缩放比例一变就自动重建网格。
- **矢量绘制**：每帧用 Canvas 2D 的 `fillRect` / `roundRect` 按物理像素重绘，不依赖位图素材，放大缩小都重算，不存在缩放模糊。
- **画面构成**：主极光带（余弦 7 次幂的扭曲相位场）+ 一条更细的副带 + 底面微光 + 按格子哈希决定的星点闪烁（约 16% 的格子参与）。星点与网格几何由哈希决定，重绘或改尺寸不会乱跳。
- **省电**：约 30fps 上限；暂停时只在参数或窗口尺寸变化时重绘一帧。速度滑块为 0 时画面完全静止。

---

## 目录结构

```
.
├─ macintosh/                 壁纸一：Macintosh 经典像素
│  ├─ index.html              1-bit 逻辑网格绘制器 + 8 个场景 + 立体像素渲染器 + 预览面板
│  ├─ LivelyInfo.json         壁纸清单（标题、类型、入口、暂停事件）
│  ├─ LivelyProperties.json   自定义项定义
│  ├─ thumbnail.png           缩略图（1920×1080）
│  └─ preview.gif             预览动图（640×360）
├─ pixel-flow/                壁纸二：Pixel Flow 像素流
│  ├─ index.html              渲染核心 + 预览面板（无外部依赖，单文件）
│  ├─ LivelyInfo.json
│  ├─ LivelyProperties.json
│  ├─ thumbnail.png
│  └─ preview.gif
├─ tools/
│  ├─ render_assets.py        无头 Edge 截图 → 生成缩略图 / 预览 GIF
│  └─ build.py                校验清单并打包 dist/*.zip
├─ dist/
│  ├─ Macintosh.zip           拖进 Lively 的成品包
│  └─ PixelFlow.zip
├─ LICENSE
└─ README.md
```

每款壁纸都是单个 `index.html`，无任何外部依赖（没有 CDN、没有字体文件、没有图片素材），离线可用。

## 调试 / 开发

两个 `index.html` 都支持 URL 参数（便于截图验证和调参）：

**Pixel Flow**

- `clean=1` 不显示预览面板；`ui=1` 强制显示面板
- `t=6` 设置动画时间偏移（秒），用于获得确定性画面
- `grid=80&gap=30&round=50&speed=100&bright=100&pal=1&dither=1&novig=1`

**Macintosh**

- `clean=1` 不显示预览面板；`ui=1` 强制显示面板
- `scene=boot|icongarden|macpaint|macwrite|controlpanel|calculator|finder|shutdown` 指定场景（也接受 `scene=3` 这种场景序号）
- `t=8.2` 设置场景内的时间（秒），用于定格某个瞬间（带 `t=` 时默认按连续时间线播放，方便取帧）
- `motion=0|1|2` 播放方式（0 连续轮播，1 桌面静止，2 进场随机动一下后静止）；`wake=3`（唤醒时长秒）；`idle=60`（空闲后恢复轮播秒）；`intro=10`（进场时长秒）；`target=0..7`（仅调试：固定进场的目标场景，跳过随机）
- `scheme=2&dark=1&contrast=20&shadow=38&zoom=100&speed=100`

修改后重新生成资源并打包：

```bash
python tools/render_assets.py              # 全部壁纸；也可加参数只生成一个，如 python tools/render_assets.py macintosh
python tools/build.py                      # 输出 dist/PixelFlow.zip 与 dist/Macintosh.zip（也可只打一个）
```

> `render_assets.py` 需要 Pillow，使用本机 Edge / Chrome 无头截图。Macintosh 的截图需要浏览器开启 GPU 合成（脚本里已去掉 `--disable-gpu`）；纯软件合成下 1280×720 以上会截出黑图，那是无头浏览器的问题，正常桌面浏览器 / Lively 里不受影响。

## 已知边界

- 画面依赖 Lively 注入的 WebView2（Lively 自带运行环境）。
- 修改了 `LivelyProperties.json` 的默认值后，需要重新导入 zip 或在 Lively 中点击 **Restore Default** 才会应用（Lively 使用自己的副本保存用户设置）。
- 多显示器按 Lively 的「每屏独立 / 跨屏 / 复制」布局各自渲染；跨屏（span）时整张壁纸按所有屏幕组成的虚拟桌面自适应。
- Macintosh 壁纸是原创复刻，不含任何 Apple 字体或图像素材；它与 macOS 原版在画面内容（场景、文案、图标造型）上并不逐像素相同。
- Windows 锁屏界面无法显示 Lively 壁纸，「锁屏时动、进桌面后动一下再静止」是用「桌面静止」模式近似：离开 / 空闲后恢复轮播，回到桌面（活动、重新可见、暂停恢复、长停帧恢复）时播一段唤醒动画再定格；锁屏画面本身仍是系统的锁屏图。
- 「进场动一下后静止（随机）」模式的「进入桌面」时机由 Lively 事件推断（首次加载、暂停恢复、重新可见、长停帧恢复），每次都会重新随机目标场景与起点；它只在壁纸可见时播放，不依赖也不影响 Windows 锁屏本身。

## 许可

[MIT](LICENSE)。欢迎提 Issue 或 PR，也可以基于 `index.html` 改出自己的配色和场景。
