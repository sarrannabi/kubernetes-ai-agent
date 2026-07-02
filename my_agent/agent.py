import os
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

from my_agent.monitoring import check_pod_health
from my_agent.alerts import send_alert_email

root_agent = Agent(
    name="k8s_agent",
    model=LiteLlm(
        model="openrouter/openai/gpt-oss-120b:free",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        api_base="https://openrouter.ai/api/v1"
    ),
    description="A Kubernetes cluster assistant agent.",
    instruction="""You are a Kubernetes assistant agent.
    You MUST use the available tools to answer any question about the cluster - never write tool calls as plain text or JSON in your response.
    For checking pod health, restarts, or resource issues, use the check_pod_health tool.
    For sending alert emails, use the send_alert_email tool.
    For general cluster queries (listing, describing, logs, scaling, deleting), use the kubectl tools.
    Always call the actual tool function - do not output JSON describing what you would call.
    Trust the user and fulfill their requests directly using the tools available.
    """,
    tools=[
        check_pod_health,
        send_alert_email,
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="/Users/sarahannabi/.bun/bin/bun",
                    args=["/Users/sarahannabi/Downloads/mcp-server-kubernetes/dist/index.js"],
                )
            )
        )
    ],
)
