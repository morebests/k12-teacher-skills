import json
import os
import subprocess

lesson_data = {
  "shared": {
    "grade": "八年级（初中数学）",
    "subject": "Mathematics",
    "duration": 45,
    "standard_code": "CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册",
    "standard_text": "理解一次函数 y = kx + b (k ≠ 0) 的概念与解析式结构，掌握斜率 k 与 y 轴截距 b 的几何意义及其对函数图象和增减性的影响，能够准确绘制一次函数图象并解决基础几何与实际问题。",
    "smps": [
      "SMP1 抽象与问题解决",
      "SMP7 发现并利用代数与几何结构",
      "SMP8 在重复推理中发现规律与表达"
    ],
    "prerequisite_standard": "7.RP.A.2 (正比例函数 y = kx 的概念及坐标平面描点)",
    "anchor_task": {
      "teacher": [
        "在黑板呈现情境：小明从距离学校 3 km 处出发，以 2 km/h 的速度向远离学校方向步行。设步行时间为 x（小时），距学校距离为 y（千米）。",
        "引导学生填写数据表（x = 0, 1, 2, 3），导出解析式 y = 2x + 3。",
        "组织同桌交流（Turn-and-Talk）：对比 y = 2x + 3 与正比例函数 y = 2x，解析式与图象有什么相同和不同？常数 3 有什么几何意义？",
        "收集学生回答，重点放大“截距”与“起点”的联系，顺势引出一次函数定义。"
      ],
      "student": {
        "type": "callout",
        "kind": "student-task",
        "label": "探究情境：小明的步行路线",
        "text": "小明从距离学校 3 千米的地方出发，以每小时 2 千米的速度向远离学校的方向步行。设步行时间为 x（小时），距离学校的距离为 y（千米）。\n(1) 填写表格：当 x = 0 时，y = ___；x = 1 时，y = ___；x = 2 时，y = ___；x = 3 时，y = ___。\n(2) 写出 y 关于 x 的函数关系式：__________________。\n(3) 【同桌交流】观察解析式 $y = 2x + 3$，它与正比例函数 $y = 2x$ 有什么区别和联系？"
      }
    },
    "visual_scaffold": {
      "type": "data_table",
      "headers": ["x 的值", "-2", "-1", "0", "1", "2"],
      "rows": [
        ["y = 2x (正比例函数)", "-4", "-2", "0", "2", "4"],
        ["y = 2x + 3 (一次函数)", "1", "3", "3", "5", "7"],
        ["y = -x + 2 (一次函数)", "4", "3", "2", "1", "0"]
      ]
    },
    "p1": {
      "student": "1. 【基础基准题：正斜率与正截距 k>0, b>0】某出租车起步价为 6 元（包含 2 公里），之后每公里收费 2 元。设行驶超出 2 公里的里程为 x（公里），总车费为 y（元）。\n(1) 写出 y 关于 x 的函数解析式，并指出斜率 k 与 y 轴截距 b 的值。\n(2) 判断该函数是否为一次函数？为什么？",
      "teacher": "Case 1（基础基准题）：考查从实际应用问题中抽象出一次函数解析式 y = 2x + 6，准确识别 k=2, b=6。"
    },
    "p2": {
      "student": "2. 【几何图象题：正斜率与负截距 k>0, b<0】已知一次函数解析式为 y = 3x - 6。\n(1) 求该函数图象与 x 轴、y 轴的交点坐标。\n(2) 在平面直角坐标系中画出直线的示意图，并说明它经过哪几个象限、不经过第几象限。",
      "teacher": "Case 2（图象与坐标轴交点）：考查令 y=0 求 x 轴交点 (2,0) 以及令 x=0 求 y 轴交点 (0,-6)，掌握 b 的几何含义。"
    },
    "p3": {
      "student": "3. 【增减性分析：负斜率与正截距 k<0, b>0】一个水池蓄水 40 立方米，每小时排水 5 立方米。设排水时间为 x（小时），剩余水量为 y（立方米）。\n(1) 写出解析式 y = -5x + 40（注明 x 的实际取值范围）。\n(2) 随着排水时间 x 的增大，剩余水量 y 是增大还是减小？斜率 k = -5 表达什么实际变化含义？",
      "teacher": "Case 3（负斜率与单调性）：考查 k = -5 < 0 时函数的单调减性（y 随 x 增大而减小），结合变化率理解实际意义。"
    },
    "p4": {
      "student": "4. 【综合坐标判定：负斜率与负截距 k<0, b<0】已知直线解析式为 y = -2x - 4。\n(1) 判断点 A(-1, -2) 和点 B(2, 0) 是否在该直线上，写出代入验证过程。\n(2) 该直线不经过第______象限。",
      "teacher": "Case 4（点与直线位置关系）：考查坐标代入检验（点A在直线上，点B不在），以及 k<0, b<0 时图象分布在二三四象限（不经过第一象限）。"
    },
    "exit_ticket": {
      "student": "【课堂出门考 Exit Ticket】\n1. 在下列函数解析式中：① y = -1/2 x + 3； ② y = 2x^2 + 1； ③ y = 4/x； ④ y = 6x。\n(1) 属于一次函数的是：______（填序号）；属于正比例函数的是：______（填序号）。\n(2) 对于一次函数 y = -1/2 x + 3：\n   a. 斜率 k = ______， y 轴截距 b = ______。\n   b. 当 x 增大时，y 随之______（填“增大”或“减小”）。\n   c. 图象与 y 轴的交点坐标为______。",
      "teacher": "Case 5（鉴别性出口测试）：区分非线性函数（二次函数、反比例函数）与一次函数，检验负分数斜率与截距坐标识别。"
    },
    "vocabulary": {
      "type": "table",
      "rows": [
        ["**一次函数 (Linear Function)**", "形如 y = kx + b（k, b 为常数且 k ≠ 0）的函数，图象在平面直角坐标系中是一条直线。"],
        ["**斜率/变化率 (k)**", "自变量 x 每增加 1 个单位时，y 的相应变化量。k > 0 时直线左低右高上升；k < 0 时直线左高右低下降。"],
        ["**y 轴截距 (b)**", "直线与 y 轴交点的纵坐标 (0, b)，代表自变量 x = 0 时的初始数值。"],
        ["**正比例函数**", "当 b = 0 时的一次函数特殊形式 y = kx，图象是一条经过原点 (0,0) 的直线。"]
      ]
    },
    "misconceptions": {
      "type": "table",
      "headers": ["常见误区表现", "产生原因分析", "教师纠偏策略（Teacher Move）"],
      "rows": [
        [
          "误把 b 当作直线与 x 轴的交点",
          "受 x 轴横坐标思维习惯影响，混淆 (0, b) 与 (b, 0)",
          "引导学生明确截距定义是“x=0 时的 y 值”，通过代入 x=0 验证交点纵坐标为 b。"
        ],
        [
          "认为 y = 5 也是一次函数",
          "忽视了定义中 k ≠ 0 的限制条件",
          "带领学生对比自变量 x 变化时 y 是否发生变化，说明 k=0 时变量 x 消失，函数退化为常值水平线。"
        ],
        [
          "认为 k < 0 时直线仍随 x 增大而增大",
          "未能真正理解负数斜率表示的反向变化关系（减速/消耗）",
          "结合水池排水或小车耗油等具体情境，用笔沿着直线“从左向右”滑动，感受纵向高度的下降过程。"
        ]
      ]
    },
    "look_fors": {
      "type": "list",
      "ordered": False,
      "items": [
        "探究阶段：观察学生是否能从实际情境表格中准确归纳出关系式 y = 2x + 3。",
        "图象绘制：观察学生描点画图时是否规范标注坐标轴、原点与关键交点 (0, b)。",
        "规律总结：观察同桌交流时学生能否用语言准确描述 k 的正负对直线倾斜方向的影响。"
      ]
    }
  },
  "documents": [
    {
      "id": "lesson_plan",
      "audience": "teacher",
      "eyebrow": "初中数学教学设计",
      "title": "一次函数的概念、图象与性质（8年级）",
      "meta": "时长: 45分钟 | 课型: 新授课 | 框架: 基础问题驱动教学",
      "sections": [
        {
          "heading": "一、课程概览与标准锚定",
          "blocks": [
            {
              "type": "callout",
              "kind": "special",
              "label": "目标课程标准 (Target Standard)",
              "text": "CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册：理解一次函数 y = kx + b (k ≠ 0) 的概念与解析式结构，掌握斜率 k 与 y 轴截距 b 的几何意义及其对函数图象和增减性的影响，能够准确绘制一次函数图象并解决基础几何与实际问题。"
            },
            {
              "type": "paragraph",
              "text": "教学流程时间规划：Launch 引入（7分钟） → Explore 探究（15分钟） → Discuss 讨论（12分钟） → Synthesize 总结（6分钟） → Exit Ticket 出门考（5分钟）。"
            },
            {
              "type": "labeled",
              "label": "教具与学具准备",
              "text": "网格坐标纸学生讲义、直尺、多媒体投影仪（展示函数图像动态平移）。"
            },
            {
              "type": "labeled",
              "label": "数学实践活动标准 (SMPs)",
              "text": "SMP1 抽象与问题解决；SMP7 发现并利用代数与几何结构；SMP8 在重复推理中发现规律与表达。"
            }
          ]
        },
        {
          "heading": "二、教学目标与前置知识",
          "blocks": [
            {
              "type": "labeled",
              "label": "核心大概念 (Big Idea)",
              "text": "一次函数 $y=kx+b$ 是描述匀速变化与初始状态累加的代数模型，其几何图象是由正比例函数 $y=kx$ 沿 $y$ 轴平移 $|b|$ 个单位得到的倾斜直线。"
            },
            {
              "type": "labeled",
              "label": "学生学习目标 (SWBAT)",
              "text": "学生能够：1. 正确识别一次函数的解析式结构并说出 $k, b$ 的取值条件； 2. 通过描点法画出一次函数图象并指出与坐标轴的交点； 3. 根据 $k$ 的符号准确判断函数的增减性。"
            },
            {
              "type": "labeled",
              "label": "前置知识与衔接 (Prerequisite)",
              "text": "前置标准 7.RP.A.2：学生已掌握正比例函数 $y=kx$ 的定义与描点画图方法。本节课在此基础上引入常数项 $b$（初始值），完成从“过原点直线”到“任意倾斜直线”的知识迁移。"
            }
          ]
        },
        {
          "heading": "三、核心词汇与预设误区",
          "blocks": [
            {"type": "h3", "text": "核心数学词汇"},
            {"type": "from_shared", "key": "vocabulary"},
            {"type": "h3", "text": "常见误区与教师纠偏"},
            {"type": "from_shared", "key": "misconceptions"}
          ]
        },
        {
          "heading": "四、课堂教学过程 (Lesson Sequence)",
          "blocks": [
            {
              "type": "phase_header",
              "name": "1. 创设情境，引入新知 (Launch)",
              "minutes": 7
            },
            {"type": "from_shared", "key": "anchor_task"},
            {
              "type": "phase_header",
              "name": "2. 描点画图，自主探究 (Explore)",
              "minutes": 15
            },
            {
              "type": "paragraph",
              "text": "引导学生使用网格坐标纸，在同一直角坐标系中画出 $y=2x$、$y=2x+3$ 与 $y=-x+2$ 的图象。观察三条直线的倾斜方向与纵轴交点。"
            },
            {"type": "from_shared", "key": "visual_scaffold"},
            {
              "type": "callout",
              "kind": "teacher-note",
              "label": "课堂观察指示 (Look-fors)",
              "text": "巡视指导：1. 检查学生描点是否准确（如 $x=0$ 时 $y=3$）；2. 观察学生是否注意到 $y=2x$ 与 $y=2x+3$ 的直线相互平行。"
            },
            {
              "type": "phase_header",
              "name": "3. 引导对比，深入讨论 (Discuss)",
              "minutes": 12
            },
            {
              "type": "paragraph",
              "text": "组织小组讨论（Think-Pair-Share），提问以下核心探究问题："
            },
            {
              "type": "list",
              "ordered": True,
              "items": [
                "对比 $y=2x$ 和 $y=2x+3$，两条直线的位置有什么关系？为什么它们倾斜程度相同？",
                "对比 $y=2x+3$ 和 $y=-x+2$，$k>0$ 与 $k<0$ 时，直线从左到右的变化趋势有什么不同？",
                "解析式中的常数 $b$ 在图象上体现在哪里？"
              ]
            },
            {
              "type": "phase_header",
              "name": "4. 归纳提升，建构概念 (Synthesize)",
              "minutes": 6
            },
            {
              "type": "paragraph",
              "text": "教师在黑板板书总结一次函数的概念与图象性质：\n1. 定义：形如 $y=kx+b$ ($k,b$ 为常数, $k \\neq 0$) 的函数称为一次函数。\n2. 截距含义：直线与 $y$ 轴交于点 $(0,b)$，$b$ 称为 $y$ 轴截距。\n3. 增减性：当 $k>0$ 时，$y$ 随 $x$ 的增大而增大；当 $k<0$ 时，$y$ 随 $x$ 的增大而减小。"
            },
            {
              "type": "phase_header",
              "name": "5. 巩固练习与检测 (Practice & Exit)",
              "minutes": 5
            },
            {"type": "from_shared", "key": "exit_ticket"}
          ]
        },
        {
          "heading": "五、教学设计说明与分层建议 (Design Notes)",
          "blocks": [
            {
              "type": "labeled",
              "label": "核心直观表征 rationale",
              "text": "本节课的核心表征是“列表-描点-图象”的数形结合。通过将正比例函数 $y=2x$ 与一次函数 $y=2x+3$ 置于同一坐标系中对比，学生能够直观感悟平移变换与截距 $b$ 的代数含义。"
            },
            {
              "type": "labeled",
              "label": "教学免责声明",
              "text": "Generated without the Learning Commons Knowledge Graph. Standards and misconceptions reflect general best practice."
            }
          ]
        }
      ]
    },
    {
      "id": "student_materials",
      "audience": "student",
      "eyebrow": "八年级数学课堂讲义",
      "title": "探究一次函数的概念、图象与性质",
      "meta": "姓名：_________ | 班级：_________ | 日期：_________",
      "sections": [
        {
          "heading": "一、情境引入与课堂探究",
          "blocks": [
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "anchor_task"},
                {"type": "answer_box", "height_pt": 90, "ruled": False}
              ]
            }
          ]
        },
        {
          "heading": "二、数据对比与图象画法",
          "blocks": [
            {"type": "from_shared", "key": "visual_scaffold"},
            {
              "type": "paragraph",
              "text": "【作图任务】请在直角坐标系中分别画出函数 $y=2x+3$ 与 $y=-x+2$ 的图象，并写出它们与 $y$ 轴的交点坐标。"
            },
            {"type": "answer_box", "height_pt": 120, "ruled": False}
          ]
        },
        {
          "heading": "三、分层巩固练习",
          "blocks": [
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "p1", "label": "问题 1"},
                {"type": "answer_box", "height_pt": 90, "ruled": True}
              ]
            },
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "p2", "label": "问题 2"},
                {"type": "answer_box", "height_pt": 100, "ruled": False}
              ]
            },
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "p3", "label": "问题 3"},
                {"type": "answer_box", "height_pt": 90, "ruled": True}
              ]
            },
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "p4", "label": "问题 4"},
                {"type": "answer_box", "height_pt": 90, "ruled": False}
              ]
            }
          ]
        },
        {
          "heading": "四、课堂出门考 (Exit Ticket)",
          "blocks": [
            {
              "type": "group",
              "blocks": [
                {"type": "from_shared", "key": "exit_ticket"},
                {"type": "answer_box", "height_pt": 100, "ruled": True}
              ]
            }
          ]
        }
      ]
    },
    {
      "id": "observation_template",
      "audience": "teacher",
      "eyebrow": "教师课堂观察表",
      "title": "一次函数概念与图象课堂观察记录",
      "meta": "观察教师：_________ | 授课班级：_________ | 日期：_________",
      "sections": [
        {
          "heading": "一、观察指南 (How to Use)",
          "blocks": [
            {
              "type": "paragraph",
              "text": "本表用于在课堂探究与小组讨论阶段观察学生的思维表现与典型错误。重点关注学生在代数表达（解析式 $y=kx+b$）与几何图象（截距 $b$ 与斜率 $k$）之间建立联结的能力。"
            }
          ]
        },
        {
          "heading": "二、课堂观察要点与记录 (Look-fors)",
          "blocks": [
            {"type": "from_shared", "key": "look_fors"},
            {
              "type": "fill_table",
              "headers": ["学生姓名", "观察到的解题/思考策略", "后续跟进与辅导措施"],
              "blank_rows": 8,
              "row_height_pt": 25
            }
          ]
        },
        {
          "heading": "三、常见误区应对策略",
          "blocks": [
            {"type": "from_shared", "key": "misconceptions"}
          ]
        },
        {
          "heading": "四、出门考结果归类分层 (Exit-Ticket Sort)",
          "blocks": [
            {"type": "from_shared", "key": "exit_ticket"},
            {
              "type": "cards",
              "items": [
                {
                  "title": "Got It (完全掌握)",
                  "text": "准确识别①④为一次函数；正确指出 $k=-1/2, b=3$；准确判断减性及交点坐标 $(0,3)$。"
                },
                {
                  "title": "Almost There (基本掌握)",
                  "text": "能识别一次函数，但混淆 $k$ 或 $b$ 的正负号（如写成 $k=1/2$），或交点错写为 $(3,0)$。"
                },
                {
                  "title": "Needs Re-teaching (需要重讲)",
                  "text": "误将 $y=2x^2+1$ 或 $y=4/x$ 选为一次函数，未掌握一次函数指数为1且自变量不在分母的特征。"
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}

os.makedirs('/Users/libo/Mathematics/k12-teaching/output_linear_functions', exist_ok=True)
json_path = '/Users/libo/Mathematics/k12-teaching/output_linear_functions/lesson.json'

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(lesson_data, f, ensure_ascii=False, indent=2)

print(f"Successfully created {json_path}")
