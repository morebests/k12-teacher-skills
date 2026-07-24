# K-12 智能备课与差异化教学系统架构与设计分析文档

> **版本**：v1.4  
> **适用对象**：开发者、系统架构师、教育技术专家  
> **项目根目录**：`/Users/libo/Mathematics/k12-teaching`  

---

## 目录
1. [系统定位与核心设计哲学](#一-系统定位与核心设计哲学)
2. [系统整体架构与组件交互](#二-系统整体架构与组件交互)
3. [单源数据驱动机制与数据模型](#三-单源数据驱动机制与数据模型)
4. [两大核心 Skill 深度解析](#四-两大核心-skill-深度解析)
5. [融入的教育学与认知心理学理论](#五-融入的教育学与认知心理学理论)
6. [知识图谱 (Knowledge Graph) 接口与数据访问层](#六-知识图谱-knowledge-graph-接口与数据访问层)
7. [静态脚本排版引擎设计](#七-静态脚本排版引擎设计)
8. [`scratch/` 运行期即时生成脚本机制 (On-Demand Execution Engine)](#八-scratch-运行期即时生成脚本机制-on-demand-execution-engine)
9. [版权护栏与安全防御设计](#九-版权护栏与安全防御设计)
10. [函数图像绘制能力的局限性分析与未来架构演进方案](#十-函数图像绘制能力的局限性分析与未来架构演进方案)

---

## 一、 系统定位与核心设计哲学

本系统是面向 K-12 领域的智能备课与自动化教学设计系统，旨在协助教师快速生成符合国家/地方课程标准、融合现代教育学理论、包含高质量学生练习与课堂观察工具的**可编辑 Word 备课包**。

系统包含两大核心能力模块（Skills）：
1. **`k12-lesson-planning`（0 到 1 新建课备课包生成）**：从无到有规划一节完整的高质量课时，包含教案、学生练习讲义与课堂观察表。
2. **`k12-lesson-differentiation`（1 到 N 差异化分层改编）**：针对已有课案，依据学力水平分层适配生成 1 份教师分层方案与 3 份（Group A/B/C）学生独立讲义。

### 核心设计哲学（Core Design Principles）
* **教学法代码化（Pedagogy-in-Code）**：将 Tomlinson 分层理论、UDL 通用学习设计、IM 探究弧线等教育学理论嵌入 Agent 的状态机与约束中，而非依赖自由文本生成。
* **单源数据驱动（Single-Source-of-Truth）**：教案、讲义、观察表统一由一份结构化数据（`lesson.json` / `differentiation.json`）渲染，彻底杜绝多文档间的数据漂移（Drift）。
* **业务逻辑与渲染呈现解耦**：Agent 专注生成强约束的 JSON 数据结构，由独立的 Python/OOXML 排版脚本负责像素级 Word 文档生成。
* **面向教师的无痕设计（Plain Teacher Language）**：屏蔽所有代码、JSON、Schema 及渲染引擎术语，输出极具同事亲和力（Colleague-style）的专业教学语言。

---

## 二、 系统整体架构与组件交互

系统采用了**“主控 Agent $\to$ 学科领域参考库 $\to$ 单源 JSON 数据模型 $\to$ 自动化渲染引擎”**的四层解耦架构：

```
+-------------------------------------------------------------------------------+
|                             系统整体架构 (Architecture)                       |
+-------------------------------------------------------------------------------+

  [ 用户自然语言需求 / 课程主题 / 教学课案 ]
                      │
                      ▼
+-------------------------------------------------------------------------------+
|  1. 主控层 (Skill Core Orchestrator)                                         |
|     - k12-lesson-planning / SKILL.md (0到1新建课状态机)                       |
|     - k12-lesson-differentiation / SKILL.md (1到N分层适配状态机)              |
+-------------------------------------------------------------------------------+
                      │
                      ├───────────────────────────────┐
                      ▼                               ▼
+-------------------------------------------+ +--------------------------------+
| 2. 领域知识库 (References)                | | 3. 数据访问层 (Data Access)    |
|    - math.md / ela.md / science.md ...    | |    - Learning Commons KG API  |
|    - example_lesson.json (黄金 Schema)    | |      (标准/前置/误区/活动查询)|
+-------------------------------------------+ +--------------------------------+
                      │                               │
                      └───────────────┬───────────────┘
                                      ▼
+-------------------------------------------------------------------------------+
| 4. 单源数据模型层 (Single-Source-of-Truth Data Layer)                        |
|    - lesson.json / differentiation.json                                       |
|    - shared 内容注册中心 + documents[] 切片视图                               |
+-------------------------------------------------------------------------------+
                                      │
                                      ▼
+-------------------------------------------------------------------------------+
| 5. 渲染引擎层 (Rendering Engine)                                              |
|    - scripts/render_all.sh (编译胶水代码)                                     |
|    - scripts/render_lesson_docx.py (OOXML / python-docx 引擎)                 |
|    - scratch/ 动态扩展脚本 (运行期按需即时生成代码)                           |
+-------------------------------------------------------------------------------+
                                      │
                                      ▼
  [ 交付产物：可编辑 .docx 文档集 + .html 预览 + 坐标纸补充件 ]
```

---

## 三、 单源数据驱动机制与数据模型

### 3.1 `shared` 注册中心与 Faceted（切片）模式
`lesson.json` 是整个备课包的核心数据枢纽。任何在多张页面上重复出现的内容（如探究任务、练习题、误区分析、出门考），均注册在 `shared` 字典中：

```json
{
  "shared": {
    "standard_code": "CCSS.MATH.CONTENT.8.F.A.3",
    "anchor_task": {
      "teacher": ["引导学生观察小明步行的表格数据...", "收集学生回答"],
      "student": {
        "type": "callout",
        "kind": "student-task",
        "label": "探究情境",
        "text": "小明从 3 km 处出发..."
      }
    },
    "p1": {
      "teacher": "Case 1（基础基准题）：考查 $k>0, b>0$ 解析式抽象",
      "student": "1. 出租车起步价为 6 元..."
    }
  },
  "documents": [
    {
      "id": "lesson_plan",
      "audience": "teacher",
      "sections": [...]
    },
    {
      "id": "student_materials",
      "audience": "student",
      "sections": [...]
    }
  ]
}
```

* **Faceted（双切片）机制**：同一个题目注册项（如 `p1`），同时包含 `teacher`（教师观察重点与解题归因）和 `student`（学生看到的题目描述）切片。
* **投影渲染**：渲染学生讲义时，渲染器只抽取 `student` 切片；渲染教案时，同时打印教师引导语和学生题目。

### 3.2 积木式 UI Block 系统
文档不使用未定义的 HTML/Markdown 标记，而是由强类型的 Block 组成：

| Block 类型 | 功能与排版表现 |
| :--- | :--- |
| `callout` | 强调框。包含 `special` (目标标准), `student-task` (学生任务), `teacher-note` (教师提示) |
| `phase_header` | 带分钟计数的阶段标题（自动校验各阶段时间是否等于课程总时长） |
| `cards` | 2~4 个并排并行卡片（用于出门考分层标准、A/B/C 组方案总结） |
| `data_table` / `fill_table` | 数据对比表 / 带特定行高与留白的学生作图/填空答题表 |
| `answer_box` | 根据学段（K-2 / 3-5 / 6-8）自动计算高度与横线（`ruled`）的作答框 |
| `group` | 保持“题目 + 提示卡 + 作答框”强制在同一页，防止跨页断开 |

---

## 四、 两大核心 Skill 深度解析

### 4.1 `k12-lesson-planning`（0 到 1 新建课备课包）
* **定位**：新建课教学规划全套方案。
* **核心算法：结构化问题序列完备枚举（Problem Set Enumeration）**：
  在生成练习题之前，必须先枚举该标准涉及的所有结构情况：从基准题（Baseline Case）到极具鉴别度的最难题（Hardest Discriminating Case）。
  * 覆盖规则：必须包含正负斜率、正负截距、线性与非线性对比。
  * 严禁将核心结构题归入“选做/拓展题”。

### 4.2 `k12-lesson-differentiation`（1 到 N 差异化分层改编）
* **定位**：已有课案的分层适配与改写。
* **8 大核心分层规则（R1–R8）**：
  * **R1**：输出包含 1 份教师分层方案 + 3 份独立学生讲义（Group A / B / C）。
  * **R2 统一标准目标**：分层是“降阶梯，不降目标”，三组学生最终均指向同一标准要求。
  * **R3 差异化入口**：Group A 从直观视觉模型/简单数据切入；Group C 从变式/抽象规律切入。
  * **R4 脚手架密度控制（Density Cap）**：限制 Group A 的提示过多导致学生失去深度思考（Cognitive Load Balance）。
  * **R6 隐形修改（Invisible Modifications）**：讲义外观一致，避免标注“差生组/优生组”，保护学生自尊心。

---

## 五、 融入的教育学与认知心理学理论

本系统将以下国际权威教育学理论编码为系统的约束法则：

1. **Carol Ann Tomlinson 差异化教学理论**：基于学力（Readiness）调整教学过程与脚手架。
2. **UDL 通用学习设计（Universal Design for Learning）**：在教学设计之初预设多样化的表达与参与手段（句式框架、词汇卡、视觉图表）。
3. **IM (Illustrative Mathematics) 问题驱动教学法**：遵循 `Launch → Explore → Discuss → Synthesize → Exit Ticket` 探究弧线。
4. **CGI (Cognitively Guided Instruction) 认知指导教学**：小初数学中关注学生直觉解题路径，覆盖全部未知数类型。
5. **OpenSciEd / NGSS 3D 科学学习法**：基于驱动问题故事线（Driving Question Storyline）与锚定现象（Anchoring Phenomenon）。
6. **C3 Inquiry Arc 探究弧线**：社会研究学科中围绕提出问题、应用概念、评估证据、采取行动四大维度展开。

---

## 六、 知识图谱（Knowledge Graph）接口与数据访问层

系统集成了 **Learning Commons Knowledge Graph (LC-KG)** 数据访问层：

```
[知识图谱接口 (LC-KG API)]
  ├── find_standard_statement               --> 检索标准官方代码与原文
  ├── find_standards_progression_from_standard --> 追溯前置依赖标准 (Backward Progression)
  ├── find_learning_components_from_standard   --> 拆解子技能细目 (Sub-skill Components)
  ├── find_misconceptions_for_standard         --> 调取学生真实认知误区/迷思概念
  └── find_curriculum_lessons / find_materials --> 获取官方开源教材活动结构
```

### 数据提取与过滤机制（Data Filtering Strategy）
* **提取白名单**：仅提取活动序列、问题类型、驱动现象与 SEP/CCC 实践要素。
* **黑名单丢弃**：直接丢弃教材学生讲义原句、教师对话原稿，强制要求 Agent 进行原创性重构（Original Construction）。

---

## 七、 静态脚本排版引擎设计

### OOXML / Word 渲染引擎（`scripts/render_lesson_docx.py`）
使用 Python 的 `python-docx` 库直接注入 Word OOXML 节点：
* **中西文字体分离控制**：同时配置 `w:rFonts` 的 `w:ascii`（西文字体）与 `w:eastAsia`（东亚中文字体），确保中文在 Word 中精确应用宋体（SimSun）。
* **自动边界计算**：根据 Block 类型自动计算表格边框（twips）、段前段后距（Pt）与单元格内边距。

---

## 八、 `scratch/` 运行期即时生成脚本机制 (On-Demand Execution Engine)

### 8.1 产生机制：按需即时生成（On-Demand） vs 预先设计（Pre-designed）

在系统架构中，必须清晰区分**静态预设组件**与**运行期即时生成的脚本**：

* **预先设计（Pre-designed）组件**：
  位于 `.agents/skills/` 目录下的系统规范与通用脚本（如 `SKILL.md`、`references/math.md`、`scripts/render_lesson_docx.py`、`example_lesson.json`）。这些是系统打包自带的、跨所有课时通用的静态基础设施。
* **按需即时生成（On-Demand Runtime Generation）脚本**：
  位于 `scratch/` 目录下的所有文件**绝非事先预设计划好的**，而是 Agent 在与教师对话的交互生命周期中，**根据用户实时提出的特定演进需求，由 Agent 现场编写并立即执行的临时 Python 工具**。

> **层次定位（关键澄清）**：即时编写并运行脚本本身是 **Agent（Claude Code）的通用运行期能力**——任何任务都可调用，并非本 K-12 系统的 skill *设计*产物（`SKILL.md` 通篇未提及 `scratch/`）。因此准确的表述是分两层：
> * **skill 静态设计的核心** = 单源数据架构（`shared` + `from_shared` + 渲染器）——它保证跨文档零漂移；
> * **Agent 运行期手法** = `scratch/` 即时脚本——它是 Agent 用来*安全地编写与演进*那份单源 JSON 的工具，并**忠实实现**了 `SKILL.md` 5d“改 `lesson.json` → 重渲染”的修订循环（脚本只动数据、再调用打包好的渲染器，从不自写排版代码）。
>
> 两者属于不同层、解决不同问题；下文 8.2 的各项优势均应理解为“运行期手法层”的价值，是对 skill 设计层的**补强而非替代或等同**。

### 8.2 为什么“按需即时脚本生成”是 Agentic 运行期执行的核心范式？

1. **结构化数据的 100% 编辑期语法安全（Edit-time Syntax Safety & Precise Mutation）**：通过 Python `json` 模块读对象、改对象、写回，保证一次修改后 JSON 的 100% 格式合法——这恰好消除了 `SKILL.md` 5b 自述的头号失败模式（“it is almost always malformed JSON”，手写大 JSON 极易漏括号/转义）。
   > **注意区分两种独立的“保证”**：此处保证的是**编辑期**的语法安全（改 35KB+ 深层嵌套 JSON 不出括号/转义错）；而**跨文档零漂移**是**渲染期** `from_shared` 投影提供的，与 JSON 是“一次写成”还是“多脚本 mutate”无关。二者独立成立，勿混为一谈——不要让读者以为零漂移是靠 `scratch/` 脚本链实现的。
2. **演进路径的可追溯性与幂等性（Traceability & Idempotence）**：保留了每次变更的脚本轨迹，具备天然的版本演进可追溯性。
3. **核心 Skill 代码库的架构纯洁性（Architectural Hygiene & Isolation）**：`scratch/` 作为隔离沙盒，避免了修改静态通用插件代码。
4. **即时扩展辅助交付产物（Just-in-Time Auxiliary Artifact Generation）**：通过现场编写绘图/导出程序（如 `generate_coordinate_paper.py`），无限扩展交付能力边界。

### 8.3 演进轨迹的具体表现形式与注册表（Registry）定位分析

用户提出了非常核心的问题：**演进轨迹的具体物理表现是什么？哪里是注册表（Registry）？**

#### 1. 物理表现形式（Concrete Physical Manifestation）
在物理磁盘上，演进轨迹表现为 `scratch/` 目录下按时间与任务逻辑生成的**顺序脚本链**：

```
scratch/
├── generate_lesson.py            # [步骤 1] 基础版：产生包含基础结构的 lesson.json
├── update_scaffolds.py           # [步骤 2] 演进 1：读取 lesson.json 注入 UDL 分层脚手架并写回
├── expand_content.py             # [步骤 3] 演进 2：读取 lesson.json 扩充实际建模题 p5, p6 与方程衔接表
├── add_diagnostic_items.py       # [步骤 4] 演进 3：读取 lesson.json 注入诊断性干扰项选择题 p7, p8
├── set_font_simsun.py            # [步骤 5] 样式更新：为 lesson.json 补充 SimSun 宋体节点
├── generate_coordinate_paper.py  # [步骤 6] 扩展组件：调用 PIL 绘制坐标系并独立生成 Word 打印纸
└── build_differentiation_json.py # [独立] 一次性生成分层材料源 differentiation.json（489 行，非增量链）
```

> **两种演进形态并存**：`lesson.json` 侧是**增量 mutation 链**（步骤 1→5，逐脚本读取-修改-写回，形成可追溯的顺序轨迹）；而 `differentiation.json` 侧是**单发一次性生成**（`build_differentiation_json.py` 单个脚本直接产出完整材料源）。因此“演进轨迹/顺序脚本链”只是 `lesson.json` 那半边的形态，不必强行把分层生成也套进同一条链——分层材料是并列的一次性产物。

#### 2. 注册表（Registry）在哪里？
在当前的系统实现中，**并没有一个独立的 `registry.json` 物理文件**。Registry 实际上是以**三种隐式注册表（Implicit Registries）**的形式存在的：

```
+-------------------------------------------------------------------------------+
|                            三位一体的隐式注册表机制                           |
+-------------------------------------------------------------------------------+

 1. 文件系统级代码序列 (FileSystem Evolution Registry)
    `scratch/` 目录本身即为代码变动注册表。文件名与文件修改时间戳（mtime）构成了物理
    上的有序变更文件集 (Ordered Mutation Set)。

 2. 运行期对话轨迹日志表 (Conversation Transcript Registry)
    保存在系统的全局日志 (`logs/transcript.jsonl`) 中。记录了 Agent 每一步的调用动因、
    传入参数、Shell 执行命令与生成代码内容。

 3. 单源数据模型内容注册中心 (Data Schema Content Registry)
    在目标文件 `output_linear_functions/lesson.json` 的 `shared` 对象中：
    所有演进步骤新增的内容均以唯一键名进行注册：
      - step 2 注册了 `shared.scaffolds`
      - step 3 注册了 `shared.p5`, `shared.p6`, `shared.equation_system_bridge`
      - step 4 注册了 `shared.p7`, `shared.p8`, `shared.diagnostic_table`
    每个 Key 都是该数据项在整个备课包中的唯一标识注册项。
```

#### 3. 架构演进建议：显式 Pipeline Registry 设计
未来建议在 `scratch/` 或输出目录中加入一个显式的 **`pipeline_registry.json`**，使演进关系更加清晰：

```json
{
  "session_id": "8e8c5f84-678d-43a4-8c60-637510bf9f20",
  "target_artifact": "output_linear_functions/lesson.json",
  "evolution_steps": [
    {"step": 1, "script": "scratch/generate_lesson.py", "action": "CREATE", "description": "生成基础课案架构"},
    {"step": 2, "script": "scratch/update_scaffolds.py", "action": "MUTATE", "description": "注入 UDL 分层脚手架"},
    {"step": 3, "script": "scratch/expand_content.py", "action": "MUTATE", "description": "扩充建模题与方程衔接"},
    {"step": 4, "script": "scratch/add_diagnostic_items.py", "action": "MUTATE", "description": "注入诊断性干扰项题集"},
    {"step": 5, "script": "scratch/set_font_simsun.py", "action": "STYLE", "description": "配置宋体字体"},
    {"step": 6, "script": "scratch/generate_coordinate_paper.py", "action": "AUXILIARY", "description": "生成坐标纸 Word 文档"}
  ]
}
```

---

## 九、 版权护栏与安全防御设计（Copyright Guardrail）

1. **重写原则（Original Content Rules）**：即使连接知识图谱获取了参考教材，所有学生端任务、讨论问题与练习题必须经过原创性重构。
2. **无品牌泄漏拦截（Trademark Leak Guard）**：若教师未确认使用某教材，系统会自动扫描 working notes 与输出，强行剔除任何品牌专有词汇（如 MLR 1-8、Stronger and Clearer Each Time 等），替换为通用教学术语。
3. **降级透明度（Fallback Footers）**：若未连接知识图谱，系统会在教案末尾硬性注入免责页脚，确保生成内容的透明性。

---

## 十、 函数图像绘制能力的局限性分析与未来架构演进方案

### 10.1 现状局限性分析（Current Architectural Limitation）

**当前 Skill 默认的排版渲染引擎确实缺乏原生函数图像（如一次函数 $y=kx+b$ 倾斜直线、二次函数抛物线、三角函数曲线）的矢量/像素绘图能力。**

#### 现状的表现与替代绕行方案：
1. **渲染器组件缺失**：静态渲染器（`render_lesson_docx.py`）当前内置的几何 Block 仅包含一维线性数轴（`number_line`）和二维数据表（`data_table` / `fill_table`），未内置二元函数解析式画图引擎。
2. **退化替代（Fallback Representation）**：遇到涉及函数图像的探究时，当前 Skill 只能通过“数据表格（Table of Values）”或文字语言进行替代描述。
3. **按需绘图依赖 `scratch/`**：如需生成平面直角坐标系图像，当前系统完全依赖 Agent 在 `scratch/` 动态编写基于 Python `PIL` / `matplotlib` 的图形生成程序，而无法直接通过 JSON 声明式生成。

---

### 10.2 未来架构演进方案（Proposed Function Plotting Extension）

#### 1. Schema 扩展：新增 `function_plot` 声明式 Block

在 `lesson.json` 的 UI Block 系统中扩展 `function_plot` 格式规范：

```json
{
  "type": "function_plot",
  "caption": "图 1：一次函数 y = 2x + 3 与 y = -x + 2 的图象交点",
  "domain": [-6, 6],
  "range": [-6, 6],
  "show_grid": true,
  "functions": [
    {"expr": "2*x + 3", "label": "y = 2x + 3", "style": "solid", "color": "#1A56DB"},
    {"expr": "-x + 2", "label": "y = -x + 2", "style": "dashed", "color": "#E02424"}
  ],
  "key_points": [
    {"x": -0.333, "y": 2.333, "label": "P(-1/3, 7/3)", "position": "top_right"},
    {"x": 0, "y": 3, "label": "(0, 3)", "position": "right"}
  ]
}
```

#### 2. 渲染引擎升级（Renderer Plotting Engine Integration）

在 `scripts/render_lesson_docx.py` 中引入轻量解析绘图模块：
* 内部集成基于 `PIL` 或 `sympy` 的画图解析器；
* 当解析到 `type: "function_plot"` 时，在内存中动态绘制出符合印刷规格的 300 DPI 矢量/高精度图象，并自动嵌入 Word 文档与 HTML 页面中；
* 实现**“代数解析式 $\to$ 几何图像”**的 100% 自动无缝渲染。

---
*文档更新完毕，全套架构设计与演进分析已归档至 `docs/architecture_and_design.md`。*
