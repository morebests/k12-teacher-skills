import json
import os

json_path = '/Users/libo/Mathematics/k12-teaching/output_linear_functions/lesson.json'

with open(json_path, 'r', encoding='utf-8') as f:
    lesson_data = json.load(f)

# 1. Update shared registry with scaffolds & tiered supports
lesson_data["shared"]["scaffolds"] = {
    "type": "table",
    "headers": ["学生分层组别", "核心学习困惑/障碍", "针对性脚手架与提示卡 (Scaffold Moves)"],
    "rows": [
        [
            " Group A (基础组)",
            "描点困难；混淆代入 x 求 y 的计算过程；不理解截距 b 含义",
            "1. 提供【描点作图三步法卡片】：①取点 (0, b) 与 (1, k+b)；②在网格纸标出两点；③用直尺连线。\n2. 句式框架：当 x = 0 时，y = _____，所以直线与 y 轴交点为 (0, _____)。"
        ],
        [
            " Group B (提高组)",
            "能画出图象，但在复杂解析式（如 k 为负分数）中判断增减性易出错",
            "1. 几何直观卡：用直尺放在图象上“从左向右”滑动，若直尺向上抬升则 y 随 x 增大而增大；若下滑则减小。\n2. 变形练习：将 $y = 3 - 2x$ 改写为标准形式 $y = -2x + 3$，明确 $k = -2, b = 3$。"
        ],
        [
            " Group C (拓展组)",
            "已熟练掌握概念，需要更深入的几何特征探究与参数范围分析",
            "1. 探究任务：若直线 $y = kx + b$ 经过第一、二、四象限，求 $k$ 和 $b$ 的取值范围。\n2. 平行线归纳：已知两直线 $y = 2x + 1$ 与 $y = 2x - 5$ 平行，思考为什么 $k$ 相等的直线必然平行？"
        ]
    ]
}

# Update student practice problems with sentence supports
lesson_data["shared"]["p1"]["student"] = "1. 【基础基准题：正斜率与正截距 k>0, b>0】某出租车起步价为 6 元（包含 2 公里），之后每公里收费 2 元。设行驶超出 2 公里的里程为 x（公里），总车费为 y（元）。\n(1) 写出 y 关于 x 的函数解析式，并指出斜率 k 与 y 轴截距 b 的值。\n(2) 判断该函数是否为一次函数？为什么？\n【答题句式框架】：因为解析式符合 y = kx + b 的形式，其中 k = _____，b = _____，所以它______（填“是”或“不是”）一次函数。"

lesson_data["shared"]["p3"]["student"] = "3. 【增减性分析：负斜率与正截距 k<0, b>0】一个水池蓄水 40 立方米，每小时排水 5 立方米。设排水时间为 x（小时），剩余水量为 y（立方米）。\n(1) 写出解析式 y = -5x + 40（注明 x 的实际取值范围）。\n(2) 随着排水时间 x 的增大，剩余水量 y 是增大还是减小？斜率 k = -5 表达什么实际变化含义？\n【答题句式框架】：因为斜率 k = -5 < 0，所以随着 x 的增大，y 随之______；k = -5 表示每增加 1 小时，水池蓄水量______（填“增加”或“减少”）5 立方米。"

# Add scaffolds section to lesson_plan document
scaffolds_section = {
    "heading": "五、差异化教学与分层脚手架 (Tiered Supports)",
    "blocks": [
        {"type": "paragraph", "text": "为满足不同学习进度学生的需要，课堂提供以下分层支持策略与提示卡。基础组关注概念建构与作图规范，提高组关注单调性与变式，拓展组探究参数几何意义。"},
        {"type": "from_shared", "key": "scaffolds"}
    ]
}

# Insert before design notes in lesson_plan
lesson_plan_doc = next(doc for doc in lesson_data["documents"] if doc["id"] == "lesson_plan")
lesson_plan_doc["sections"].insert(-1, scaffolds_section)

# Add scaffold reference to student_materials
student_materials_doc = next(doc for doc in lesson_data["documents"] if doc["id"] == "student_materials")
student_materials_doc["sections"][2]["blocks"].insert(0, {
    "type": "callout",
    "kind": "student-note",
    "label": "💡 学习小贴士（描点作图与增减性判定）",
    "text": "1. 确定直线只需两点！最简便的方法是寻找与坐标轴的交点：令 x=0 求出 (0, b)，令 y=0 求出 (x, 0)。\n2. 判定增减性看 k：k > 0 图像从左到右上升；k < 0 图像从左到右下降。"
})

# Save updated json
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(lesson_data, f, ensure_ascii=False, indent=2)

print("Successfully updated lesson.json with scaffold support.")
