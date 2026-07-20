import os
from pathlib import Path
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

# Load environment variables from .env file
load_dotenv()

# Read instructions from prompt file
prompt_file = Path(__file__).parent / 'prompts' / 'v3_instructions.txt'

with open(prompt_file, 'r') as f:
    instructions = f.read().strip()

# Initialize the Azure AI Project Client
project_client = AIProjectClient(
    endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)

# Deploy or update the agent version
agent = project_client.agents.create_version(
    agent_name=os.environ["AGENT_NAME"],
    definition=PromptAgentDefinition(
        # FIX: Changed "MODEL_NAME" to "AZURE_OPENAI_DEPLOYMENT_NAME"
        # Azure Agents require your custom deployment name string, not the base model string.
        model=os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"], 
        instructions=instructions,
    ),
)

print(f"Agent created (id: {agent.id}, name: {agent.name}, version: {agent.version})")