# 语文与语言艺术 (ELA - English Language Arts) 领域知识库与教学设计规范

> **文件名**：`docs/subject_ela_spec.md`  
> **适用版本**：v1.0  
> **关联源文件**：`references/ela.md` (包含 `k12-lesson-planning` 与 `k12-lesson-differentiation`)  

---

## 一、 学科定位与核心教学法

ELA（语文/英语语言艺术）学科的设计核心围绕**“文本文本深度阅读（Close Reading）”**、**“基于文本的循证写作（Text-Dependent Writing）”**与**“分级阅读复杂度对齐（Text Complexity Matching）”**展开。

### 核心教学法要求
1. **锚定核心文本（Anchor Text Required）**：每节 ELA 课必须围绕一篇具体的锚定文本展开。
   * **公版文本（Public-Domain Text）**：直接附在学生讲义页面上（如历史名篇、公版诗歌）；
   * **版权文本（Copyrighted Text）**：在教案与讲义上完整标注书名、作者、出版年份与精确出处章节，并由教师提供复印件。
2. **文本依附型提问（Text-Dependent Questions, TDQs）**：提问必须要求学生回到文本寻找证据（Evidence-Based），严禁脱离文本进行泛泛而谈的自由联想。
3. **强制提供写作引导框架（Sentence Frames & Graphic Organizers）**：必须至少注册一个图形组织器（如 `fill_table` 填充对比表、思维导图框架）或句式框架。

---

## 二、 课程分支与学段架构 (Grade-Band Architectures)

根据标准代码（RF / RL / RI / W / L）与年级，系统自动分流为四大学段架构：

```
                               [ELA 课程学段路由]
                                       │
        ┌──────────────────┬───────────┴───────────┬──────────────────┐
        ▼                  ▼                       ▼                  ▼
   【K–2 学段】       【3–5 学段】            【6–8 学段】       【9–12 学段】
 基础识字/听读理解     过渡期阅读理解           文学与修辞分析     复杂批判性分析与议论文
 (Type A / Type B) (Lexile 带匹配+TDQs)     (主题/结构/语气)   (逻辑评估与循证写作)
```

### 1. K–2 学段：基础识字与听读理解（Foundational Literacy）
依据标准代码自动切入两大子课型：
* **课型 A：拼读与解码（Phonics/Decoding，锚定 RF 基础标准）**
  * **字词网格显示（Display Large Grid）**：学生讲义上的拼读词汇列表必须采用 `display: "large"` 放大字号的表格网格呈现，方便低段儿童指读。
  * **音形映射（Phoneme-Grapheme Mapping）**：每次只集中教授 1 个核心发音模式（如 `a_e` 魔法 e）；出门考要求学生向教师朗读 3~4 个目标模式词汇（包含 1 个对比词）。
* **课型 B：大声朗读与阅读理解（Read-Aloud，锚定 RL/RI 标准）**：
  * 教师朗读高难度丰富文本，学生通过口头回答、指读图形、拼贴图片完成互动。

### 2. 3–5 学段：过渡期阅读理解（Transitional Comprehension）
* **Lexile 蓝思值复杂度校验**：自动校验所选文本的蓝思值是否落在该年级 CCSS 要求的带状区间（Grade-Band Lexile Range）内。
* 重点训练段落主旨提取（Central Idea）、人物动机分析与事实/观点区分。

### 3. 6–8 与 9–12 学段：修辞分析与批判性议论文（Rhetorical Analysis & Argument）
* **修辞手法与结构解析**：分析作者的修辞选择（Rhetorical Devices）、文章结构（Text Structure）与写作语气（Tone）。
* **议论文写作框架（Argumentation Framework）**：在学生讲义中提供 Claim（论点） $\to$ Evidence（论据） $\to$ Reasoning（论证）的三段式写作支架（Sentence Supports）。

---

## 三、 数据映射与 `lesson.json` Schema 落地

在 JSON 中，ELA 组件的映射规范如下：

```json
{
  "shared": {
    "subject": "ELA",
    "anchor_text_citation": "Sojourner Truth, 'Ain't I a Woman?', 1851 (Public Domain)",
    "graphic_organizer": {
      "type": "fill_table",
      "headers": ["文本段落", "作者提出的核心论点", "支撑论据 (Quote)", "我的分析"],
      "blank_rows": 4,
      "row_height_pt": 35
    },
    "p1": {
      "student": "1. 重新阅读第 3 段。作者使用了什么修辞手法？请引用文中原句说明。\n【写作引导句式】：作者在第3段通过引用“_______”这一原句，使用了_______修辞手法，目的是为了表达_______。",
      "teacher": "重点观察学生能否准确引用文中原句，防止脱离文本空谈。"
    }
  }
}
```

---

## 四、 使用场景与流向

* **新建课场景**：触发 `k12-lesson-planning` $\to$ 识别 ELA 标准代码（如 `RL.4.3`） $\to$ 确定学段与课型 $\to$ 生成带图形组织器与写作框架的完整讲义。
* **分层改编场景**：触发 `k12-lesson-differentiation` $\to$ 为 Group A 提供简化语法句式框架（Sentence Frames）与词汇提示卡（Glossary）；为 Group C 提高文本分析深度，提供多视角对比分析任务。

---
*文档编制完成，归档至 `docs/subject_ela_spec.md`。*
