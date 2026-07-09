from langchainhub import hub
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.tools import tool
from langchain_community.chat_models import ChatOllama

#LLM
llm = ChatOllama(
    model = "llama3.2:3b",
    temperature=0
)

#Tool
@tool
def calculator(expression: str) -> str:
    """Useful for Math Calculations"""
    return str(eval(expression))
tools = [calculator]

#ReAct Prompt
prompt = hub.pull("hwchase17/react")

#create Agent
agent = create_react_agent(
    llm,
    tools,
    prompt
)

#Agent Executor
agent_executor = AgentExecutor(
    agent = agent,
    tools = tools,
    verbose = True
)

#Run Agent
response = agent_executor.invoke({
    "input":"What is 45 * 2?"
})

print("\n Final Answer: ")
print(response["output"])