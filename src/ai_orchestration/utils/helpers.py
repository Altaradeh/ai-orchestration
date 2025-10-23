import csv

def log_message(msg):
    print(msg)

def save_results_to_csv(results, filename):
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        fieldnames = ["task_name", "input", "output", "response_time", "tokens"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for task_name, data in results.items():
            writer.writerow({
                "task_name": task_name,
                "input": data["input"],
                "output": data["output"],
                "response_time": round(data["response_time"], 3),
                "tokens": data["tokens"]
            })
