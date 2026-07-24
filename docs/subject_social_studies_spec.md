# 社会研究 (Social Studies) 领域知识库与教学设计规范

> **文件名**：`docs/subject_social_studies_spec.md`  
> **适用版本**：v1.0  
> **关联源文件**：`references/social_studies.md` (包含 `k12-lesson-planning` 与 `k12-lesson-differentiation`)  

---

## 一、 学科定位与核心教学法

社会研究（Social Studies - 包含历史、政治/公民学、地理、经济学）学科的设计核心建立在 **C3 框架 (College, Career, and Civic Life Framework)** 的 **四维探究弧线 (Inquiry Arc)** 基础之上。

### 核心教学法要求
1. **核心探究问题（Compelling Inquiry Question）**：课程必须围绕一个具有现实意义、引发争论的探究问题展开（如“1765 年印花税法案究竟是合理的赋税还是压迫？”）。
2. **一手史料与二手史料解析（Primary & Secondary Source Analysis）**：必须至少引入一段真实的历史文本/文献摘要，使用专用 UI Block **`source_card`** 呈现给学生。
3. **证据评估与有根据的行动（Evidence Evaluation & Informed Action）**：学生必须从史料中抽取证据，形成历史解释，并探讨其对当代社会/公民行动的启示。

---

## 二、 C3 四维探究弧线架构 (C3 Four-Dimension Arc)

```
                            [C3 探究弧线架构]
                                    │
    ┌───────────────────────────────┼───────────────────────────────┐
    ▼                               ▼                               ▼
【维度 1：提出问题】             【维度 2：学科概念】            【维度 3：史料与证据】
制定探究问题与规划             历史/地理/政治/经济工具          一手史料阅读与证据评估
                                                                (使用 source_card)
                                                                    │
                                                                    ▼
                                                            【维度 4：沟通结论】
                                                            形成历史解释与公民行动
```

### 1. 维度 1：提出问题 (Developing Questions)
* 确立核心探究问题与支撑性问题（Supporting Questions）。

### 2. 维度 2：应用学科概念与工具 (Applying Disciplinary Concepts)
根据课程子领域切入：
* **历史 (History)**：因果变化（Change & Continuity）、历史背景化（Contextualization）；
* **政治/公民 (Civics)**：政府职能、公民权利与法律逻辑；
* **地理 (Geography)**：人地关系、空间分布与地图解读；
* **经济 (Economics)**：资源稀缺性、激励机制与市场供求。

### 3. 维度 3：评估史料与应用证据 (Evaluating Sources & Using Evidence)
* 强制使用 `source_card` 结构展示史料（标题、作者、日期、原件来源、正文摘要）。
* 练习题中要求学生对比不同视角（Multiple Perspectives）的史料。

---

## 三、 数据映射与 `lesson.json` Schema 落地

在 JSON 中，社会研究组件的映射规范如下：

```json
{
  "shared": {
    "subject": "Social Studies",
    "compelling_question": "印花税法案是维护帝国秩序的合理税收，还是对殖民地权利的侵犯？",
    "stamp_act_source": {
      "type": "source_card",
      "title": "《印花税法案抗议请愿书》 (Petition of the Stamp Act Congress)",
      "author": "印花税法案代表大会",
      "date": "1765 年 10 月 19 日",
      "origin": "纽约殖民地代表大会档案",
      "excerpt": "“无代表不纳税是英国臣民不可剥夺的古老权利...”"
    },
    "source_analysis_table": {
      "type": "fill_table",
      "headers": ["史料来源", "作者立场/视角", "核心证据观点", "史料的局限性/偏见"],
      "blank_rows": 3,
      "row_height_pt": 35
    }
  }
}
```

---

## 四、 使用场景与流向

* **新建课场景**：触发 `k12-lesson-planning` $\to$ 识别社会研究标准 $\to$ 构建 C3 四维探究弧线与 `source_card` 史料卡片 $\to$ 生成完整备课包。
* **分层改编场景**：触发 `k12-lesson-differentiation` $\to$ 为 Group A 提供史料重点词汇注释（Glossary）与证据抽取句式框架；为 Group C 提供冲突史料对比与历史修正主义（Historiography）辩析。

---
*文档编制完成，归档至 `docs/subject_social_studies_spec.md`。*
