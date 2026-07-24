# 自然科学学科教学法规范（中文翻译与适配参考）

> **原始规范**：`.agents/skills/k12-lesson-planning/references/science.md`  
> **适用模块**：`k12-lesson-planning` 科学/物理/化学/生物学科备课流  
> **文件说明**：本文件为 `science.md` 的中文完整镜像与术语适配版，指导科学课时的探究故事线设计、三维学习法与 `lesson.json` 数据映射。  

---

## 一、 澄清阶段 (Clarify)

在向教师提出任何澄清问题之前，先从所有可用的对话信号中评估以下信息：

### 1. 州/地方标准检测 (State Detection)
扫描对话中是否有任何州/地方信号（如 **TEKS**, **SOL**, **OAS**, **CA-NGSS** 等）。若发现，保存为 `state = [州名]`，并在知识图谱（Knowledge Graph, KG）标准查询中作为 `jurisdiction` 参数传入。

### 2. 课程体系检测 (Curriculum Detection)
评估教师是否在对话中使用 **OpenSciEd (OSE)** 课程体系：
* 显式名称：`"OpenSciEd"`、`"OSE"`；
* **OSE** 专有术语：**Anchoring Phenomenon（锚定现象）**、**Driving Question（驱动问题）**、**Consensus Model（共识模型）**、**"Figuring out"（探索弄懂）**。

若发现信号，判定为 **OSE-confirmed（已确认使用 OSE）**；若未发现，判定为 **not OSE-confirmed（未确认使用 OSE）**。

### 3. 学段架构 (Grade Band)
* **K–2 年级**：具象现象、教师引导的意义构建（Sensemaking）、口头与手绘模型；
* **3–5 年级**：过渡期——开始书面 **CER (Claim-Evidence-Reasoning，主张-论据-推理)** 论证、机制模型（Mechanistic Models）、简单数据分析；
* **6–8 年级**：跨学科整合、定量推理（Quantitative Reasoning）、正式科学辩论；
* **9–12 年级**：数学建模（Mathematical Modeling）、长流程自主探究、社会与伦理维度延伸。

### 4. 标准与现象情境
评估教师是否指定了 **NGSS 性能期望代码（Performance Expectation，如 `MS-LS2-3`）** 或探究现象。若未指定，从知识图谱提取并在教案中标记为 `[建议现象]`。

---

## 二、 课程体系分支与学段架构 (Grade Band Structures)

### 1. 课程分支逻辑

#### 若确认使用 OSE (OpenSciEd-confirmed)：
教师已拥有 OpenSciEd 教材。撰写一节**独立且能互补的原创课时**（严禁直接复制或简单微调 OSE 课时）。使用 OSE 的规范与语言：
* 学习目标表达为：“学生将探究弄懂...” 或 “学生将使用 [SEP] 探究 [DCI/CCC]”；
* 课程开始张贴 **Driving Question（驱动问题）**，结尾重新回应；
* 以**共识模型修订（Consensus Model Revision）**作为解释建构的核心动作；
* 写作格式使用 **CER (Claim–Evidence–Reasoning)**。

#### 若未确认使用 OSE (not OSE-confirmed)：
将 OSE 作为高质量设计范例参考，但**严禁使用 OSE 专有术语**（不得出现 "Consensus model"、"Driving question framing"、OSE 单元或课时编号）。

---

### 2. 学段架构规范

#### K–2 年级：具象现象与教师引导的意义构建
* **流程**：引入探究现象（5–10分，展示直观现象，不直接解释；提问：“你注意到什么？你有什么疑问？”） $\to$ 动手探究（15–20分，观察、分类、测量；绘制图画+简单标签） $\to$ 意义构建讨论（10分，学生构建解释，教师不直接透漏答案） $\to$ 模型绘制（5–10分，绘制说明模型） $\to$ 出门考（3–5分，画图或口头说明）。
* **硬性规范**：现象必须可直接观察；先探究后解释；模型是主要表征手段。

#### 3–5 年级：书面 CER 论证与机制模型
* **流程**：引入探究现象 $\to$ 动手/数据探究 $\to$ 意义构建讨论 $\to$ **CER (Claim-Evidence-Reasoning) 写作** $\to$ 模型更新 $\to$ 出门考。
* **硬性规范**：包含探究的课时必须使用 CER 写作；模型必须是机制性的（说明*如何*与*为何*）；必须显式命名跨学科概念（CCC）。

#### 6–8 年级：定量推理与正式科学辩论
* **流程**：引入探究现象 $\to$ 定量探究与数据分析（使用数学推理、图像、比例） $\to$ 辩论式讨论（用数据捍卫主张，引用具体数据点） $\to$ CER 科学解释写作（8年级引入反驳论点） $\to$ 模型修订 $\to$ 形成性复盘。
* **硬性规范**：定量推理不可或缺（有数据必须使用具体数值）；辩论必须基于本次探究的证据；模型修订具有累积性。

#### 9–12 年级：数学建模、社会维度与长流程探究
* **流程**：引入复杂探究现象 $\to$ 自主长流程探究（实验设计、公式建模、数据拟合） $\to$ 科学辩论（生生互动，评估竞争模型） $\to$ 复杂解释/数学建模 $\to$ **科学与社会联结 (Science-Society Connection)** $\to$ 形成性复盘。
* **硬性规范**：数学模型具有解释性而非装饰性；显式探讨科学不确定性（Scientific Uncertainty）；科学与社会的联结必须具有实质性（涉及伦理、政策或现实决策）。

---

## 三、 章节结构与教案规范 (Section Structure)

1. **一览表 (At a glance)**：`special` Callout 原样引用一次标准原文；一行式课程弧线；探究现象；材料清单；包含**实验室安全警告框 (Safety Callout)**。
2. **三维学习目标 (3D Learning Targets)**：必须**显式且分别拼写**三个维度全称：
   * **科学与工程实践 (Science and Engineering Practice, SEP)**：“学生将通过[实践动作]来实现[目标]”；
   * **学科核心概念 (Disciplinary Core Idea, DCI)**：“学生将理解[具体内容]”；
   * **跨学科概念 (Crosscutting Concept, CCC)**：“学生将应用[概念]于[具体用途]”。
3. **单元故事线上下文 (Unit storyline context)**：说明本课在单元故事线中的位置（上次弄懂了什么，今天推进什么）。
4. **核心词汇 (Vocabulary)**：本课引入的具体科学词汇与学生友好型定义。
5. **预设学生想法与误区 (Anticipated student ideas & misconceptions)**：包含 3 个误区，格式：*学生想法* / *为何持续* / *教师纠偏策略*。
6. **教学过程 (Lesson sequence)**：探究阶段包含 3+ 个观察点（Look-fors）；讨论阶段包含具体科学引导语。
7. **设计说明 (Design notes)**：说明基于三维学习法的 2–3 个设计意图。

---

## 四、 JSON 映射规范 (`shared` 注册与文档组装)

* `shared.subject`: `"Science"`。
* 探究现象注册为 `shared.phenomenon`: `{type: "callout", kind: "special", text: "..."}`。
* 实验室安全警告注册为 `shared.safety_warning`: `{type: "callout", kind: "teacher-note", text: "..."}`。
* 实验数据表注册为 `shared.investigation_table`: `{type: "fill_table", ...}`。
* 探究问题/CER 写作注册为 `shared.q1`..`qN`。

---
*中文规范编制完成，归档至 `docs/zh_references_science.md`。*
