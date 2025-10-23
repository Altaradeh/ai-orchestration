def run_report(result_history):
    print("\n[Report Agent] Generating final workflow summary...")
    for task, output in result_history.items():
        print(f"- {task}: {output[:80]}...")
    print("\n[Report Agent] Summary complete.")
    return "Report generated successfully"
