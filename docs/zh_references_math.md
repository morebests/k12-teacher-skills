# 数学学科教学法规范（中文翻译与适配参考）

> **原始规范**：`.agents/skills/k12-lesson-planning/references/math.md`  
> **适用模块**：`k12-lesson-planning` 数学学科备课流  
> **文件说明**：本文件为 `math.md` 的中文完整镜像与术语适配版，用于指导数学课时的教学法设计、分支判断与 `lesson.json` 数据映射。  

---

## 一、 澄清阶段 (Clarify)

在向教师提出任何澄清问题之前，先从所有可用的对话信号中评估以下信息：

### 1. 州/地方标准检测 (State Detection)
扫描对话中是否有任何州/地方信号——教师提到州名、使用特定州的标准代码（如德克萨斯州 **TEKS**、弗吉尼亚州 **SOL**、俄克拉荷马州 **OAS**、加利福尼亚州 **CA-CCSS** 等），或明确说“我在[某州]执教”。如果发现，保存为 `state = [州名]`，并在知识图谱（Knowledge Graph, KG）标准查询中作为 `jurisdiction`（管辖区）参数传入。同时更新默认的标准框架进行对齐。

### 2. 课程体系检测 (Curriculum Detection)
在提问前，评估教师是否可能在使用 **IM (Illustrative Mathematics)** 课程体系。在对话的任意位置寻找信号（不限于当前 Prompt）：
* 显式名称：`"IM"`、`"Illustrative Mathematics"`、`"IM 360"`；
* **IM** 专有术语：**MLRs (Mathematical Language Routines，数学语言例程)**、**Cool-down（巩固小测）**、**"Stronger and Clearer Each Time"（一次比一次更强更清晰）**、IM 单元或课时引用。

若发现信号，判定为 **IM-confirmed（已确认使用 IM）** 并继续；若未发现，判定为 **not IM-confirmed（未确认使用 IM）**。

### 提问优先级与默认设定
当关键信息缺失时，按以下优先级提问：（1）年级（若缺失）；（2）主题（若缺失）；（3）课程体系（若无法推断）；（4）州/地方框架（若无法推断）。其余信息默默应用默认值：
* 默认时长：45–60 分钟；
* 默认设计：通用访问设计 (Universal Access Design / UDL)；
* 默认标准：**CCSS (Common Core State Standards，美国州立核心通用标准)**（若检测到地方标准则覆盖）。

---

## 二、 标准锚定 (Standards Grounding)

遵从 `SKILL.md` 的**步骤 2——锚定标准**：
* 若已连接 **Learning Commons Knowledge Graph (LC-KG，知识图谱)**，使用 `references/learning-commons-kg.md` 的数学章节进行查询；
* 若未连接，基于专业知识撰写，并在教案末尾嵌入硬性免责页脚：
  > *"Generated without the Learning Commons Knowledge Graph. Standards and misconceptions reflect general best practice."*（在无知识图谱情况下生成，标准与误区反映通用最佳实践。）

---

## 三、 构建课程 (Build the Lesson)

### 通用要求（所有数学课）
必须包含至少一个注册在 `shared` 中的直观脚手架（如 `data_table` 数据表、`number_line` 数轴或 `fill_table` 填空表），并拉取到教案中，附带教师端的教学设计意图（Rationale）。
* 是否呈现在学生讲义上取决于其用途：学生需填写的空白 `fill_table` 或需要标度的 `number_line` 属于学生讲义；展示运算过程或答案结构的已完成参考表仅属于教师教案（直接打印会泄露解题思维）。
* 确保整体时长与各阶段时长切合实际，严禁超时或负载过重。

### 课程体系分支（草拟前应用）

#### 1. 若确认使用 IM (IM-confirmed)：
严格使用 **Launch（引入情境） $\to$ Explore（自主探究） $\to$ Discuss（对比讨论） $\to$ Synthesize（概念总结） $\to$ Exit Ticket（出门考）** 结构。应用 IM 专有特性：
* 讨论策略：*Compare and Connect（对比与联结）*、*Stronger and Clearer Each Time（一次比一次更强更清晰）*、*Think-Pair-Share（思考-同桌分享-全班交流）*；
* **MLRs（数学语言例程）**：优先使用 KG 推荐；默认在 Explore 阶段使用 **MLR 2 (Collect and Display，收集与展示)**，Discuss 阶段使用 **MLR 7 (Compare and Connect，对比与联结)**，需要讨论支持时使用 **MLR 8 (Discussion Supports，讨论支持)**；
* 在教案第一部分原样列出 2–3 个 **SMPs (Standards for Mathematical Practice，数学实践标准)**；语言保持亲和，避免过于学术化。

#### 2. 若未确认使用 IM (not IM-confirmed)：
使用 **Launch $\to$ Explore $\to$ Discuss $\to$ Synthesize $\to$ Exit Ticket** 问题驱动结构。**严禁使用 IM 专有术语**（不得出现 MLR 名称、*Compare and Connect*、*Stronger and Clearer Each Time*）。使用 *Think-Pair-Share* 和 *Turn-and-Talk（同桌交流）*。

* **K–2 年级**：**CGI (Cognitively Guided Instruction，认知指导教学法)**——Explore 必须包含至少一个 **Start-unknown（初始量未知，如 $? + 3 = 8$）** 和一个 **Change-unknown（变化量未知，如 $5 + ? = 8$）** 问题；对于加减法应用题标准，题目集需覆盖全部 4 种情境类型（**Add-to 增加**, **Take-from 减少**, **Put-together/Take-apart 组合/分解**, **Compare 比较**）；出门考必须针对 Start-unknown 或 Change-unknown；在学生尝试前不得建模解题策略；学生使用的直观模型（**Tape diagram 胶带图/线段图**, **Number bond 数的分解图**, 画图）直接呈现在材料本身（讲义或板书）中。
* **3–5 年级**：问题驱动，渐进式释放（Gradual Release）；Discuss 阶段使用阵列模型（Array Models）与面积模型（Area Models）。
* **6–8 年级**：问题驱动；使用比例表（Ratio Tables）、双数轴（Double Number Lines）、平面直角坐标图（Coordinate Graphs）。
* **9–12 年级**：数学建模；在 Synthesize 阶段规范化代数符号（Formalize Notation），而非在 Launch 阶段。

---

## 四、 习题集要求——结构完备性 (Problem Set Structural Variety)

在编写练习题（`shared.p1`..`pN`）之前，必须**完备枚举（ENUMERATE）**该标准涉及的所有结构情况（Structural Cases）——从**基准题（Baseline Case，每个学生都必须掌握的基本题）**到**结构最难题（Structurally Hardest Case，学生最易出错的极值/边界题）**。

### 常见标准的结构最难题示例：
* K–2 应用题：Start-unknown（初始量未知）；
* 小数乘法：积小于两个因数的情况（如 $0.2 \times 0.3$）；
* 勾股定理：已知斜边与一条直角边，求另一条直角边（Missing-leg Case）；
* 四舍五入：中点或紧邻边界的数值；
* 正比例关系：成线性但不成正比例的关系（$y=kx+b, b \neq 0$）。

枚举后，编写题目集，确保**每个枚举出的结构情况都作为一道有编号的必做题（或出门考）呈现**，并在该题的 `teacher` 属性中命名该结构情况。

### 覆盖规则：
1. 仅在教案文本（如 SWBAT 学习目标、预设挑战、教师动作、讨论笔记）中提及的情况**不算作已覆盖**。教案文本提到了某种题型，必须有编号的练习题呈现给学生。
2. 强调最难题绝 licensed 放弃基准题：全是最难题的题目集与全是简单题的题目集同样属于覆盖失败。
3. 数域（Number Domain）属于完备性的一部分：若标准或 SWBAT 提到有理数，至少有一道必做题使用分数或小数——全是整数的题目集不符合覆盖要求。
4. 严禁将必做结构题归入选做拓展或 Bonus——如果它仅作为挑战附加题出现，大部分学生将无法练习到。
5. 明确指出哪道题承载了哪种结构情况（包含出门考）——使覆盖缺口一目了然。

---

## 五、 章节结构与教案规范 (Section Structure)

1. **一览表 (At a glance)**：在 `special` 类型的 Callout 中精确引用一次标准原文（这是**唯一一次原文引用**——其余位置均使用代码 + ≤10字的摘要）；一行式课程弧线，带分钟数（如 `"Launch 8 → Explore 15 → Discuss 12 → Synthesize 5 → Exit 5"`）；材料清单；列出 **SMPs (数学实践标准)**。
2. **学习目标 (Learning goal)**：**Big Idea（核心大概念/持久理解，1句话）**；**SWBAT（Students Will Be Able To，学生将能够/可测量目标）**；**Prerequisite（前置标准代码 + 一句说明）**。
3. **词汇与预设挑战 (Vocabulary & anticipated challenges)**：3–5 个核心词汇与简明定义；2–3 个认知误区（**Misconceptions**），格式为：*学生表现 (What students do)* / *产生原因 (Why it happens)* / *教师纠偏策略 (Teacher move)*。
4. **教学过程 (Lesson sequence)**：**Discuss 环节必须保证至少 10 分钟**；Explore 环节包含 3+ 个观察点（**Look-fors**，命名学生回应、重要性及处理策略）；Discuss 环节至少包含一个生生互动对话动作（Think-Pair-Share, Turn-and-Talk）及具体引导语。
5. **设计说明 (Design notes)**：教案最后一部分，说明 2–3 个改编时需保持不变的核心要素及原因，包含核心直观表征（Central Representation）及其一句话设计意图。

---

## 六、 出门考指南 (Exit Ticket Guidance)

出门考是教学过程的最后一个阶段（`from_shared:exit_ticket`）。

* 出门考**必须是结构最难题（Structurally Hardest Enumerated Case）**，绝不能使用中等难度的替代题。
* 通过**误区测试（Misconception Test）**检验题目：持有本课主要预设误区的学生做这道出门考**必须做错**。如果持误区的学生也能做对，说明选题过于温和，需替换为具备鉴别度的题目。
* **计算校验**：通过演算验证出门考及每个答案键：确保给出的答案是题目实际计算出的数值，且运算步骤符合标准要求。
* **三分层评估标准**：包含 *Got it (完全掌握)* / *Almost there (基本掌握)* / *Needs re-teaching (需要重讲)* 三个评估桶，**每个桶均包含具体描述标准**，严禁简化为孤立的标签。

---

## 七、 JSON 映射规范 (`shared` 注册与文档组装)

在步骤 5 输出时，按照以下映射关系注册 `shared` 并组装 `documents[]`：

* `shared.subject`: `"Mathematics"`; `shared.smps`: 原样列出 2–3 个 SMPs。
* `shared.anchor_task`: `{teacher: <引入脚本 + 引导笔记>, student: <学生看到的任务 Callout>}`。
* 每道练习题独立注册为 `shared.p1`..`pN`: `{student: <题目文本>}`, 可选 `{teacher: <观察要点>}` 和 `stimulus: [blocks]`（共享的数据表、数轴等）。
* 视觉脚手架独立注册（如 `shared.prices_table`）并拉取到教案与讲义。
* `shared.exit_ticket`: `{student: <新题目，严禁与练习题重复>, teacher: <收集说明>}`。评估标准桶以 `cards` Block 形式放在教案中。
* `shared.vocabulary`, `shared.misconceptions`, `shared.look_fors` 分别注册为对应的 Block 类型（`table` 或 `list`）。

---
*中文规范编制完成，归档至 `docs/zh_references_math.md`。*
