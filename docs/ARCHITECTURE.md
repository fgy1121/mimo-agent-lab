# 技术架构

## 总体架构

```text
用户输入
  ↓
CLI / Web / 自动化脚本
  ↓
Agent Router
  ↓
Code Agent / Document Agent / Content Agent / PM Agent / QA Agent
  ↓
MiMo Client
  ↓
MiMo API
  ↓
结构化结果 / 代码 / 文档 / 内容稿 / 测试用例
```

## 模块说明

### 1. CLI

当前版本提供命令行入口：

```bash
python -m app.main --agent code --text "生成一个登录接口"
```

后续可扩展为 Web UI、浏览器插件或开发工具插件。

### 2. Agent Router

根据任务类型选择不同系统提示词和处理方式。

支持的 Agent：

- `code`
- `document`
- `content`
- `pm`
- `qa`

### 3. MiMo Client

`app/mimo_client.py` 封装 API 调用。

当前实现采用 OpenAI-compatible 请求格式，具体字段应根据 MiMo 官方文档调整。

### 4. Token 估算工具

`scripts/estimate_tokens.py` 提供粗略估算，用于判断文档和代码任务的大致消耗。

## 后续计划

- 增加 RAG 知识库；
- 增加 Web UI；
- 增加任务队列；
- 增加调用日志；
- 增加模型评测面板；
- 增加多模态输入；
- 增加 TTS 语音稿和音频输出流程。
