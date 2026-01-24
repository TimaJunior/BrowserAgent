import asyncio
import logging
import argparse
from src.infrastructure.provider_factory import create_llm_provider
from src.infrastructure.agent_adapter import BrowserUseAgent
from src.config.settings import LLMProviderType

# --- Setup Logging ---
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

async def main():
    parser = argparse.ArgumentParser(description="Run the browser agent with a task.")
    parser.add_argument("task", nargs='?', help="The task for the agent to perform.")
    parser.add_argument(
        "--provider", "-p",
        type=str,
        choices=["zenmux", "lmstudio"],
        default=None,
        help="LLM provider to use (default: from .env or 'zenmux')"
    )
    args = parser.parse_args()

    task_to_run = args.task
    if not task_to_run:
        task_to_run = input("Please enter the task for the agent: ")
        if not task_to_run:
            print("No task provided. Exiting.")
            return

    # --- Composition Root (SOLID: DIP) ---
    # 1. Create LLM provider via factory (allows runtime selection)
    provider_type: LLMProviderType | None = args.provider
    llm_provider = create_llm_provider(provider_type)
    
    logging.info(f"Using LLM provider: {type(llm_provider).__name__}")

    # 2. Inject LLM into Agent Adapter (DIP: depend on abstraction)
    agent = BrowserUseAgent(llm_provider=llm_provider)

    # 3. Run the Agent
    logging.info(f"Starting agent with task: {task_to_run}")
    try:
        result = await agent.run_task(task_to_run)
        print("\n--- Agent Result ---\n")
        print(result)
    except Exception as e:
        logging.error(f"Agent failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())

