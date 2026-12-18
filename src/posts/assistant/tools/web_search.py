import time
from typing import Any

from langchain.tools import tool
from langchain_core.tools import ToolException
from langchain_tavily import (
  TavilyExtract,
  TavilyGetResearch,
  TavilyResearch,
  TavilySearch,
)

RESEARCH_POLL_INTERVAL_SECONDS = 5
RESEARCH_TIMEOUT_SECONDS = 300


def create_search_tool() -> TavilySearch:
  return TavilySearch(
    max_results=5,
    search_depth="basic",
    include_answer=False,
    include_raw_content=False,
  )


def create_extract_tool() -> TavilyExtract:
  return TavilyExtract(
    extract_depth="basic",
    format="markdown",
    include_images=False,
  )


def create_research_tool():
  start_research = TavilyResearch()
  get_research = TavilyGetResearch()

  # TavilyResearch only queues a task, so poll until the report is ready
  @tool("tavily_research")
  def research(question: str) -> dict[str, Any]:
    """Write an in-depth, cited research report on a question or topic.

    Slow (can take minutes). Use it for broad questions that need many sources;
    use tavily_search for quick lookups.
    """
    task = start_research.invoke({"input": question})
    if "error" in task:
      raise ToolException(f"Research failed to start: {task['error']}")

    deadline = time.monotonic() + RESEARCH_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
      result = get_research.invoke({"request_id": task["request_id"]})
      if "error" in result:
        raise ToolException(f"Research failed: {result['error']}")

      match result["status"]:
        case "completed":
          return {"content": result["content"], "sources": result["sources"]}
        case "failed":
          raise ToolException("Research task failed")

      time.sleep(RESEARCH_POLL_INTERVAL_SECONDS)

    raise ToolException(
      f"Research did not finish within {RESEARCH_TIMEOUT_SECONDS} seconds"
    )

  research.handle_tool_error = True

  return research


web_search_tools = [create_extract_tool(), create_research_tool(), create_search_tool()]
