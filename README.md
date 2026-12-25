# BOSCH_Forecast

第十一届集创赛“北方华创”企业命题 · 任务一：**完整过程刻蚀深度预测与工艺特征分析**。

本仓库是参赛项目的共享工程入口，目录按[全队备赛手册](docs/集创赛北方华创赛题参赛信息.md)第 4.2 节的建议结构建立。当前已搭好目录、环境基线和复现入口的骨架，**尚无模型结果或官方成绩**。

## 文档

- [全队备赛手册](docs/集创赛北方华创赛题参赛信息.md)：赛题口径、数据地图、工作包、交付物和内部排期。
- [技术栈与实验方法](docs/技术栈与实验方法.md)：环境选择、数据划分、评价口径和实验路线。

队内行政资料、报名回执和带个人信息的内部台账不进本仓库，也不进提交包。

## 环境与快速检查

环境沿用已在本机验证过的基线：Python 3.13.16、uv、PyTorch 2.9.1+cu128，依赖由 `uv.lock` 完整锁定。`requirements-lock.txt` 是从锁文件导出的可读运行依赖清单，权威版本仍以 `uv.lock` 为准。

要求：已安装 `uv`，并且可以访问 PyPI 和 PyTorch 的 cu128 软件源。

```powershell
# 在仓库根目录执行；uv 会根据 .python-version 选择 Python
uv sync --locked

uv run python scripts/check_env.py --require-cuda
uv run pytest
```

没有 NVIDIA GPU 的机器可以去掉 `--require-cuda`，用 CPU 读取数据或运行小规模流程；资源表必须记录实际测量机器。`env.txt` 当前记录的是开发机基线，不是最终实验的测量结果。

## 数据

- 官方来源：[Zenodo 记录 17122442](https://zenodo.org/records/17122442)，DOI `10.5281/zenodo.17122442`。
- 原始数据约 7.37 GiB，**不进入普通 Git**。在本机放到 `data/raw/`（该目录已忽略），先读官方 `Readme.pdf`。
- `data/manifests/` 用于后续登记文件校验值、样本索引和验证折；不要提交原始 `.nc` 文件、个人绝对路径或报名等内部材料。
- 数据来源、放置和校验约定见 [数据说明](data/README.md)。

## 仓库结构

```text
BOSCH_Forecast/
├── README.md                    # 一页工程入口
├── docs/                        # 备赛手册与队内技术约定
├── configs/                     # 每个实验的唯一配置（YAML/JSON）
├── src/bosch_etch/
│   ├── data/                    # 数据解码、审计与对齐
│   ├── features/                # 传感器/OES 特征构建
│   ├── models/                  # 深度主模型与传统对照
│   ├── evaluate/                # 统一评价、逐片预测与指标
│   ├── explain/                 # 特征解释、消融与敏感性分析
│   └── profile/                 # 参数量、耗时与资源测量
├── scripts/                     # 可复制运行的入口（当前为环境自检）
├── tests/                       # 冒烟测试与自动化测试
├── data/
│   ├── README.md                # 数据来源、放置与校验
│   ├── manifests/               # 文件校验、sample_index、folds 等小表
│   └── raw/ interim/ processed/ # 本地数据，已忽略
├── features/                    # 特征缓存说明；cache/ 已忽略
├── runs/<run_id>/               # 每次实验的配置、指标、预测、日志、权重
├── results/                     # 汇总表、图表数据源、experiment_log.csv
├── reports/                     # 技术报告、PPT 的源文件与导出件
├── submission/                  # 最终匿名提交快照和校验清单
├── requirements-lock.txt        # 可读运行依赖清单
├── env.txt                      # 当前开发机环境记录
├── pyproject.toml / uv.lock     # 依赖声明与精确锁定
└── .python-version              # Python 3.13.16
```

## 目录约定

- **一次实验一个目录**：`runs/<run_id>/`，例如 `20270115_mlp_lr3e4_seed42_01`；不覆盖旧 run。至少保留配置、环境、代码版本、`metrics.json`、`predictions.csv`、`log.txt` 和权重。
- **原始数据只读**：不改名、不改内容；任何预处理、归一化、特征选择或降维都只在训练折拟合。
- **结果可追溯**：汇总表和图表从 `runs/` 的原始产物生成，禁止手工改数。实验记录登记到 [results/experiment_log.csv](results/experiment_log.csv)。
- **大文件不硬塞**：原始数据、虚拟环境、缓存不进 Git。模型权重进入共享仓库前先确认大小与托管方式，必要时使用 Git LFS 或带校验值的发布件。
- **最终提交必须匿名**：报告、PPT、代码注释、文件名和元数据中不得出现学校、指导教师、成员姓名等可识别信息。`submission/` 只放允许提交的匿名材料，详细责任见[备赛手册](docs/集创赛北方华创赛题参赛信息.md)第 7 节。
- **依赖变更**：用 `uv add` / `uv remove` 更新 `pyproject.toml` 与 `uv.lock`，不要只改本机环境或手改 `uv.lock`。
