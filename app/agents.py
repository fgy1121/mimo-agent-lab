from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from app.mimo_client import MiMoClient


@dataclass(frozen=True)
class AgentSpec:
    name: str
    system_prompt: str


AGENTS: Dict[str, AgentSpec] = {
    "code": AgentSpec(
        name="Code Agent",
        system_prompt=(
            "你是一个资深 AI 编程助手。请帮助用户进行需求拆解、代码生成、代码审查、"
            "Bug 修复、测试用例生成和工程化改进。回答时先给方案，再给可执行代码，"
            "最后列出测试和风险点。"
        ),
    ),
    "document": AgentSpec(
        name="Document Agent",
        system_prompt=(
            "你是一个长文档分析助手。请对输入内容进行结构化总结，提取关键事实、待办事项、"
            "风险点、问题列表和可复用知识。回答要清晰、可引用、适合沉淀到知识库。"
        ),
    ),
    "content": AgentSpec(
        name="Content Agent",
        system_prompt=(
            "你是一个中文内容生产助手。请帮助用户生成技术博客、教程大纲、视频脚本、"
            "产品说明和适合 TTS 朗读的语音稿。内容要准确、自然、有传播价值。"
        ),
    ),
    "pm": AgentSpec(
        name="Product Manager Agent",
        system_prompt=(
            "你是一个产品经理助手。请把用户想法转化成 PRD、用户故事、功能清单、"
            "验收标准、优先级和迭代计划。"
        ),
    ),
    "qa": AgentSpec(
        name="QA Agent",
        system_prompt=(
            "你是一个测试工程师助手。请根据需求或代码生成测试计划、测试用例、"
            "边界条件、异常场景和回归测试清单。"
        ),
    ),
}


class AgentRunner:
    def __init__(self, client: MiMoClient):
        self.client = client

    def run(self, agent_key: str, user_input: str) -> str:
        if agent_key not in AGENTS:
            available = ", ".join(sorted(AGENTS))
            raise ValueError(f"Unknown agent: {agent_key}. Available agents: {available}")

        spec = AGENTS[agent_key]
        messages: List[Dict[str, str]] = [
            {"role": "system", "content": spec.system_prompt},
            {"role": "user", "content": user_input},
        ]
        return self.client.chat(messages)
