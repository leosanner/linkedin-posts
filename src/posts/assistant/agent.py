
from src.posts.assistant.assistant_factory import AgentConfig, AssistantFactory, ChatModelConfig
from langchain.tools import BaseTool
from langgraph.graph.state import CompiledStateGraph
from src.posts.assistant.settings import ModelEnvConfig, model_settings


def create_agent_from_config(
  config: ModelEnvConfig, tools: list[BaseTool] = []
) -> CompiledStateGraph:

  chat_config = ChatModelConfig(
    provider=config.provider, name=config.name
  )

  agent_config = AgentConfig(model_configuration=chat_config, tools=tools)

  return AssistantFactory.create_agent(agent_config)


agent: CompiledStateGraph = create_agent_from_config(model_settings)
