import json

json_path = '/Users/libo/Mathematics/k12-teaching/output_linear_functions/lesson.json'

with open(json_path, 'r', encoding='utf-8') as f:
    lesson_data = json.load(f)

# 1. Update shared content with expanded modeling & equation-system bridge

# Add p5: Piecewise water tariff modeling
lesson_data["shared"]["p5"] = {
    "student": "5. 【分段计费应用建模】某市自来水收费标准如下：每月用水不超过 10 吨按每吨 2.5 元收费；超过 10 吨的部分，超出部分按每吨 4 元收费。设每月用水量为 x（吨），应缴水费为 y（元）。\n(1) 当 0 ≤ x ≤ 10 时，写出 y 关于 x 的函数解析式：__________________。\n(2) 当 x > 10 时，写出 y 关于 x 的函数解析式（化简）：__________________。\n(3) 若某户居民本月用水 15 吨，求该户本月应缴水费。\n【答题句式框架】：当 x = 15 > 10 时，代入解析式 y = 4x - 15，求得 y = _____ 元。",
    "teacher": "Case 6（实际建模：分段一次函数）：考查分类讨论思想，针对不同区间写出一次函数解析式，感受分段函数的实际背景。"
}

# Add p6: Car fuel consumption modeling
lesson_data["shared"]["p6"] = {
    "student": "6. 【汽车耗油与油箱剩余量建模】某小汽车油箱现有汽油 50 升，行驶时每小时耗油 8 升。设行驶时间为 t（小时），油箱剩余油量为 Q（升）。\n(1) 写出 Q 关于 t 的函数解析式，并注明自变量 t 的实际取值范围。\n(2) 绘制该函数的图象，并说明图象与纵轴交点 (0, 50) 和与横轴交点 (6.25, 0) 分别代表什么实际意义？\n【答题句式框架】：纵轴交点 (0, 50) 表示__________________；横轴交点 (6.25, 0) 表示__________________。",
    "teacher": "Case 7（实际建模：变化率与边界值）：考查 Q = -8t + 50 的负变化率 k=-8 含义，以及油量耗尽的边界条件 t=6.25。"
}

# Add equation-system bridge
lesson_data["shared"]["equation_system_bridge"] = {
    "type": "table",
    "headers": ["代数问题 (Algebraic Form)", "几何/图象解释 (Geometric Representation)", "一次函数 y = kx + b 的联系要点"],
    "rows": [
        [
            "解一元一次方程 2x - 4 = 0",
            "求直线 y = 2x - 4 与 x 轴交点的横坐标",
            "方程 2x - 4 = 0 的解 x = 2，对应直线与 x 轴交点 (2, 0) 的横坐标。"
        ],
        [
            "解一元一次不等式 2x - 4 > 0",
            "确定直线 y = 2x - 4 位于 x 轴上方的图像部分",
            "当 x > 2 时，直线位于 x 轴上方（y > 0），故不等式解集为 x > 2。"
        ],
        [
            "解二元一次方程组\ny = 2x + 1\ny = -x + 4",
            "求直线 y = 2x + 1 与直线 y = -x + 4 的交点坐标",
            "方程组的解 (x = 1, y = 3) 即为两条直线在坐标系中的交点坐标 (1, 3)。"
        ]
    ]
}

# Update vocabulary with bridge terms
lesson_data["shared"]["vocabulary"]["rows"].extend([
    ["**分段一次函数**", "自变量在不同取值范围内，由不同一次函数解析式表示的函数。"],
    ["**方程与函数的图象解法**", "利用一次函数图象与 x 轴的交点求一元一次方程的解，或利用两直线的交点求二元一次方程组的解。"]
])

# Update documents structure

# Update lesson_plan: add equation bridge section
lesson_plan_doc = next(doc for doc in lesson_data["documents"] if doc["id"] == "lesson_plan")
bridge_plan_section = {
    "heading": "六、深化拓展：一次函数与方程/方程组的数形结合衔接",
    "blocks": [
        {"type": "paragraph", "text": "一次函数不仅是定量描述变化的代数工具，更是“数形结合”求解一元一次方程、一元一次不等式和二元一次方程组的核心桥梁。教学中应引导学生建立“点即是解，交点即是方程组解”的几何观念。"},
        {"type": "from_shared", "key": "equation_system_bridge"}
    ]
}
lesson_plan_doc["sections"].insert(-1, bridge_plan_section)

# Update student_materials: add p5, p6, and equation bridge section
student_materials_doc = next(doc for doc in lesson_data["documents"] if doc["id"] == "student_materials")

# Append p5 and p6 to practice section (section 2 in zero-index = Section 三)
practice_section = student_materials_doc["sections"][2]
practice_section["blocks"].extend([
    {
        "type": "group",
        "blocks": [
            {"type": "from_shared", "key": "p5", "label": "问题 5"},
            {"type": "answer_box", "height_pt": 100, "ruled": True}
        ]
    },
    {
        "type": "group",
        "blocks": [
            {"type": "from_shared", "key": "p6", "label": "问题 6"},
            {"type": "answer_box", "height_pt": 100, "ruled": False}
        ]
    }
])

# Add new section to student_materials for equation-system bridge
bridge_student_section = {
    "heading": "五、数形结合拓展：一次函数与方程/方程组的图象解法",
    "blocks": [
        {"type": "paragraph", "text": "【知识衔接】直线上任意一点的坐标 (x, y) 都是解析式 y = kx + b 的解。利用函数图象，我们可以直观地求解方程与方程组。"},
        {"type": "from_shared", "key": "equation_system_bridge"},
        {
          "type": "group",
          "blocks": [
            {
              "type": "callout",
              "kind": "student-task",
              "label": "【图象解法思考题】",
              "text": "在直角坐标系中，直线 l1: y = 2x + 1 与直线 l2: y = -x + 4 相交于点 P。\n(1) 不求解析式，直接通过观察图象求点 P 的坐标：P(____, ____)。\n(2) 该点 P 的坐标就是二元一次方程组 2x - y = -1 与 x + y = 4 的______。"
            },
            {"type": "answer_box", "height_pt": 80, "ruled": True}
          ]
        }
    ]
}

# Insert before exit ticket section
student_materials_doc["sections"].insert(-1, bridge_student_section)

# Save updated json
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(lesson_data, f, ensure_ascii=False, indent=2)

print("Successfully expanded lesson.json with practical modeling and equation-system bridge.")
