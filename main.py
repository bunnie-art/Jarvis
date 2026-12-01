import asyncio
from src.agents.agent import Agent
from src.tools.calendar.calendar_tool import CalendarTool
from src.tools.contacts import AddContactTool, FetchContactTool
from src.tools.emails.emailing_tool import EmailingTool
from src.tools.search import SearchWebTool, KnowledgeSearchTool
from src.speech_processing.conversation_manager import ConversationManager
from src.prompts.prompts import assistant_prompt
from dotenv import load_dotenv

load_dotenv()

# Choose any model supported by LiteLLM. Jarvis runs on Anthropic Claude.
model = "anthropic/claude-3-5-sonnet-latest"
# model = "anthropic/claude-3-5-haiku-latest"   # cheaper / faster alternative

# agent tools
tools_list = [
    CalendarTool,
    AddContactTool,
    FetchContactTool,
    EmailingTool,
    SearchWebTool,
    # KnowledgeSearchTool
]

# Initialise the Jarvis assistant agent
agent = Agent("Jarvis", model, tools_list, system_prompt=assistant_prompt)

if __name__ == "__main__":
    manager = ConversationManager(agent)
    asyncio.run(manager.main())