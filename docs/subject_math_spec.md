# 数学学科 (Mathematics) 领域知识库与教学设计规范

> **文件名**：`docs/subject_math_spec.md`  
> **适用版本**：v1.0  
> **关联源文件**：`references/math.md` (包含 `k12-lesson-planning` 与 `k12-lesson-differentiation`)  

---

## 一、 学科定位与核心教学法

数学学科的备课设计建立在**“问题驱动教学法（Problem-Based Learning）”**与**“数形结合（Concrete-Representational-Abstract, CRA）”**基础之上。

系统严格遵循 **Illustrative Mathematics (IM)** 体系所提倡的探究弧线：
$$ Launch（引入情境） \to Explore（自主描点与探究） \to Discuss（对比与交流） \to Synthesize（抽象归纳） \to Exit\ Ticket（出门考） $$

### 核心教学法要求
1. **摒弃死记硬背**：先呈现直观情境或图表，通过问题引导学生发现结构规律（SMP7）与抽象变化率（SMP8），最后在 Synthesize 阶段才正式导出代数符号与公式。
2. **强调学生间对话（Discourse）**：讨论环节必须安排明确的生生互动策略（如 Think-Pair-Share、Turn-and-Talk、策略对比讨论）。
3. **视觉脚手架强制覆盖（Visual Scaffold Guarantee）**：每节数学课必须至少注册并包含一个直观视觉控件（如数据表 `data_table`、填空表 `fill_table` 或数轴 `number_line`）。

---

## 二、 课程分支与学段架构 (Grade-Band Architectures)

根据教师指定的年级与课程体系，系统自动应用对应的分支逻辑：

```
                              [数学课程年级路由]
                                      │
         ┌────────────────────────────┼────────────────────────────┐
         ▼                            ▼                            ▼
     【K–2 学段】                 【3–5 学段】                【6–12 学段】
    CGI 认知指导                 渐进式释放 /                建模与 formal 化 /
  未知量位置 4 大类型           阵列与面积模型              双数轴/坐标图/比例表
```

### 1. K–2 学段：CGI (Cognitively Guided Instruction) 认知指导
* **核心要求**：必须涵盖加减法应用题的 4 种基本情境（Add-to, Take-from, Put-together/Take-apart, Compare）。
* **未知数位置（Unknown Positions）**：必须包含 **Start-unknown（初始量未知，如 $? + 3 = 8$）** 或 **Change-unknown（变化量未知，如 $5 + ? = 8$）** 题型，绝不能全是简单的 Result-unknown。
* **出门考约束**：出门考题目强制锚定在 Start-unknown 或 Change-unknown 题型上。

### 2. 3–5 学段：面积模型与渐进式释放（Gradual Release）
* 引入阵列模型（Array Model）、面积模型（Area Model）与数轴作为分数的直观表征。

### 3. 6–8 与 9–12 学段：数学建模与数形结合
* 强调双数轴（Double Number Line）、比例表（Ratio Table）、平面直角坐标图（Coordinate Graphs）的融合。
* 在 Synthesize 阶段才规范符号化表达（Formalize Notation）。

---

## 三、 问题集完备枚举算法 (Problem Set Enumeration)

为防止练习题同质化或难度断层，Agent 在生成练习题（`shared.p1`~`pN`）前，必须执行**结构完备枚举算法**：

1. **枚举全范围情况（Full Span Cases）**：
   * 从**基准题（Baseline Case，每个学生都必须通过）**到**结构最难题（Hardest Discriminating Case，学生最易出错的极值/边界情况）**。
   * 以一次函数为例：必须依次枚举 $k>0,b>0 \to k>0,b<0 \to k<0,b>0 \to k<0,b<0 \to$ 负分数斜率与非线性函数鉴别。
2. **结构覆盖非协商规则（Non-Negotiable Rules）**：
   * 任何在教案文字中提到的题型，必须有对应的编号练习题呈现给学生。
   * 严禁将核心结构题归入“选做题/挑战题（Optional Challenge）”。
   * 数域必须对齐标准：若标准要求有理数，练习题中必须出现分数或小数，不能全是整数。

---

## 四、 出门考鉴别性校验 (Exit Ticket Misconception Test)

出门考位于课堂最后 5 分钟，是检验教学成效的核心断言：

* **鉴别性断言（Discriminative Test）**：出门考题目必须取自“结构最难题”，且必须通过**误区检验**——持有本课最典型认知误区（Anticipated Misconception）的学生做这道题**必须做错**。如果持误区的学生也能做对，则必须更换题目。
* **三分层评估卡片（Sort Criteria Cards）**：教案中必须提供 3 个评估桶（Got It / Almost There / Needs Re-teaching）的具体判卷标准。

---

## 五、 数据映射与 `lesson.json` Schema 落地

在 JSON 中，数学组件的映射规范如下：

```json
{
  "shared": {
    "subject": "Mathematics",
    "smps": ["SMP1 抽象与问题解决", "SMP7 发现并利用结构"],
    "anchor_task": {
      "teacher": ["呈现生活情境", "引导填表并发现变化率"],
      "student": {"type": "callout", "kind": "student-task", "text": "..."}
    },
    "visual_scaffold": {
      "type": "data_table",
      "headers": ["x", "0", "1", "2"],
      "rows": [["y = 2x + 3", "3", "5", "7"]]
    },
    "p1": {"student": "1. 题目描述...", "teacher": "Case 1 (基准题)..."},
    "exit_ticket": {"student": "【出门考】...", "teacher": "Case 5 (鉴别题)..."}
  }
}
```

---

## 六、 使用场景与流向

* **新建课场景**：触发 `k12-lesson-planning` $\to$ 读取 `references/math.md` $\to$ 枚举问题序列 $\to$ 生成完整备课包。
* **分层改编场景**：触发 `k12-lesson-differentiation` $\to$ 读取 `references/math.md` 中的 R1–R8 规则 $\to$ 针对 Group A 增加算法框架与直观图形卡片，为 Group C 增加抽象参数探究。

---
*文档编制完成，归档至 `docs/subject_math_spec.md`。*
