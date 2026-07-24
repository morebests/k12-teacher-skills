# Learning Commons 知识图谱调用指南（中文翻译与适配参考）

> **原始规范**：`.agents/skills/k12-lesson-planning/references/learning-commons-kg.md`  
> **适用模块**：`k12-lesson-planning` Step 2 锚定标准阶段（仅当 KG 接口连接时使用）  
> **文件说明**：本文件为 `learning-commons-kg.md` 的中文完整镜像与术语适配版，规定各学科对 Learning Commons Knowledge Graph (LC-KG，知识图谱) 的具体 API 调用链与提取规范。  

---

## 一、 标准解析通用流程（所有学科）

通过调用 `find_standard_statement` 接口解析课程标准，若已知学科与州/地方，传入 `academicSubject` 和 `jurisdiction`（管辖区，如美国各州）：

### 1. 已提供标准代码 (Code provided)
* **精确/前缀检索**：`find_standard_statement(code=<code>, academicSubject="<subject>")`。代码检索匹配代码本身及其下属的所有子标准树（前缀匹配：如 `3.NF.A.1` 仅返回该叶子节点；而 `2.OA` 返回 `2.OA` 及其下属所有 `2.OA.*`）。
* **回退机制**：若未返回任何结果，说明代码格式可能与图谱不匹配，回退至关键词检索；返回的结果会包含真实代码格式，可用于重试代码检索。

### 2. 未提供标准代码 (No code provided)
* **关键词语义检索**：`find_standard_statement(keywords=["<词或短语>", ...], academicSubject="<subject>")`。`keywords` 为短语列表，只要描述中包含任意一个即可匹配。选择最佳匹配的标准，提取其 `code`，并可追加检索其父级族系。

### 限制与抽取规则：
* **检索尝试上限**：总检索尝试**不得超过 3 次**。若返回了错误学段或课程的结果（如高中历史匹配到了小学代码），说明检索词偏离，应用不同关键词重试，严禁提前放弃。若 3 次后仍无可用标准，停止检索，基于专业知识撰写，并添加部分覆盖页脚。
* **提取字段**：从选定的标准中抽取：标准文本原文（Verbatim statement text）、`code`（标准代码）和 `caseIdentifierUUID`（全局唯一标识符，保存用于后续所有关联接口调用）。

---

## 二、 各学科 API 调用链

### 1. 数学学科 (Mathematics)

在草拟前调用。必须执行所有调用，仅抽取指定字段，然后直接进入步骤 3。

**可用工具接口**：`find_standard_statement`, `find_standards_progression_from_standard`, `find_misconceptions_for_standard`, `find_learning_components_from_standard`, `list_standards_for_mathematical_practice`, `find_curriculum_lessons`, `find_materials_for_lesson`。

1. **标准**：调用 `find_standard_statement(academicSubject="Mathematics")` $\to$ 提取标准原文（用于教案 `special` Callout 唯一一次原样引用）。
2. **前置标准**：调用 `find_standards_progression_from_standard(caseIdentifierUUID, direction="backward")` $\to$ 提取单个主要**前置依赖标准 (Prerequisite Standard)** 原文。非协商项目——未命名前置标准为严重失效。
3. **学习组件**：调用 `find_learning_components_from_standard(caseIdentifierUUID)` $\to$ 提取最多 5 个**子技能细目描述 (Sub-skill Components)**。直接用作 SWBAT 学习目标和观察表行标签。
4. **认知误区**：调用 `find_misconceptions_for_standard(caseIdentifierUUID, subject="Mathematics")` $\to$ 提取 3 个最相关的**学生认知误区 (Misconceptions)**。仅保留学生行为与教师动作。
5. **课程材料**：调用 `find_curriculum_lessons(caseIdentifierUUID, author="Illustrative Mathematics")` $\to$ 选出最相关课时；调用 `find_materials_for_lesson(lessonIdentifier, materialSource=["lesson", "activity"])` $\to$ 提取：(a) 活动名称与序列, (b) 题目类型与未知量位置, (c) 显式讨论动作。**丢弃完整活动描述与学生端文本，严禁原样复制**。
6. **SMPs**：从专业知识中选择 2–3 个数学实践标准，无需额外调用 KG。

---

### 2. 语文与语言艺术学科 (ELA)

**可用工具接口**：`find_standard_statement`, `find_learning_components_from_standard`。

1. **标准**：调用 `find_standard_statement(academicSubject="English Language Arts")`（代码如 `RL.4.3`, `RI.6.6`, `RF.1.2b`, `W.8.1`, `L.5.4`） $\to$ 提取标准原文。
2. **学习组件**：调用 `find_learning_components_from_standard(caseIdentifierUUID)` $\to$ 提取最多 5 个子技能描述，用作 SWBAT 学习目标。
3. **文本复杂度校验**：若确定了锚定文本，校验其蓝思值（Lexile）是否符合 CCSS 该年级的复杂度带状区间。

---

### 3. 自然科学学科 (Science)

**可用工具接口**：`find_standard_statement`, `find_curriculum_lessons`, `find_materials_for_lesson`。  
*(注意：`find_learning_components` 与 `find_standards_progression` 不适用于科学标准，请勿调用)*

1. **标准**：调用 `find_standard_statement(academicSubject="Science")`（代码为 **NGSS Performance Expectation**，如 `MS-LS2-3`, `HS-PS1-1`） $\to$ 提取标准原文。
2. **OpenSciEd 单元与课时**：调用 `find_curriculum_lessons(caseIdentifierUUID, author="OpenSciEd")` $\to$ 选择最相关课时；调用 `find_materials_for_lesson(lessonIdentifier, materialSource=["activity"])` $\to$ 提取：(a) 单元锚定现象, (b) 单元驱动问题, (c) 本课探究现象, (d) 本课在故事线中的位置, (e) 前置的 **SEP (科学与工程实践)** 与 **CCC (跨学科概念)**, (f) 探究流程。**严禁直接原样复制 OSE 学生端文本与讨论问题**。

---

### 4. 社会研究学科 (Social Studies)

1. **标准**：调用 `find_standard_statement(academicSubject="Social Studies", jurisdiction="<州名>")`（强制要求州名参数，社会研究标准仅归属于特定州） $\to$ 提取地方权威标准原文，锚定核心探究问题与形成性任务。

---
*中文规范编制完成，归档至 `docs/zh_references_learning_commons_kg.md`。*
