import asyncio
import time
from langchain_openai import ChatOpenAI
from ai_orchestration.utils.helpers import log_message
from ai_orchestration.metrics.metrics import calculate_token_count


class DAGOrchestrator:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        self.results = {}

    async def run_node(self, name, template, input_text):
        start = time.time()
        prompt = template.replace("{input}", input_text)
        response = await self.llm.ainvoke(prompt)
        output = response.content
        elapsed = time.time() - start
        tokens = calculate_token_count(prompt + output)
        self.results[name] = {
            "input": input_text,
            "output": output,
            "response_time": elapsed,
            "tokens": tokens,
        }
        log_message(f"{name} done in {elapsed:.2f}s, tokens={tokens}")
        return output

    async def execute_dag(self, dag, prompt_map, start_input):
        completed = {}
        pending = {n for n in dag}

        while pending:
            ready = [n for n in pending if all(dep in completed for dep in dag[n])]
            if not ready:
                raise RuntimeError("Circular or unsatisfied dependencies detected.")
            tasks = []
            for node in ready:
                deps = dag[node]
                input_text = (
                    start_input if not deps else
                    "\n".join(completed[d] for d in deps)
                )
                template = prompt_map[node]
                tasks.append(
                    asyncio.create_task(
                        self.run_node(node, template, input_text)
                    )
                )
                pending.remove(node)
            results = await asyncio.gather(*tasks)
            for i, node in enumerate(ready):
                completed[node] = results[i]
        return completed

    def get_results(self):
        return self.results
