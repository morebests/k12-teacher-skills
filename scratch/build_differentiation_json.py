import json
import os

def main():
    differentiation_data = {
        "theme": {
            "primary": "#1A5276"
        },
        "shared": {
            "grade": "八年级（初中数学）",
            "subject": "Mathematics",
            "standard_code": "CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册",
            "standard_text": "理解一次函数 y = kx + b (k ≠ 0) 的概念与解析式结构，掌握斜率 k 与 y 轴截距 b 的几何意义及其对函数图象和增减性的影响，能够准确绘制一次函数图象并解决基础几何与实际问题。",
            "prerequisite_standard": "7.RP.A.2 (正比例函数 y = kx 的概念及坐标平面描点)",
            "duration": 45,
            
            "anchor_activity": {
                "type": "group",
                "blocks": [
                    {
                        "type": "callout",
                        "kind": "student-task",
                        "label": "🌟 拓展探究（早期完成者 Anchor Activity）",
                        "text": "分段计费一次函数模型：某城市用水实行阶梯水价，按月计算：15 立方米以内（含 15 立方米）按 2.5 元/m³ 收费；超出 15 立方米部分按 4 元/m³ 收费。设月用水量为 x（m³），水费为 y（元）。\n(1) 当 0 ≤ x ≤ 15 时，写出 y 关于 x 的解析式。\n(2) 当 x > 15 时，写出 y 关于 x 的解析式，并指出斜率 k 与 y 轴截距 b。\n(3) 简述斜率 k 从 2.5 变为 4 对应着怎样的实际意义？"
                    },
                    {
                        "type": "workspace",
                        "size": "med",
                        "ruled": True
                    }
                ]
            },
            
            "reflect_prompt": {
                "type": "group",
                "blocks": [
                    {
                        "type": "paragraph",
                        "text": "【反思与总结】回顾今天的学习，你在识别斜率 k 与截距 b 的几何意义时遇到了什么困难？你是如何解决的？"
                    },
                    {
                        "type": "workspace",
                        "size": "med",
                        "ruled": True
                    }
                ]
            },

            "scaffold_group_a_p1": {
                "type": "callout",
                "kind": "student-note",
                "label": "💡 描点作图三步卡与答题框架（Group A 脚手架）",
                "text": "步骤 1：寻找 y 轴截距，令 x = 0，求出交点坐标 (0, b)；\n步骤 2：令 y = 0，求出 x 轴交点坐标 (-b/k, 0)；\n步骤 3：在直角坐标系中标出两点，过两点画一条直线。\n【答题句式框架】：因为解析式符合 y = kx + b 的形式，其中 k = _____，b = _____，所以它______（填“是”或“不是”）一次函数。"
            },

            "scaffold_group_a_p3": {
                "type": "callout",
                "kind": "student-note",
                "label": "💡 单调性与斜率关系卡（Group A 脚手架）",
                "text": "【答题句式框架】：因为斜率 k = -5 < 0，所以随着时间 x 的增大，剩余水量 y 随之______（填“增大”或“减小”）；k = -5 表示每增加 1 小时，水池蓄水量______（填“增加”或“减少”）5 立方米。"
            },

            "anchor_task": {
                "teacher": "【情境引入】呈现小明从距离学校 3 km 处以 2 km/h 速度行进的情境。引导学生填表写出 y = 2x + 3。全班对比 y = 2x 与 y = 2x + 3 的联系。",
                "student": {
                    "type": "callout",
                    "kind": "student-task",
                    "label": "探究情境：小明的步行路线",
                    "text": "小明从距离学校 3 千米的地方出发，以每小时 2 千米的速度向远离学校的方向步行。设步行时间为 x（小时），距离学校的距离为 y（千米）。\n(1) 填写表格：当 x = 0 时，y = ___；x = 1 时，y = ___；x = 2 时，y = ___；x = 3 时，y = ___。\n(2) 写出 y 关于 x 的函数关系式：__________________。\n(3) 【同桌交流】观察解析式 y = 2x + 3，它与正比例函数 y = 2x 有什么区别和联系？"
                }
            },

            "t1": {
                "teacher": "Case 1（基础基准题）：出租车收费抽象一次函数 y = 2x + 6，识别 k=2, b=6。",
                "student": "1. 某出租车起步价为 6 元（包含 2 公里），之后每公里收费 2 元。设行驶超出 2 公里的里程为 x（公里），总车费为 y（元）。\n(1) 写出 y 关于 x 的函数解析式，并指出斜率 k 与 y 轴截距 b 的值。\n(2) 判断该函数是否为一次函数？为什么？"
            },

            "t2": {
                "teacher": "Case 2（图象与坐标轴交点）：已知 y = 3x - 6，求坐标轴交点 (2,0) 和 (0,-6) 并画出直线，判定经过象限。",
                "student": "2. 已知一次函数解析式为 y = 3x - 6。\n(1) 求该函数图象与 x 轴、y 轴的交点坐标。\n(2) 在直角坐标系中画出直线的示意图，并说明它经过哪几个象限、不经过第几象限。"
            },

            "t3": {
                "teacher": "Case 3（负斜率与单调性）：水池排水 y = -5x + 40，分析单调减性与 k=-5 的实际含义。",
                "student": "3. 一个水池蓄水 40 立方米，每小时排水 5 立方米。设排水时间为 x（小时），剩余水量为 y（立方米）。\n(1) 写出解析式 y = -5x + 40（注明 x 的实际取值范围）。\n(2) 随着排水时间 x 的增大，剩余水量 y 是增大还是减小？斜率 k = -5 表达什么实际变化含义？"
            },

            "t4": {
                "teacher": "Case 4（综合坐标判定与象限分布）：y = -2x - 4，代入点检验并判断经过象限。",
                "student": "4. 已知直线解析式为 y = -2x - 4。\n(1) 判断点 A(-1, -2) 和点 B(2, 0) 是否在该直线上，写出代入验证过程。\n(2) 该直线不经过第______象限。"
            },

            "t4_group_c_extension": {
                "type": "group",
                "blocks": [
                    {
                        "type": "callout",
                        "kind": "student-task",
                        "label": "🚀 Group C 拓展挑战：直线平行与参数探究",
                        "text": "(3) 已知直线 L1: y = -2x - 4 与直线 L2: y = k2*x + b2 平行，且直线 L2 经过点 (0, 5)。求直线 L2 的解析式，并说明两直线斜率 k1 与 k2 的代数关系。"
                    },
                    {
                        "type": "workspace",
                        "size": "med",
                        "ruled": True
                    }
                ]
            },

            "exit_ticket_group_a": {
                "teacher": "Group A 出门考：基础鉴别——识别 y = 2x + 3 的斜率 k=2 和 b=3，并在画出的坐标系中做简单描点。",
                "student": "【课堂出门考 Exit Ticket - 基础巩固】\n1. 已知一次函数 y = 2x + 3：\n(1) 斜率 k = ______，y 轴截距 b = ______。\n(2) 当 x = 0 时，y = ______，所以直线与 y 轴交点坐标为 (0, _____)。\n(3) 当 x 增大时，y 随之______（填“增大”或“减小”）。"
            },

            "exit_ticket_group_b": {
                "teacher": "Group B 出门考：标准鉴别——辨析非线性函数与负分数斜率一次函数 y = -1/2 x + 3 的象限分布。",
                "student": "【课堂出门考 Exit Ticket - 标准检测】\n1. 下列函数中：① y = -1/2 x + 3； ② y = 2x^2 + 1； ③ y = 4/x； ④ y = 6x。\n(1) 属于一次函数的是：______；属于正比例函数的是：______。\n(2) 对于一次函数 y = -1/2 x + 3：斜率 k = ______，截距 b = ______；图象经过第_________象限。"
            },

            "exit_ticket_group_c": {
                "teacher": "Group C 出门考：深度鉴别——含参一次函数 y = (m-2)x + (m+1) 的图象经过象限讨论与交点几何面积。",
                "student": "【课堂出门考 Exit Ticket - 深度拓展】\n1. 已知一次函数 y = (m - 2)x + (m + 1)：\n(1) 若该函数 y 随 x 增大而减小，求 m 的取值范围。\n(2) 若该函数图象与 y 轴交于正半轴，求 m 的取值范围。\n(3) 当 m = -1 时，求该直线与两坐标轴围成的三角形面积。"
            },

            "vocabulary": {
                "type": "table",
                "rows": [
                    ["**一次函数 (Linear Function)**", "形如 y = kx + b（k, b 为常数且 k ≠ 0）的函数，图象在直角坐标系中是一条直线。"],
                    ["**斜率/变化率 (k)**", "自变量 x 每增加 1 单位时 y 的变化量。k > 0 时直线左低右高；k < 0 时直线左高右低。"],
                    ["**y 轴截距 (b)**", "直线与 y 轴交点的纵坐标 (0, b)，即 x = 0 时的初始状态值。"]
                ]
            },

            "misconceptions": {
                "type": "table",
                "headers": ["预设误区表现", "产生原因分析", "教师分层纠偏策略"],
                "rows": [
                    ["误把 b 当作直线与 x 轴的交点", "混淆纵坐标交点 (0, b) 与横坐标交点 (x, 0)", " Group A: 使用代入法验证 x=0 时 y=b；Group B/C: 推导 x 轴交点为 (-b/k, 0)"],
                    ["认为 k < 0 时图象不经过第一象限", "误以为负斜率必然只分布在二三四象限，忽略了截距 b > 0 的情况", "对比 y = -2x - 4 (二三四) 与 y = -2x + 4 (一二四)，观察 b 的作用"],
                    ["混淆一次函数与正比例函数", "不理解正比例函数是 b = 0 时的特例", "用 Venn 图展示：正比例函数是一次函数的特殊子集"]
                ]
            }
        },

        "documents": [
            # 1. 教师分层教案 Teacher Plan
            {
                "id": "teacher_plan",
                "audience": "teacher",
                "eyebrow": "初中数学分层教学设计",
                "title": "一次函数的概念、图象与性质（8年级三阶分层备课方案）",
                "meta": "时长: 45分钟 | 标准: CCSS.MATH.CONTENT.8.F.A.3 | 模式: Tomlinson 三阶分层",
                "theme": {"font_family": "SimSun", "cjk_font_family": "SimSun"},
                "sections": [
                    {
                        "heading": "一、 课程标准与分层架构概览",
                        "blocks": [
                            {
                                "type": "callout",
                                "kind": "special",
                                "label": "目标课程标准 (Target Standard)",
                                "text": "CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册: 理解一次函数 y = kx + b (k ≠ 0) 的概念与解析式结构，掌握斜率 k 与 y 轴截距 b 的几何意义及其对函数图象和增减性的影响。"
                            },
                            {
                                "type": "paragraph",
                                "text": "本教案基于 Tomlinson 差异化教学理论与 UDL 通用学习设计范式构建。在保持核心标准一致的前提下，为 Group A (Below)、Group B (At)、Group C (Above) 提供差异化的具象表征与认知挑战路线。"
                            },
                            {
                                "type": "table",
                                "headers": ["分层群体", "CRA 认知切入点", "核心脚手架与策略", "预期达标产出"],
                                "rows": [
                                    ["Group A (基础组)", "具象 (C) → 表征 (R)", "描点作图三步卡、答题句式框架、数轴与坐标网格辅助", "能识别 k 与 b，准确在坐标纸描点画图，判断基本增减性"],
                                    ["Group B (提高组)", "表征 (R) → 抽象 (A)", "双坐标轴交点求解、象限分布推导、自变量取值范围分析", "独立求解解析式，熟练画图并判定象限与单调性"],
                                    ["Group C (拓展组)", "抽象 (A) → 联结 (Connection)", "平行直线代数条件 k1=k2、分段函数建模、含参讨论与交点面积", "掌握直线平行几何条件，解决动态变化与实际建模综合题"]
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "二、 弹性分组与诊断依据 (Flexible Grouping)",
                        "blocks": [
                            {
                                "type": "paragraph",
                                "text": "分组依据：基于前置课《7.RP.A.2 正比例函数描点与解析式》的出口测试表现及诊断数据。注意：本分组为动态弹性分组，学生在完成 Formative Check 后可根据表现即时调整分层群体。"
                            },
                            {
                                "type": "cards",
                                "items": [
                                    {"title": "Group A 诊断标准", "text": "正比例函数描点尚不熟练，对符号抽象有畏难情绪。需强化表格与坐标卡片。"},
                                    {"title": "Group B 诊断标准", "text": "掌握正比例函数描点与解析式，能独立完成标准移项与解方程。"},
                                    {"title": "Group C 诊断标准", "text": "思维敏捷，能快速发现斜率变化对几何图象倾斜度的影响，具备代数推导能力。"}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "三、 预设认知误区与纠偏策略 (Misconception Watch-fors)",
                        "blocks": [
                            {"type": "from_shared", "key": "misconceptions"}
                        ]
                    },
                    {
                        "heading": "四、 分层教学过程与课堂实施路线",
                        "blocks": [
                            {"type": "phase_header", "name": "1. 创设情境与探究引入 (Launch)", "minutes": 7},
                            {"type": "from_shared", "key": "anchor_task"},
                            {"type": "phase_header", "name": "2. 三阶分层巩固练习 (Tiered Practice)", "minutes": 23},
                            {
                                "type": "paragraph",
                                "text": "【分层实施说明】：Group A 聚焦基础基准题并配备答题句式框架；Group B 完成标准坐标轴求解；Group C 在完成基础题后进行平行线与分段函数拓展。"
                            },
                            {"type": "from_shared", "key": "t1"},
                            {"type": "from_shared", "key": "t2"},
                            {"type": "from_shared", "key": "t3"},
                            {"type": "from_shared", "key": "t4"},
                            {"type": "phase_header", "name": "3. 概念总结与形成性检测 (Synthesize & Exit)", "minutes": 15},
                            {
                                "type": "cards",
                                "items": [
                                    {"title": "Group A 出门考", "text": "聚焦识别 k=2, b=3，填空求 y 轴交点坐标 (0,3)。"},
                                    {"title": "Group B 出门考", "text": "辨析非线性函数，求解 y = -1/2 x + 3 的经过象限。"},
                                    {"title": "Group C 出门考", "text": "讨论含参函数 y = (m-2)x + (m+1) 的单调性与坐标轴围成三角形面积。"}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "五、 设计意图与理论依据 (Why This Works)",
                        "blocks": [
                            {
                                "type": "paragraph",
                                "text": "【Why this works (1)】：降阶梯不降标准（R2）。Group A 虽然配备了描点作图卡，但依然需要完整解答负斜率与负截距（k<0, b<0）的结构最难题，确保核心标准不缺失。"
                            },
                            {
                                "type": "paragraph",
                                "text": "【Why this works (2)】：保持情境一致性与无痕改编（R6）。三组学生均使用出租车收费、水池排水、汽车油箱等完全相同的实际真实情境，避免了传统分层中对基础组学生的“标签化”心理影响。"
                            },
                            {
                                "type": "paragraph",
                                "text": "* Standard grounding: CCSS.MATH.CONTENT.8.F.A.3. Generated without the Learning Commons KG. Standard text, prerequisite grounding, and misconceptions reflect general best practice."
                            }
                        ]
                    }
                ]
            },

            # 2. Group A 讲义 (Below Tier Worksheet)
            {
                "id": "worksheet_group_a",
                "audience": "student",
                "eyebrow": "八年级（初中数学） · CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册",
                "title": "一次函数的概念、图象与性质（课堂讲义 - 基础巩固 Group A）",
                "meta": "姓名：_________ | 班级：_________ | 日期：_________",
                "sections": [
                    {
                        "heading": "一、 课堂探究：小明的步行路线",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "anchor_task"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "二、 核心概念与词汇参考",
                        "blocks": [
                            {"type": "from_shared", "key": "vocabulary"}
                        ]
                    },
                    {
                        "heading": "三、 分层巩固练习",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "scaffold_group_a_p1"},
                                    {"type": "from_shared", "key": "t1"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t2"},
                                    {"type": "workspace", "size": "large"}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "scaffold_group_a_p3"},
                                    {"type": "from_shared", "key": "t3"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t4"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "四、 拓展探究（早期完成者）",
                        "blocks": [
                            {"type": "from_shared", "key": "anchor_activity"}
                        ]
                    },
                    {
                        "heading": "五、 课堂出门考 (Exit Ticket)",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "exit_ticket_group_a"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {"type": "from_shared", "key": "reflect_prompt"}
                        ]
                    }
                ]
            },

            # 3. Group B 讲义 (At Tier Worksheet)
            {
                "id": "worksheet_group_b",
                "audience": "student",
                "eyebrow": "八年级（初中数学） · CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册",
                "title": "一次函数的概念、图象与性质（课堂讲义 - 标准提升 Group B）",
                "meta": "姓名：_________ | 班级：_________ | 日期：_________",
                "sections": [
                    {
                        "heading": "一、 课堂探究：小明的步行路线",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "anchor_task"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "二、 巩固练习与图象绘制",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t1"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t2"},
                                    {"type": "workspace", "size": "large"}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t3"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t4"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "三、 拓展探究（早期完成者）",
                        "blocks": [
                            {"type": "from_shared", "key": "anchor_activity"}
                        ]
                    },
                    {
                        "heading": "四、 课堂出门考 (Exit Ticket)",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "exit_ticket_group_b"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {"type": "from_shared", "key": "reflect_prompt"}
                        ]
                    }
                ]
            },

            # 4. Group C 讲义 (Above Tier Worksheet)
            {
                "id": "worksheet_group_c",
                "audience": "student",
                "eyebrow": "八年级（初中数学） · CCSS.MATH.CONTENT.8.F.A.3 / 人教版八年级下册",
                "title": "一次函数的概念、图象与性质（课堂讲义 - 深度拓展 Group C）",
                "meta": "姓名：_________ | 班级：_________ | 日期：_________",
                "sections": [
                    {
                        "heading": "一、 课堂探究：小明的步行路线",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "anchor_task"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "二、 深度巩固与直线平行探究",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t1"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t2"},
                                    {"type": "workspace", "size": "large"}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t3"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "t4"},
                                    {"type": "from_shared", "key": "t4_group_c_extension"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            }
                        ]
                    },
                    {
                        "heading": "三、 拓展探究（早期完成者）",
                        "blocks": [
                            {"type": "from_shared", "key": "anchor_activity"}
                        ]
                    },
                    {
                        "heading": "四、 课堂出门考 (Exit Ticket)",
                        "blocks": [
                            {
                                "type": "group",
                                "blocks": [
                                    {"type": "from_shared", "key": "exit_ticket_group_c"},
                                    {"type": "workspace", "size": "med", "ruled": True}
                                ]
                            },
                            {"type": "from_shared", "key": "reflect_prompt"}
                        ]
                    }
                ]
            }
        ]
    }

    out_path = "/Users/libo/Mathematics/k12-teaching/output_linear_functions/differentiation.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(differentiation_data, f, ensure_ascii=False, indent=2)
    print(f"Successfully generated {out_path}")

if __name__ == "__main__":
    main()
