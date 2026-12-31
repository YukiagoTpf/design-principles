---
name: design-principles
description: 视觉设计原理知识树，覆盖版式、层级、字体、中西文混排、配色、照片、表格、图表、示意图和风格定位。在从零设计网页、数据看板、报告、PPT、海报或产品页，美化表格和图表，确定配色与字体，或诊断页面为什么显得乱、挤、平淡、难读、廉价时使用。不用于纯后端代码，也不用于在已有设计系统里照搬组件。
license: MIT
---

# 视觉设计原理

只写原理和数值，不指定风格。风格由内容、受众和媒介决定。

先读下面的主干，再沿树只取用得上的叶子。每片叶子独立成篇，开头写着什么时候读。一次任务通常 4–8 片就够。

## 主干

1. **先排优先级**。定下受众、媒介和唯一的主角，再动手。目的变了，版式就该变。
2. **官网、产品页、海报先想画面，再写代码**。需求没说长什么样时，最先冒出来的多半是"米色底、左边标题、右边圆角产品图"，做什么都是它。从产品本身的数值、单元或规律里找一个能撑满首屏的图形，见 [visual-idea](references/emphasis/visual-idea.md)。
3. **先有秩序，再加变化**。对齐和分组立住后，只让一个主角破格。处处强调等于没有强调。
4. **距离表达关系**：组内 < 条目之间 < 模块之间。
5. **看得清靠明度差，先看见靠鲜艳**。正文、表格、图表先保证前者；整页转灰度就能检查。
6. **颜色乱，多半是明度和纯度在乱**，不是颜色太多。锁住一个色调再换色相。
7. **版式、字体、配色、图像指向同一种气质**。风格不像，通常是其中一项在唱反调。
8. **没有好照片，就用真实内容当主角**：界面、数据、代码、大字。不要用简陋图形冒充照片。
9. **印刷的毫米和磅值不能直接当像素**。比例和规律可以搬，数值以真实渲染为准。

## 从哪里进树

**做新东西**，按要交付的东西起步，再按需要加叶子：

| 要做 | 先读 |
| --- | --- |
| 数据看板、监控 | `medium/web-page` `data/engineering-charts` `data/wide-tables` `color/legibility` |
| 数据报告 | `data/charts` `data/tables` `medium/long-form` `styles/trustworthy` |
| 一张表 | `data/tables`，列多或可交互时加 `data/wide-tables` |
| 开发者工具官网 | `emphasis/visual-idea` `medium/web-page` `image/without-photos` `type/code` |
| 产品官网、落地页 | `emphasis/visual-idea` `styles/typographic` `color/harmony` `medium/web-page` |
| 幻灯片、企划书 | `medium/slides-and-briefs` `emphasis/scale-contrast` `data/charts` |
| 海报、活动主图 | `emphasis/visual-idea` `medium/poster` `emphasis/focal-point` `type/display-titles`，加一片 `styles/` |
| 长文、技术文档 | `medium/long-form` `type/body-text` `type/mixed-scripts` |

**改旧东西**，按症状进 `fix/`，每一行是"症状、根因、改法"，不够再顺着文末链接看原理。

**只查一个点**，直接从下面的树里找。

## 知识树

### layout 版式
- [information-priority](references/layout/information-priority.md)：文案怎么分主次、按什么顺序展开
- [grouping-and-spacing](references/layout/grouping-and-spacing.md)：分组、间距层级、留白放哪
- [alignment-and-grid](references/layout/alignment-and-grid.md)：对齐方式、网格划分与计算
- [margins-and-density](references/layout/margins-and-density.md)：边距、信息密度、图片贴边
- [reading-flow](references/layout/reading-flow.md)：视线路径、重复格式、分隔线
- [balance-and-proportion](references/layout/balance-and-proportion.md)：视觉重量、对称、分栏比例

### emphasis 强调
- [visual-idea](references/emphasis/visual-idea.md)：官网和海报的首屏画面从哪来
- [scale-contrast](references/emphasis/scale-contrast.md)：标题和正文差多大、字级阶梯
- [focal-point](references/emphasis/focal-point.md)：八种制造焦点的办法、按钮放哪
- [expressive-techniques](references/emphasis/expressive-techniques.md)：动感、抠图、质感、减法，以及何时失控

### type 文字
- [choosing-fonts](references/type/choosing-fonts.md)：中西文字体的气质、搭配和数量
- [body-text](references/type/body-text.md)：字号、行长、行高、分栏的数值
- [mixed-scripts](references/type/mixed-scripts.md)：中英混排、字距、标点断行
- [display-titles](references/type/display-titles.md)：大标题、大数字、描边投影
- [code](references/type/code.md)：代码、终端、等宽字体对齐

### color 配色
- [direction](references/color/direction.md)：从感觉找到颜色方向
- [tones](references/color/tones.md)：色调名称和位置对照
- [harmony](references/color/harmony.md)：多种颜色怎么协调
- [legibility](references/color/legibility.md)：对比度、强调色、暗色主题
- [perception](references/color/perception.md)：进退胀缩、多彩页面、视觉疲劳
- [by-audience](references/color/by-audience.md)：各行业和受众的惯例与雷区
- [food-and-brand](references/color/food-and-brand.md)：食品、消费心理、品牌色

### image 图像
- [cropping](references/image/cropping.md)：照片怎么裁、多图怎么摆
- [text-on-image](references/image/text-on-image.md)：照片上放字
- [without-photos](references/image/without-photos.md)：没有照片时的主视觉

### data 信息图
- [tables](references/data/tables.md)：对齐、去线、表头
- [wide-tables](references/data/wide-tables.md)：八列以上、单元格画条、排序筛选、手机看表
- [charts](references/data/charts.md)：柱、饼、折线、堆叠、雷达的画法
- [engineering-charts](references/data/engineering-charts.md)：延迟分位、瀑布图、散点、阈值线、异常标注
- [diagrams](references/data/diagrams.md)：流程、架构、关系图的结构
- [maps](references/data/maps.md)：导视地图

### styles 风格
- [trustworthy](references/styles/trustworthy.md)：可信、清爽、科技、都会
- [premium](references/styles/premium.md)：高级、雅致、纤细，以及为什么显廉价
- [energetic](references/styles/energetic.md)：流行、动感、冲击、机械、华丽、休闲
- [gentle](references/styles/gentle.md)：典雅、成熟、甜美、自然、平静
- [retro-and-regional](references/styles/retro-and-regional.md)：复古、东方、各地域
- [typographic](references/styles/typographic.md)：没有图片时用字、几何和图案撑起页面
- [season-and-age](references/styles/season-and-age.md)：四季、年龄、轻重、绚丽与朴素

### medium 媒介
- [web-page](references/medium/web-page.md)：网页、窄屏、交付前检查
- [poster](references/medium/poster.md)：海报与活动主图
- [slides-and-briefs](references/medium/slides-and-briefs.md)：PPT、打印简报
- [long-form](references/medium/long-form.md)：专题、书籍、技术文档
- [catalog](references/medium/catalog.md)：商品目录与电商
- [logo](references/medium/logo.md)：标志与图标

### fix 排障
- [layout](references/fix/layout.md)：散、挤、空、歪、平淡
- [type](references/fix/type.md)：难读、字距别扭、混排不协调
- [color](references/fix/color.md)：脏、看不清、刺眼
- [image-and-data](references/fix/image-and-data.md)：照片土、表格乱、图表误导
- [mood](references/fix/mood.md)：想要的气质没出来
