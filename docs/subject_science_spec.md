# 自然科学 (Science) 领域知识库与教学设计规范

> **文件名**：`docs/subject_science_spec.md`  
> **适用版本**：v1.0  
> **关联源文件**：`references/science.md` (包含 `k12-lesson-planning` 与 `k12-lesson-differentiation`)  

---

## 一、 学科定位与核心教学法

自然科学（Science）学科的设计核心围绕 **NGSS（下一代科学教育标准）** 的 **三维学习法（3D Learning）** 以及 **OpenSciEd 现象驱动故事线（Phenomenon-Driven Storyline）** 展开。

### 核心教学法要求
1. **现象驱动（Phenomenon-Driven）**：每节科学课必须建立在一个具体的自然现象（Investigative Phenomenon）或驱动问题（Driving Question）之上，引导学生像科学家一样思考，而不是被动灌输科学结论。
2. **NGSS 三维融合（3D Learning Fusion）**：必须显式融合：
   * **学科核心概念 (DCI - Disciplinary Core Ideas)**：如生态系统能量流动、化学反应守恒。
   * **科学与工程实践 (SEP - Science and Engineering Practices)**：全称拼写，如“制定与执行调查”、“基于证据进行论证”（严禁在教案中直接使用 bare 缩写 SEP）。
   * **跨学科概念 (CCC - Crosscutting Concepts)**：全称拼写，如“因果关系”、“结构与功能”。
3. **安全规范非协商（Science Safety Mandatory）**：任何涉及动手实验（Investigation）的课程，必须在教案与讲义的材料准备处包含显式的**科学实验安全警告框（Safety Callout）**。

---

## 二、 课程分支与故事线架构 (OpenSciEd Storyline Architecture)

当匹配到 OpenSciEd 课程或 NGSS 标准（如 `MS-LS2-3`, `HS-PS1-1`）时，系统自动切入科学故事线结构：

```
                            [OpenSciEd 科学探究故事线]
                                        │
                                        ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │ 1. 单元锚定现象 (Unit Anchoring Phenomenon) & 驱动问题 (Driving Question)│
  └─────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │ 2. 本课探究现象 (Investigative Phenomenon) & 单元故事线定位              │
  └─────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │ 3. 三维探究活动 (3D Science Investigation & Data Collection)            │
  └─────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │ 4. 科学共识建立与模型构建 (Consensus Discussion & Model Building)       │
  └─────────────────────────────────────────────────────────────────────────┘
```

---

## 三、 数据映射与 `lesson.json` Schema 落地

在 JSON 中，科学组件的映射规范如下：

```json
{
  "shared": {
    "subject": "Science",
    "standard_code": "NGSS MS-LS2-3",
    "standard_text": "通过编写描述生态系统中有机物与无机物物质循环和能量流动的模型...",
    "phenomenon": {
      "type": "callout",
      "kind": "special",
      "label": "🔬 本课探究现象 (Investigative Phenomenon)",
      "text": "为什么封闭生态瓶中的小鱼和水草在没有外界喂食的情况下能够生存数周？"
    },
    "safety_warning": {
      "type": "callout",
      "kind": "teacher-note",
      "label": "⚠️ 实验室安全注意事项 (Safety Callout)",
      "text": "使用玻璃试管与水生植物实验时，必须佩戴防护眼镜；处理水质试剂后立即洗手。"
    },
    "investigation_table": {
      "type": "fill_table",
      "headers": ["观察时间 (分钟)", "光照组溶解氧浓度 (mg/L)", "黑暗组溶解氧浓度 (mg/L)", "现象记录"],
      "blank_rows": 5,
      "row_height_pt": 30
    }
  }
}
```

---

## 四、 使用场景与流向

* **新建课场景**：触发 `k12-lesson-planning` $\to$ 识别 NGSS 标准代码 $\to$ 构建探究现象与实验表格 $\to$ 生成包含三维学习法与安全警告的完整备课包。
* **分层改编场景**：触发 `k12-lesson-differentiation` $\to$ 为 Group A 提供数据采集表格预填第一行（Worked First Row）与图像辅助卡片；为 Group C 提供多变量干扰与自建科学模型任务。

---
*文档编制完成，归档至 `docs/subject_science_spec.md`。*
