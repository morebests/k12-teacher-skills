# 语文与语言艺术学科教学法规范（中文翻译与适配参考）

> **原始规范**：`.agents/skills/k12-lesson-planning/references/ela.md`  
> **适用模块**：`k12-lesson-planning` ELA/语文/英语学科备课流  
> **文件说明**：本文件为 `ela.md` 的中文完整镜像与术语适配版，指导 ELA/语言艺术课时的教学法设计、学段分支与 `lesson.json` 数据映射。  

---

## 一、 澄清阶段 (Clarify)

在向教师提出任何澄清问题之前，先从所有可用的对话信号中评估以下信息：

### 1. 州/地方标准检测 (State Detection)
扫描对话中是否有任何州/地方信号——教师提到州名、使用特定州的代码（如 **TEKS**, **SOL**, **OAS**, **CA-CCSS** 等）。若发现，保存为 `state = [州名]`，并在知识图谱（Knowledge Graph, KG）标准查询中作为 `jurisdiction`（管辖区）参数传入。

### 2. 学段架构 (Grade Band)
根据年级确定适用的学段：
* **K–2 年级**：基础识字与阅读——拼读/解码（**Phonics/Decoding**，RF 标准）或大声朗读/听读理解（**Read-Aloud/Comprehension**，RL/RI 标准）；
* **3–5 年级**：过渡期阅读理解（**Transitional Comprehension**）；
* **6–8 年级**：文学与修辞分析（**Literary and Rhetorical Analysis**）；
* **9–12 年级**：复杂批判性分析与议论文论证（**Sophisticated Analysis and Argument**）。

### 3. 锚定文本 (Anchor Text)
评估教师是否指定了课文文本。若未指定，从专业知识中选择适合该年级与标准的文本——或从知识图谱的课程材料接口提取。在教案第一部分标记为 `[建议文本]`。
* 公版文本（Public-Domain Text）：直接呈现于学生讲义；
* 版权文本（Copyrighted Text）：必须完整标注书名、作者、出版年份与出处，由教师提供复印件。

### 提问优先级与默认设定
按以下优先级提问：（1）年级（若缺失）；（2）主题或课文文本（若缺失）；（3）K-2 课型（若标准未明确）；（4）州/地方框架（若无法推断）。默认应用：时长 45–60 分钟（K-2 建议 45 分钟），通用访问设计 (UDL)，CCSS 标准框架。

---

## 二、 学段架构与课型规范 (Grade Band Structures)

### 1. K–2 年级：基础识字与听读理解 (Foundational Literacy)

根据目标标准确定课型：
* **RF 标准 (Reading Foundational Skills，阅读基础技能)** $\to$ **课型 A：拼读与解码 (Phonics/Decoding)**
* **RL/RI 标准 (Reading Literature / Informational Text，文学/信息类阅读)** $\to$ **课型 B：大声朗读与听读理解 (Comprehension via Read-Aloud)**

#### 课型 A：拼读与解码（RF 标准）
* **字词网格显示（Display Large Grid）**：讲义上的拼读字词列表必须采用 `display: "large"` 放大字号的表格网格呈现，方便儿童指读，严禁混在段落中。
* **音形映射（Phoneme-Grapheme Mapping）**：每次集中教授 1 个核心发音模式（如 `a_e` 魔法 e）；出门考包含指读朗读 3–4 个目标模式词汇（含 1 个对比词，如 short-a 对比 a_e）。
* **全语言大块结构（60–80 分钟完整课）**：音素意识（**Phonological Awareness**，纯口头无印刷） $\to$ 拼读（**Phonics**，显式音形映射；解码与拼写结合；真词与假词） $\to$ 可解码阅读练习（**Decodable Practice**，仅使用已学模式的连贯文本） $\to$ 大声朗读（**Read-Aloud**，复杂高品质文本；口头基于文本的提问） $\to$ 词汇与讨论（2 个 **Tier 2 核心通用学术词**） $\to$ 共同写作（**Shared Writing**，合作构建 1–2 句） $\to$ 出门考。

#### 课型 B：大声朗读与听读理解（RL/RI 标准）
* 典型流程：拼读预热（5分钟） $\to$ 大声朗读（教师朗读锚定文本，在预设节点停顿，提出口头基于文本的提问） $\to$ 基于文本的讨论（口头 Think-Pair-Share；提问遵循：整体理解 $\to$ 关键细节 $\to$ 词汇 $\to$ 简单推断） $\to$ 词汇教学（2 个 Tier 2 词汇） $\to$ 共同写作 $\to$ 出门考。

#### K–2 硬性非协商规范（Non-Negotiables）：
严禁使用“三线索猜词法”（**Three-cueing**，即禁止通过看图、看上下文或首字母猜词）；拼读练习使用**可解码文本（Decodable text）**，严禁使用分级预测文本；大声朗读文本必须精心挑选复杂富有内容的文本。

---

### 2. 3–5 年级：过渡期阅读理解 (Transitional Comprehension)

典型流程：引入（激活先验知识，让学生首次接触文本） $\to$ 细读（**Close Reading**，年级复杂度锚定文本，无降级；首次读掌握大意，二次读带指定标注目的） $\to$ 结构化讨论（全员先写再说 **Think-Write-Pair-Share**；提问遵循：整体理解 $\to$ 关键细节 $\to$ 词汇/结构 $\to$ 作者技巧） $\to$ 核心词汇（2 个 Tier 2 词汇，学生需在写作中应用） $\to$ 写作任务（基于文本：“结合第__和第__段的证据，解释作者如何...”） $\to$ 出门考（推断或技巧分析）。

#### 3–5 硬性非协商规范（Non-Negotiables）：
所有学生阅读统一的复杂文本——通过重读、讨论和词汇提供支撑，严禁使用更简单的替代文本；仅使用**基于文本的提问 (Text-Dependent Questions, TDQs)**；讨论前强制全员先写再说。

---

### 3. 6–8 年级：文学与修辞分析 (Literary and Rhetorical Analysis)

典型流程：引入（核心探究问题；短小快写，结尾重温） $\to$ 细读（带指定分析视角做标注——论点发展、修辞技巧、核心思想证据） $\to$ 结构化讨论（Think-Write-Pair-Share 进入全班讨论；高年级/强组可使用**鱼缸讨论法 Fishbowl** 或 **苏格拉底研讨会 Socratic Seminar**） $\to$ 词汇与修辞技巧（分析其效果而非仅识别） $\to$ 写作任务（**Claim 论点 + Evidence 论据 + Reasoning 论证**；8 年级引入 **Counterclaim 反驳论点**） $\to$ 形成性复盘（回到引入快写：你的思考发生了什么变化？）。

#### 6–8 硬性非协商规范（Non-Negotiables）：
要求深入分析而非仅写摘要；任务必须包含需引用文本支撑的可争论论点；尽量将文学文本与信息类文本配对；8 年级议论文必须包含反驳论点。

---

### 4. 9–12 年级：修辞精细化与严密论证 (Rhetorical Sophistication)

典型流程：引入（精准且具备真实可争论性的问题；学生独立快写） $\to$ 细读（针对具体修辞视角进行多轮标注；保持文本原汁原味的复杂度） $\to$ 学术研讨会（生生互动，教师引导而非主导；Socratic Seminar 引用具体行号） $\to$ 修辞与语言（精细修辞技巧；分析作者意图与对特定听众的效果） $\to$ 写作任务（长篇分析或议论文；包含 Counterclaim） $\to$ 形成性自我评估。

#### 9–12 硬性非协商规范（Non-Negotiables）：
分析*如何*与*为何*（分析对特定修辞语境下特定听众的影响）；完整复杂文本（严禁绕过难段，严禁以摘要代替原文）；11 年级起强制包含反驳论点。

---

## 三、 章节结构与教案规范 (Section Structure)

1. **一览表 (At a glance)**：在 `special` Callout 中原样引用一次标准原文；一行式课程弧线带分钟数；锚定文本（书名+体裁+蓝思值 Lexile）；材料清单。
2. **学习目标 (Learning goal)**：**Big Idea（核心大概念，1句话）**；来自于 KG 拆解的 **SWBAT（学生将能够）** 细目；**Prerequisite（前置标准代码与说明）**。
3. **词汇与预设挑战 (Vocabulary & anticipated challenges)**：2–3 个 **Tier 2 目标学术词**；3 个针对本文本的误区，格式为：*学生表现* / *产生原因* / *教师纠偏策略*。
4. **教学过程 (Lesson sequence)**：涵盖各阶段；学生工作的每个阶段包含 3+ 个观察点（**Look-fors**）；讨论阶段包含基于文本的具体提问（TDQs）。
5. **设计说明 (Design notes)**：最后一部分，说明 2–3 个基于阅读科学（**Science of Reading**）或文本复杂度的设计意图。

---

## 四、 JSON 映射规范 (`shared` 注册与文档组装)

* `shared.subject`: `"ELA"`。
* 锚定文本注册为 `shared.passage`: `{type: "source_card", title, author, excerpt}`（若为版权文本则仅在教案中命名）。
* 基于文本的提问/写作注册为 `shared.q1`..`qN`: `{student: <提示词>, teacher: <优秀回答应引用的文本内容>}`。
* `shared.exit_ticket`: `{student: <出门考提示>, teacher: <收集说明>}`。
* **文档生成**：K-2 口头听读课可不输出 `student_materials`；3-12 阅读写作课输出 `student_materials`，若包含原文可同时输出 `source_packet`（源文本包）。

---
*中文规范编制完成，归档至 `docs/zh_references_ela.md`。*
