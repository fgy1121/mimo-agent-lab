from app.agents import AgentRunner
from app.config import load_settings
from app.mimo_client import MiMoClient


DEMO_TASKS = [
    (
        "code",
        "请生成一个 FastAPI 健康检查接口，并补充 pytest 测试用例。",
    ),
    (
        "document",
        "请把以下会议纪要整理为摘要、待办事项和风险点：本周要完成 MiMo Agent Demo，补充 README，准备 Token 申请材料。",
    ),
    (
        "content",
        "请生成一篇《如何用 MiMo 搭建 AI Agent 工作流》的中文技术博客大纲。",
    ),
]


def main() -> None:
    settings = load_settings()
    client = MiMoClient(settings)
    runner = AgentRunner(client)

    for agent, task in DEMO_TASKS:
        print(f"\n\n===== Agent: {agent} =====")
        print(runner.run(agent, task))


if __name__ == "__main__":
    main()
