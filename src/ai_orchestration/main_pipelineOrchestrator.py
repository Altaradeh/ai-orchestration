import asyncio
from dotenv import load_dotenv
from ai_orchestration.core.PipelineOrchestrator import PipelineOrchestrator
from ai_orchestration.utils.helpers import save_results_to_csv
from ai_orchestration.metrics.metrics import summarize_metrics

load_dotenv()

async def Test_pipelineOrchestrator():
    orch = PipelineOrchestrator()
    prompts = orch.load_prompts("src/ai_orchestration/prompts/prompts.csv")

    # Define your pipeline flow (task dependencies)
    pipeline = [
        "summarize_text",
        "generate_questions",
        "explain_concepts"
    ]

    text_input = "Artificial intelligence allows machines to process information and learn from data."

    await orch.run_pipeline(pipeline, prompts, text_input)
    save_results_to_csv(orch.get_results(), "data/day4_results.csv")

    summary = summarize_metrics(orch.get_results())
    print("Summary:", summary)

