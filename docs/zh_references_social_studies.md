# 社会研究学科教学法规范（中文翻译与适配参考）

> **原始规范**：`.agents/skills/k12-lesson-planning/references/social_studies.md`  
> **适用模块**：`k12-lesson-planning` 社会研究/历史/政治/地理学科备课流  
> **文件说明**：本文件为 `social_studies.md` 的中文完整镜像与术语适配版，指导社会研究课时的 C3 探究弧线设计、史料卡片与 `lesson.json` 数据映射。  

---

## 一、 核心框架与说明

社会研究学科遵循 **C3 框架 (College, Career, and Civic Life Framework，大学、职业与公民生活框架)** 的 **探究弧线 (Inquiry Arc)**：
1. 制定核心探究问题与支撑性问题（Developing compelling and supporting questions）；
2. 应用学科概念与工具（Applying disciplinary concepts and tools——来自政治、经济、地理和历史）；
3. 评估史料与应用证据（Evaluating sources and using evidence）；
4. 沟通结论与采取有根据的行动（Communicating conclusions and taking informed action）。

### 重要区别提醒：
**C3 框架是一个“探究设计框架”，而非标准文档**。C3 用于教学法设计（探究弧线、史料验证、论证、公民行动），但课时的**具体内容范围与标准原文必须来自于具体的州/地方标准**——严禁以 C3 指标替代地方课程标准。

---

## 二、 收集输入与核心探究问题设计 (Compelling Questions)

在生成前，搜集以下输入：
* **学段 (Grade band)**：K–2, 3–5, 6–8, 9–12；
* **主题或时代 (Topic or era)**：“重建时期”、“民权运动”、“古罗马”、“第一次世界大战”；
* **核心探究问题 (Compelling question)**：引发争论、具备公民共鸣、跨多天单元的探究大问题；
* **具体州/地方 (State)**：社会研究标准高度具有地方性。

### 核心探究问题设计原则（若教师未提供）：
必须具有真实可争论性（非单纯事实检索）；具备公民或人文共鸣；能通过历史证据解答；复杂度契合学段。

* **K–2 年级**：“人们为什么要搬到新地方生活？” / “社区是如何随时间变化的？”
* **3–5 年级**：“西进运动对美国而言是一件好事吗？” / “是什么让美国革命成为可能？”
* **6–8 年级**：“第一次世界大战是不可避免的吗？” / “普通人如何塑造了民权运动？”
* **9–12 年级**：“公民不服从在什么时候是合理的？” / “重建时期是成功了还是失败了——对谁而言？”

---

## 三、 学段导向与教学调适 (Grade-Band Guidance)

根据学段调适教学复杂度与史料类型：

### 1. K–2 年级
* 背景知识通过教师大声朗读或全班讨论呈现，而非独立阅读；
* 史料类型：照片、插图、文物、口述历史——避免密集文本；
* 分析问题在写作前先进行口头讨论；
* 出门考：画图 + 1–2 句听写/书写句子。

### 2. 3–5 年级
* 背景知识：短小信息文本（蓝思 Lexile 600–850）或教师微讲座；
* 史料类型：可理解的一手史料（对较难词汇提供句级注释）；照片和短文档；
* 练习题与出门考：书面回答，使用 **CER (Claim-Evidence-Reasoning)** 格式写作 1 个段落；
* 词汇：5–6 个词，在阅读史料前先进行交互。

### 3. 6–8 年级
* 背景知识：独立阅读与标注文本；
* 史料类型：更复杂的 **一手史料（Primary sources）**（信件、演讲、政治漫画、数据）；独立进行基础史料考证（Sourcing）；
* 出门考：短结构化书面回答（1–2 段），基于证据（**Claim 论点 + 2 个 Evidence 论据**）；
* 强调学科专有词汇（如：**Corroborate 互证**, **Perspective 视角**, **Contextualize 语境化**）。

### 4. 9–12 年级
* 史料类型：具备挑战性的一手与二手史料；学生独立进行考证（Sourcing）、语境化（Contextualizing）与互证（Corroborating）；
* 分析问题引导学生构建辩论并承认反面证据（Counterevidence）；
* 出门考：包含论点、引用证据、推理及复杂性反思的完整书面回答；
* 假定或快速复习大学级学科词汇。

---

## 四、 章节结构与教案规范 (Section Structure)

1. **一览表 (At a glance)**：`special` Callout 原样引用一次地方标准原文；一行式课程弧线；C3 探究重点；材料清单。
2. **核心问题与支撑性问题 (Compelling & supporting questions)**：单元级核心问题 + 本课探究的具体支撑问题。
3. **教学目标与教师背景 (Lesson goals & background)**：SWBAT 目标；假定的前置知识；2–3 个预设挑战（*学生表现* / *原因* / *教师动作*）；4–6 个核心词汇。
4. **史料集 (Source set - 2 个史料)**：史料真实且具体标注（标题、作者、日期、档案馆）。公版文本使用 `source_card` 呈现摘要；图像、政治漫画或版权文本在材料清单中命名。结尾说明两个史料之间的**张力与对比关系（Tension or Contrast）**。
5. **教学过程 (Lesson sequence)**：背景知识讲授 $\to$ 史料分析与 2–3 个引导问题（**观察 $\to$ 史料考证/语境化 $\to$ 互证并联结至支撑问题**） $\to$ 讨论 $\to$ 出门考。
6. **出门考 (Exit ticket)**：学生结合史料证据回答本课支撑问题。
7. **设计说明 (Design notes)**：说明 2–3 个基于 C3 探究弧线的设计意图。

---

## 五、 JSON 映射规范 (`shared` 注册与文档组装)

* `shared.subject`: `"Social Studies"`。
* 核心探究问题注册为 `shared.compelling_question`。
* 史料卡片注册为 `shared.source1`:
  ```json
  {
    "type": "source_card",
    "title": "史料标题",
    "author": "作者",
    "date": "日期",
    "origin": "档案馆出处",
    "excerpt": "史料摘录正文..."
  }
  ```
* 史料分析表注册为 `shared.source_analysis_table`: `{type: "fill_table", ...}`。

---
*中文规范编制完成，归档至 `docs/zh_references_social_studies.md`。*
