# 单源数据模型内容注册中心 (Data Schema Content Registry) 规范文档

> **文件名**：`docs/content_registry_spec.md`  
> **适用版本**：v1.0  
> **关联数据文件**：`lesson.json` / `differentiation.json`  

---

## 目录
1. [概述与核心理念](#一-概述与核心理念)
2. [JSON 顶层全景树状结构](#二-json-顶层全景树状结构)
3. [`shared` 内容注册中心字典规范](#三-shared-内容注册中心字典规范)
   - [3.1 课程身份元数据 (Lesson Identity Metadata)](#31-课程身份元数据-lesson-identity-metadata)
   - [3.2 双切片任务对象 (Faceted Task Objects)](#32-双切片任务对象-faceted-task-objects)
   - [3.3 教学支持与观察表格对象 (Support & Observation Blocks)](#33-教学支持与观察表格对象-support--observation-blocks)
4. [`documents[]` 页面编排规范](#四-documents-页面编排规范)
   - [4.1 文档元数据与视角 (Document Metadata & Audience)](#41-文档元数据与视角-document-metadata--audience)
   - [4.2 结构化章节 `sections[]`](#42-结构化章节-sections)
   - [4.3 `from_shared` 引用与投影机制](#43-from_shared-引用与投影机制)
5. [UI Block 控件库完整类型规范](#五-ui-block-控件库完整类型规范)
6. [完整 JSON 数据结构范例](#六-完整-json-数据结构范例)

---

## 一、 概述与核心理念

在 K-12 自动化备课系统中，`lesson.json`（或分层模式下的 `differentiation.json`）是整个备课包的**单一真实数据源（Single-Source-of-Truth）**。

传统多文档生成方案容易导致教案、讲义、观察表中的题目、标准、答案发生漂移（Drift）。本模型通过将所有教学内容**一次性注册在 `shared` 中**，再由 `documents[]` 数组通过引用拉取并进行投影渲染，确保：

1. **绝对一致性（Zero Drift）**：讲义上的题目与教案中的引导脚本使用完全相同的注册 Key，源头修改一变全变。
2. **多视角切片（Faceted Views）**：教师视角（`audience: "teacher"`）能同时看到教学指南与学生题目；学生视角（`audience: "student"`）只过滤出纯净的学生任务，自动屏蔽教学机密。

---

## 二、 JSON 顶层全景树状结构

```
lesson.json
├── shared                           <--- [1. 内容注册中心]
│   ├── grade                        (字符串：年级信息)
│   ├── subject                      (字符串：学科)
│   ├── duration                     (数值：总时长/分钟)
│   ├── standard_code                (字符串：目标标准代码)
│   ├── standard_text                (字符串：目标标准原文)
│   ├── smps                         (数组：数学实践标准/学科实践)
│   ├── prerequisite_standard        (字符串：前置依赖标准)
│   ├── anchor_task                  (Faceted 对象：引入/锚定任务)
│   ├── p1 ... pN                    (Faceted 对象：各练习题注册项)
│   ├── exit_ticket                  (Faceted 对象：出门考注册项)
│   ├── vocabulary                   (Block 对象：核心词汇表)
│   ├── misconceptions               (Block 对象：常见误区表)
│   ├── look_fors                    (Block 对象：课堂观察要点)
│   └── <自定义 Key>                  (Block 对象/数组：如脚手架、方程衔接表)
│
└── documents[]                      <--- [2. 渲染文档编排数组]
    └── document [0..N]
        ├── id                       (字符串：文档唯一标识，如 lesson_plan)
        ├── audience                 (字符串："teacher" 或 "student")
        ├── eyebrow                  (字符串：眉题)
        ├── title                    (字符串：主标题)
        ├── meta                     (字符串：元信息副标题)
        ├── theme                    (对象：字体与主题设置)
        └── sections[]               (章节数组)
            └── section [0..M]
                ├── heading          (字符串：章节大标题)
                └── blocks[]         (Block 控件数组)
                    └── block
                        ├── type: "from_shared"  (拉取 shared 中的注册项)
                        │   └── key: "p1"
                        └── <或内联其他 Block 控件>
```

---

## 三、 `shared` 内容注册中心字典规范

### 3.1 课程身份元数据 (Lesson Identity Metadata)

用于定义本节课在课程体系中的定位与标准锚定：

| 字段名 | 数据类型 | 必需 | 示例 / 说明 |
| :--- | :--- | :--- | :--- |
| `grade` | String | 是 | `"八年级（初中数学）"` |
| `subject` | String | 是 | `"Mathematics"` 或 `"ELA"` / `"Science"` |
| `duration` | Integer | 是 | `45`（单位：分钟，须等于各阶段时间总和） |
| `standard_code` | String | 是 | `"CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册"` |
| `standard_text` | String | 是 | 课程标准原文全称 |
| `smps` | Array[String] | 否 | `["SMP1 抽象与问题解决", "SMP7 结构利用"]` |
| `prerequisite_standard` | String | 否 | `"7.RP.A.2 (正比例函数 y = kx 的概念与描点)"` |

### 3.2 双切片任务对象 (Faceted Task Objects)

用于注册课堂探究任务（`anchor_task`）、各习题（`p1`~`pN`）及出门考（`exit_ticket`）：

```json
"p1": {
  "teacher": "Case 1（基础基准题）：考查从实际应用中抽象出解析式，识别 k=2, b=6。",
  "student": "1. 某出租车起步价为 6 元（含 2 公里）...",
  "stimulus": [ ... ]
}
```

* **`teacher`（教师切片）**：支持 `String` 或 `Array[String]`。用于写入教师Say-aloud话术、观察重点、预测错误与解题归因。
* **`student`（学生切片）**：支持 `String` 或 `Block` 对象。用于写入学生看到的题目描述。若为 `null`，表示该任务为纯口头任务，不渲染在讲义上。
* **`stimulus`（刺激材料，可选）**：`Array[Block]`，如习题共享的数据表或数轴，渲染在题目描述之前。

### 3.3 教学支持与观察表格对象 (Support & Observation Blocks)

注册在 `shared` 中、可被教案与观察表共用的 Block 结构：

* **`vocabulary`**：核心词汇 Block（类型为 `table`）
* **`misconceptions`**：常见误区表（类型为 `table`，包含“误区表现”、“产生原因”、“教师纠偏策略”）
* **`look_fors`**：观察点列表（类型为 `list`）
* **`scaffolds` / `equation_system_bridge` / `diagnostic_table`**：开发者自定义的分析表格 Block

---

## 四、 `documents[]` 页面编排规范

`documents[]` 数组定义了本备课包将编译导出多少份独立的 Word/HTML 文档。最少包含 3 份（教案、讲义、观察表）。

### 4.1 文档元数据与视角 (Document Metadata & Audience)

```json
{
  "id": "lesson_plan",
  "audience": "teacher",
  "eyebrow": "初中数学教学设计",
  "title": "一次函数的概念、图象与性质（8年级）",
  "meta": "时长: 45分钟 | 课型: 新授课",
  "theme": {
    "font_family": "SimSun",
    "cjk_font_family": "SimSun"
  },
  "sections": [ ... ]
}
```

* **`id`**：文档文件名（如 `lesson_plan` $\to$ 生成 `lesson_plan.docx`）。
* **`audience`**：视角选择（`"teacher"` 或 `"student"`）。
  * 当 `audience = "student"` 时，拉取的 Faceted 对象仅打印 `student` 字段；
  * 当 `audience = "teacher"` 时，拉取的 Faceted 对象同时打印 `teacher` 指南与 `student` 题目。

### 4.2 结构化章节 `sections[]`

每个文档由若干个 Section 组成，每个 Section 渲染为 Word 中的一个大标题及其下方内容：

* **`heading`**：章节大标题（如 `"一、课程概览与标准锚定"`）。
* **`blocks[]`**：包含的 UI Block 控件数组。

### 4.3 `from_shared` 引用与投影机制

用于从 `shared` 注册表中抽取内容：

```json
{"type": "from_shared", "key": "p1", "label": "问题 1"}
```

* **`key`**：引用的 `shared` 中的字典键名。
* **`label`（可选）**：在渲染时添加的前缀编号（如 `"问题 1"`）。

---

## 五、 UI Block 控件库完整类型规范

每个 Block 是一个 JSON 对象，通过 `type` 字段区分其排版类型：

### 1. `callout`（强调框）
* **字段**：`type: "callout"`, `kind: "special" | "student-task" | "teacher-note" | "student-note"`, `label`, `text`
* **用途**：`special` 渲染目标标准；`student-task` 渲染核心探究；`teacher-note` 渲染教师侧记；`student-note` 渲染学生小贴士。

### 2. `phase_header`（教学阶段标题）
* **字段**：`type: "phase_header"`, `name: "1. 创设情境 (Launch)"`, `minutes: 7`
* **用途**：教案中各个教学阶段的带时间计数标题。

### 3. `cards`（多列并行卡片）
* **字段**：`type: "cards"`, `items: [{"title": "Got It", "text": "..."}, ...]`
* **用途**：并发展示 2~4 个平行概念（如出门考三分层评价标准）。

### 4. `table` / `data_table`（数据与对比表格）
* **字段**：`type: "table"`, `headers: [...]` (可选), `rows: [[...], [...]]`
* **用途**：展示词汇表、误区表、数据分析表。

### 5. `fill_table`（学生作图/填空答题表）
* **字段**：`type: "fill_table"`, `headers: [...]`, `blank_rows: 8`, `row_height_pt: 25`
* **用途**：渲染特定行高的空白表格，供学生填写或教师做观察记录。

### 6. `number_line`（数轴控件）
* **字段**：`type: "number_line"`, `min: -5`, `max: 5`, `ticks: 10`, `marks: [...]`
* **用途**：在文档中绘制一维矢量数轴。

### 7. `answer_box`（留白作答框）
* **字段**：`type: "answer_box"`, `height_pt: 90`, `ruled: true | false`
* **用途**：习题下方的作答空间。`ruled: true` 渲染横线；`ruled: false` 渲染空白作图框。根据学段自动计算默认高度。

### 8. `group`（块强绑定容器）
* **字段**：`type: "group"`, `blocks: [...]`
* **用途**：将其中的题目、提示卡与作答框强行绑定在同一页，**防止 Word 在排版时发生题目与答题框跨页断开**。

---

## 六、 完整 JSON 数据结构范例

以下为标准的、可直接交付给渲染引擎编译的完整 JSON 范例：

```json
{
  "shared": {
    "grade": "八年级（初中数学）",
    "subject": "Mathematics",
    "duration": 45,
    "standard_code": "CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册",
    "standard_text": "理解一次函数 y = kx + b (k ≠ 0) 的概念与解析式结构...",
    "smps": ["SMP1 抽象与问题解决", "SMP7 结构利用"],
    "prerequisite_standard": "7.RP.A.2 (正比例函数)",
    
    "anchor_task": {
      "teacher": ["呈现小明步行情境", "引导学生填表并导出 y = 2x + 3"],
      "student": {
        "type": "callout",
        "kind": "student-task",
        "label": "探究情境",
        "text": "小明从 3 km 处出发，以 2 km/h 速度步行..."
      }
    },
    
    "p1": {
      "teacher": "Case 1（基础基准题）：考查 k>0, b>0 抽象",
      "student": "1. 某出租车起步价为 6 元..."
    },
    
    "exit_ticket": {
      "teacher": "Case 5（鉴别性出门考）：考查负分数斜率与非线性函数识别",
      "student": "1. 下列函数中属于一次函数的是..."
    },
    
    "vocabulary": {
      "type": "table",
      "rows": [
        ["**一次函数**", "形如 y = kx + b (k ≠ 0) 的函数..."],
        ["**y 轴截距**", "直线与 y 轴交点的纵坐标 (0, b)..."]
      ]
    },
    
    "misconceptions": {
      "type": "table",
      "headers": ["常见误区表现", "产生原因分析", "教师纠偏策略"],
      "rows": [
        ["误把 b 当作 x 轴交点", "混淆 (0,b) 与 (b,0)", "代入 x=0 验证交点纵坐标"]
      ]
    }
  },
  
  "documents": [
    {
      "id": "lesson_plan",
      "audience": "teacher",
      "eyebrow": "初中数学教学设计",
      "title": "一次函数的概念、图象与性质",
      "meta": "时长: 45分钟 | 课型: 新授课",
      "theme": {
        "font_family": "SimSun",
        "cjk_font_family": "SimSun"
      },
      "sections": [
        {
          "heading": "一、课程概览",
          "blocks": [
            {
              "type": "callout",
              "kind": "special",
              "label": "目标课程标准",
              "text": "CCSS.MATH.CONTENT.8.F.A.3: 理解一次函数 y = kx + b..."
            }
          ]
        },
        {
          "heading": "二、核心词汇与误区",
          "blocks": [
            {"type": "from_shared", "key": "vocabulary"},
            {"type": "from_shared", "key": "misconceptions"}
          ]
        },
        {
          "heading": "三、教学过程",
          "blocks": [
            {"type": "phase_header", "name": "1. 创设情境 (Launch)", "minutes": 7},
            {"type": "from_shared", "key": "anchor_task"},
            {"type": "phase_header", "name": "2. 巩固练习 (Practice)", "minutes": 20},
            {"type": "from_shared", "key": "p1"}
          ]
        }
      ]
    },
    {
      "id": "student_materials",
      "audience": "student",
      "eyebrow": "八年级数学课堂讲义",
      "title": "探究一次函数的概念、图象与性质",
      "meta": "姓名：_________ | 班级：_________ | 日期：_________",
      "sections": [
        {
          "heading": "一、课堂探究",
          "blocks": [
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "anchor_task"},
                {"type": "answer_box", "height_pt": 90}
              ]
            }
          ]
        },
        {
          "heading": "二、巩固练习",
          "blocks": [
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "p1"},
                {"type": "answer_box", "height_pt": 90, "ruled": true}
              ]
            }
          ]
        }
      ]
    }
  ]
}
```

---
*文档规范编制完成，已存归档至 `docs/content_registry_spec.md`。*
