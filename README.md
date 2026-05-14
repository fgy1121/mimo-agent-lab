# MiMo Agent Lab

基于 Xiaomi MiMo API 的多模态 AI Agent 实验平台，用于验证 MiMo 在 **AI 编程、长文档知识库问答、多模态内容生产、语音稿生成和 Agent 工作流** 中的实际效果。

> 本项目是一个可运行的开源项目模板，可用于提交 MiMo Token 申请证明材料，也可作为后续 Demo、教程、评测和开发实验的基础仓库。

## 项目目标

MiMo Agent Lab 计划构建一套面向个人开发者和小团队的 AI Agent 工作流，重点验证以下能力：

- **AI 编程助手**：需求拆解、代码生成、Bug 修复、单元测试生成、代码审查、README/API 文档生成。
- **长文档知识库问答**：技术文档总结、会议纪要结构化、知识库问答、长上下文多轮追问。
- **多模态内容生产**：基于截图、原型图、架构图生成教程、文章、视频脚本和产品说明。
- **语音内容生产**：把技术教程、产品说明和知识科普稿件转换成适合 TTS 的语音稿。
- **Agent 自动化工作流**：组合多个 Agent 完成“输入 → 分析 → 生成 → 检查 → 迭代”的完整任务链路。

## 为什么需要大量 Token

本项目不是简单的单轮聊天，而是持续运行的 Agent 工作流。一次完整任务通常包含：

1. 输入需求、文档、代码或截图说明；
2. 检索和整理上下文；
3. 生成方案、代码、摘要或内容稿；
4. 进行质量检查、错误修复和多轮迭代；
5. 保存结果并形成评测样例。

因此每个任务都可能消耗较多 Token。项目初期计划在 30 天内进行高频开发、长文档处理、Agent 测试和公开教程输出，预计需要较高 Token 额度支持。详细估算见 [`docs/TOKEN_USAGE_ESTIMATE.md`](docs/TOKEN_USAGE_ESTIMATE.md)。

## 项目结构

```text
mimo-agent-lab/
├── app/
│   ├── agents.py              # Agent 定义
│   ├── config.py              # 配置读取
│   ├── main.py                # 命令行入口
│   └── mimo_client.py         # MiMo API 客户端封装
├── docs/
│   ├── PROJECT_PROPOSAL.md    # Token 申请项目说明
│   ├── ARCHITECTURE.md        # 技术架构
│   ├── TOKEN_USAGE_ESTIMATE.md# Token 消耗估算
│   └── ROADMAP.md             # 开发路线图
├── examples/
│   ├── prompt_templates.md    # 常用提示词模板
│   └── sample_tasks.jsonl     # 示例任务
├── scripts/
│   ├── run_demo.py            # 一键运行 Demo
│   └── estimate_tokens.py     # 简单 Token 估算工具
├── tests/
│   └── test_token_estimate.py
├── .env.example
├── requirements.txt
└── README.md
```

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/your-name/mimo-agent-lab.git
cd mimo-agent-lab
```

### 2. 安装依赖

```bash
python -m venv .venv
source .venv/bin/activate  # Windows 使用 .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
cp .env.example .env
```

然后编辑 `.env`：

```env
MIMO_API_KEY=your_api_key_here
MIMO_API_BASE_URL=https://api.example.com/v1
MIMO_MODEL=mimo-v2.5
MIMO_MOCK=false
```

如果你还没有 API Key，可以先使用 mock 模式：

```env
MIMO_MOCK=true
```

### 4. 运行 Demo

```bash
python scripts/run_demo.py
```

或直接使用 CLI：

```bash
python -m app.main --agent code --text "帮我写一个 FastAPI 健康检查接口，并生成测试用例"
python -m app.main --agent document --file docs/PROJECT_PROPOSAL.md
python -m app.main --agent content --text "生成一篇介绍 MiMo Agent 工作流的中文技术博客大纲"
```

## Agent 类型

| Agent | 作用 | 示例 |
| --- | --- | --- |
| `code` | 代码开发与审查 | 生成代码、重构、Bug 修复、测试用例 |
| `document` | 长文档分析 | 摘要、结构化提取、问答生成 |
| `content` | 内容生产 | 博客、教程、视频脚本、TTS 语音稿 |
| `pm` | 产品经理助手 | 需求分析、PRD、用户故事、验收标准 |
| `qa` | 测试助手 | 测试计划、边界条件、回归测试清单 |

## 可公开输出成果

本项目计划持续输出以下内容：

- MiMo API 接入教程；
- MiMo 在 AI 编程中的实测案例；
- MiMo 长文档知识库问答评测；
- MiMo 多模态内容生成实践；
- MiMo Agent 工作流 Demo；
- 使用反馈、问题记录和优化建议。

## Token 申请材料

本仓库可作为申请 MiMo Token Plan 的项目证明材料。建议提交时附上：

- GitHub 仓库链接；
- README 截图；
- `docs/PROJECT_PROPOSAL.md`；
- `docs/TOKEN_USAGE_ESTIMATE.md`；
- Demo 运行截图；
- 后续博客、视频或评测内容链接。

## 免责声明

本项目为开发者实验项目模板。API 地址、模型名称和具体能力请以 Xiaomi MiMo 官方文档为准。仓库中的 Token 消耗为项目规划估算，应根据实际调用情况调整。

## License

MIT License
