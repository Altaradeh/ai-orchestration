import random
import time

def run():
    print("Running model training...")
    time.sleep(1)

    # Simulate random performance metrics
    accuracy = round(random.uniform(0.85, 0.97), 4)
    precision = round(random.uniform(0.80, 0.95), 4)
    recall = round(random.uniform(0.78, 0.93), 4)

    result_summary = (
        f"Model trained successfully.\n"
        f"Accuracy: {accuracy}\n"
        f"Precision: {precision}\n"
        f"Recall: {recall}"
    )

    print(result_summary)
    return result_summary
