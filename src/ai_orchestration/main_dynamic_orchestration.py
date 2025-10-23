from dotenv import load_dotenv
from ai_orchestration.agents.router_agent import RouterAgent
from ai_orchestration.agents.report_agent import run_report
from ai_orchestration.tasks import data_cleaning, model_training, report_generation, data_validation

TASK_MAP = {
    "data_cleaning": data_cleaning.run,
    "data_validation": data_validation.run,
    "model_training": model_training.run,
    "report_generation": report_generation.run
}

def orchestrate_dynamic(start_task="data_cleaning"):
    router = RouterAgent()
    current_task = start_task
    available_tasks = list(TASK_MAP.keys())
    results = {}

    while current_task != "END":
        print(f"\n[Running Task] {current_task}")
        result = TASK_MAP[current_task]()
        results[current_task] = result

        next_task = router.decide_next(current_task, result, available_tasks)
        print(f"[Next Task Decided] → {next_task}")
        current_task = next_task

    print("\n[Workflow Completed]")
    run_report(results)

if __name__ == "__main__":
    load_dotenv()
    orchestrate_dynamic()
