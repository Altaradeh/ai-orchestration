import asyncio
import time
import csv
from langchain_openai import ChatOpenAI
from ai_orchestration.utils.helpers import log_message
from ai_orchestration.metrics.metrics import calculate_token_count

class PipelineOrchestrator:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        self.results = {}

    def load_prompts(self, path):
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    async def run_single(self, task_name, prompt_template, input_text):
        start = time.time()
        prompt = prompt_template.replace("{input}", input_text)
        response = await self.llm.ainvoke(prompt)
        end = time.time()
        output = response.content
        tokens = calculate_token_count(prompt + output)
        elapsed = end - start
        self.results[task_name] = {
            "input": input_text,
            "output": output,
            "tokens": tokens,
            "response_time": elapsed,
        }
        log_message(f"{task_name} done in {elapsed:.2f}s, tokens={tokens}")
        return output

    async def run_pipeline(self, pipeline, prompts, text_input):
        prompt_map = {p["prompt_name"]: p["prompt_template"] for p in prompts}
        current_output = text_input

        for task_name in pipeline:
            if task_name not in prompt_map:
                log_message(f"Warning: {task_name} not in prompts.csv, skipped.")
                continue
            template = prompt_map[task_name]
            current_output = await self.run_single(task_name, template, current_output)

        return current_output

    def get_results(self):
        return self.results
