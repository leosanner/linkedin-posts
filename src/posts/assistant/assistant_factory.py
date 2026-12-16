from typing import Literal

from langchain.agents import create_agent
from langchain.chat_models import BaseChatModel
from langchain.tools import BaseTool
from langchain_openrouter import ChatOpenRouter
from langgraph.graph.state import CompiledStateGraph
from pydantic import BaseModel


class ChatModelConfig(BaseModel):
  provider: Literal["openai", "anthropic", "openrouter"]
  name: str
  temperature: float = 0


class AgentConfig(BaseModel):
  model_configuration: ChatModelConfig
  tools: list[BaseTool] = []


class AssistantFactory:
  # TODO: turn into factory receiving provider name
  @staticmethod
  def _build_chat_model(model_config: ChatModelConfig) -> BaseChatModel:
    match model_config.provider:
      case "openrouter":
        model = ChatOpenRouter(
          model=model_config.name,
          temperature=model_config.temperature,
        )

    return model

  @classmethod
  def create_agent(cls, config: AgentConfig) -> CompiledStateGraph:
    chat_model = cls._build_chat_model(config.model_configuration)

    return create_agent(model=chat_model, tools=config.tools)
