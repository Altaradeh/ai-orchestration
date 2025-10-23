import asyncio
from dotenv import load_dotenv
from ai_orchestration.core.DAGOrchestrator import DAGOrchestrator
from ai_orchestration.utils.helpers import save_results_to_csv
from ai_orchestration.metrics.metrics import summarize_metrics

load_dotenv()

async def main():
    orch = DAGOrchestrator()
    prompts_path = "src/ai_orchestration/prompts/prompts.csv"

    # Load prompts into a map
    import csv
    with open(prompts_path, newline="", encoding="utf-8") as f:
        prompt_map = {r["prompt_name"]: r["prompt_template"] for r in csv.DictReader(f)}

    # DAG definition: node -> dependencies
    dag = {
        "summarize_text": [],
        "generate_questions": ["summarize_text"],
        "explain_concepts": ["generate_questions"],
        "keyword_extraction": ["summarize_text"]
    }

    text_input = "Artificial intelligence systems analyze data and learn patterns to make predictions and automate reasoning."

    await orch.execute_dag(dag, prompt_map, text_input)
    save_results_to_csv(orch.get_results(), "data/day5_results.csv")
    
    print("Summary:", summarize_metrics(orch.get_results()))

if __name__ == "__main__":
    asyncio.run(main())
