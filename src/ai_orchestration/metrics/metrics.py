def calculate_token_count(text):
    # Approximate token count by splitting on whitespace
    return len(text.split())

def summarize_metrics(results):
    total_time = sum(d["response_time"] for d in results.values())
    total_tokens = sum(d["tokens"] for d in results.values())
    return {"total_time": total_time, "total_tokens": total_tokens}
