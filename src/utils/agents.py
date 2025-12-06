"""Agent creation utilities."""
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import List
from langchain.tools import BaseTool


def create_research_agent(llm: ChatGoogleGenerativeAI, tools: List[BaseTool], prompt_template: str):
    """Create a research agent with tools."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", prompt_template),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])
    
    agent = create_tool_calling_agent(llm, tools, prompt)
    executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    return executor


def create_synthesis_chain(llm: ChatGoogleGenerativeAI, prompt_template: str):
    """Create a synthesis chain for analyzing multiple data sources."""
    prompt = ChatPromptTemplate.from_template(prompt_template)
    chain = prompt | llm
    return chain


def create_report_chain(llm: ChatGoogleGenerativeAI, prompt_template: str):
    """Create a report generation chain."""
    prompt = ChatPromptTemplate.from_template(prompt_template)
    chain = prompt | llm
    return chain

