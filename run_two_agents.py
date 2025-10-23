from src.ai_orchestration.agents.planner_agent import PlannerAgent
from src.ai_orchestration.agents.executor_agent import ExecutorAgent
from src.ai_orchestration.core.orchestration import Orchestrator

planner = PlannerAgent("Planner")
executor = ExecutorAgent("Executor")

orchestrator = Orchestrator([planner, executor])
orchestrator.run_cycle("Write a short paragraph about the benefits of data visualization.", rounds=2)
