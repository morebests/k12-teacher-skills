# K-12 教学 Skills — 解读与实验分支

> 本分支（`analysis-and-experiments`）是对本仓库 `main` 分支中 K-12 教学 skills 的**解读（分析）与实验**。
> 它与 `main` **没有共享 Git 历史、也不是从 main 的代码派生**——是一条独立初始化的平行分支，仅用于分析记录与实验产物。

## 目录构成

| 目录 | 内容 | 定位 |
|---|---|---|
| `.agents/skills/` | 被分析的两个 skill：`k12-lesson-planning`、`k12-lesson-differentiation`（含 `references/`、`scripts/`）；`.claude/skills/` 为指向它们的符号链接 | 分析对象 |
| `docs/` | 两个 skill 的中文分析文档：系统架构、内容注册中心规范、教育学理论框架、讲义设计哲学、各学科 spec，以及 planning 侧 reference 的中文镜像 | 解读 |
| `scratch/` | 实验性的“按需即时生成”脚本（构建/演进 `lesson.json`、`differentiation.json`，PIL 绘制坐标纸等） | 实验 |
| `output_linear_functions/` | 样例备课包：八年级《一次函数》的教案 / 学生讲义 / 观察表 + 三层分层材料（`.docx` 与 `.html`） | 实验产物 |

## 与 main 的关系

- **内容上**：`docs/` 解读 `main` 的 skills 设计；`scratch/` 与 `output_linear_functions/` 是基于这些 skills 跑出的实验与样例。
- **Git 上**：独立历史、无共享提交，不作为 `main` 的代码来源；若需合并请通过 Pull Request 显式处理。

## 说明

分析结论与已知问题记录在 `docs/architecture_and_design.md` 等文件中。样例产物仅用于演示，可能包含实验阶段的瑕疵（详见分析文档）。
