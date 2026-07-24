import json

json_path = '/Users/libo/Mathematics/k12-teaching/output_linear_functions/lesson.json'

with open(json_path, 'r', encoding='utf-8') as f:
    lesson_data = json.load(f)

# 1. Define diagnostic multiple-choice items and diagnostic guide

lesson_data["shared"]["p7"] = {
    "student": "7. 【诊断性选择题 1：概念与图象性质】\n已知一次函数解析式为 y = -2x + 6，下列说法中**错误**的是（   ）。\nA. 直线与 y 轴的交点坐标为 (0, 6)\nB. 随着 x 的增大，y 随之减小\nC. 直线与 x 轴的交点坐标为 (6, 0)\nD. 直线经过第一、二、四象限",
    "teacher": "【干扰项诊断说明】\n- 选项 A（正确）：$x=0 \\to y=6$。\n- 选项 B（正确）：$k=-2 < 0$，单调递减。\n- 选项 C（【关键干扰项】错选此项）：诊断为**混淆 y 轴截距与 x 轴交点**（误把 b=6 当作 x 轴交点横坐标；实际 x 轴交点应为 (3, 0)）。\n- 选项 D（正确）：$k<0, b>0$ 经过一、二、四象限。"
}

lesson_data["shared"]["p8"] = {
    "student": "8. 【诊断性选择题 2：解析式求法与点坐标检验】\n若直线 y = kx + b 经过点 A(1, 4) 且与 y 轴交于点 (0, 2)，则该一次函数的解析式为（   ）。\nA. y = 2x + 2\nB. y = 4x + 2\nC. y = -2x + 6\nD. y = 2x + 4",
    "teacher": "【干扰项诊断说明】\n- 选项 A（正确答案）：$b=2$，代入 (1,4) 得 $4=k+2 \\to k=2$。\n- 选项 B（错选此项）：诊断为**混淆点的坐标与系数**（误将 A(1,4) 的 y 坐标 4 直接当作斜率 k）。\n- 选项 C（错选此项）：诊断为**代入计算移项未变号**（误算 $k = 2 - 4 = -2$）。\n- 选项 D（错选此项）：诊断为**混淆 x 轴与 y 轴交点含义**（误把交点 (0,2) 当作 b=4 或把点 A 的 y 坐标当作 b）。"
}

lesson_data["shared"]["diagnostic_table"] = {
    "type": "table",
    "headers": ["题目与选项", "学生选择的表现", "归因诊断 (Diagnostic Misconception)", "教师针对性补救策略 (Intervention)"],
    "rows": [
        [
            "第 7 题 选 C",
            "误认为直线与 x 轴交于 (6, 0)",
            "混淆截距 b 与 x 轴交点；误将 y 轴截距 b=6 当作 x 轴交点横坐标",
            "引导学生重新在网格纸上描点，强调“与 x 轴交点纵坐标必为 0（令 y=0），与 y 轴交点横坐标必为 0（令 x=0）”。"
        ],
        [
            "第 7 题 选 B/D",
            "无法正确判断增减性或象限分布",
            "未能掌握负斜率 k=-2 表示减函数，或未能根据 k<0, b>0 准确画出示意图",
            "使用直尺在直角坐标系中模拟直线倾斜角，从左向右滑动，强化“k<0 左高右低、跨一二四象限”的数形记忆。"
        ],
        [
            "第 8 题 选 B",
            "误得出 y = 4x + 2",
            "混淆点坐标 (1, 4) 中的 y=4 与斜率 k 的含义",
            "强化待定系数法步骤：先设 y = kx + b，代入 (1, 4) 得到方程 4 = k·1 + b，强调 k 表示变化率而非坐标值。"
        ],
        [
            "第 8 题 选 C/D",
            "系数符号计算错误或截距代错",
            "一元一次方程移项变号不熟练，或混淆 A(1, 4) 与交点 (0, 2) 的代入顺序",
            "要求学生在草稿纸上完整写出解方程 $k + 2 = 4$ 的三步过程，避免口算导致符号失误。"
        ]
    ]
}

# Update documents structure to include diagnostic section

# 1. Update lesson_plan: add diagnostic assessment section
lesson_plan_doc = next(doc for doc in lesson_data["documents"] if doc["id"] == "lesson_plan")
diagnostic_plan_section = {
    "heading": "七、基于诊断性干扰项的课堂检测与补救指南",
    "blocks": [
        {"type": "paragraph", "text": "诊断性选择题的每个干扰选项均经过精心设计，分别对应学生在概念、符号计算与数形联结上的经典误区。教师可通过学生选择的选项快速定位思维障碍并即时干预。"},
        {"type": "from_shared", "key": "diagnostic_table"}
    ]
}
lesson_plan_doc["sections"].insert(-1, diagnostic_plan_section)

# 2. Update student_materials: add diagnostic self-assessment section
student_materials_doc = next(doc for doc in lesson_data["documents"] if doc["id"] == "student_materials")
diagnostic_student_section = {
    "heading": "六、诊断性自我检测 (Diagnostic Task Bank)",
    "blocks": [
        {"type": "paragraph", "text": "【检测说明】请认真阅读下列选择题，每个选项都代表一种常见的思考方式。请选出你认为正确的选项，并在下方写出你的推导过程。"},
        {
            "type": "group",
            "blocks": [
                {"type": "from_shared", "key": "p7", "label": "题目 7"},
                {"type": "answer_box", "height_pt": 80, "ruled": True}
            ]
        },
        {
            "type": "group",
            "blocks": [
                {"type": "from_shared", "key": "p8", "label": "题目 8"},
                {"type": "answer_box", "height_pt": 80, "ruled": True}
            ]
        }
    ]
}
student_materials_doc["sections"].insert(-1, diagnostic_student_section)

# 3. Update observation_template: add diagnostic tally block
obs_doc = next(doc for doc in lesson_data["documents"] if doc["id"] == "observation_template")
obs_diagnostic_section = {
    "heading": "五、诊断性干扰项快速统计表 (Diagnostic Tally Sheet)",
    "blocks": [
        {"type": "paragraph", "text": "在课堂检测环节，快速统计选择各选项的人数，对应诊断学生的思维误区占比，以便课后精准辅导："},
        {"type": "from_shared", "key": "diagnostic_table"}
    ]
}
obs_doc["sections"].append(obs_diagnostic_section)

# Save updated json
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(lesson_data, f, ensure_ascii=False, indent=2)

print("Successfully added diagnostic multiple-choice items and distractor analysis.")
