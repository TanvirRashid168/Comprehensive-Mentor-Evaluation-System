import random
import pandas as pd

class DataGenerator:
    def __init__(self, num_evaluations):
        self.num_evaluations = num_evaluations

    def generate_data(self):
        data = []
        for _ in range(self.num_evaluations):
            evaluation = {
                "mentor_id": random.randint(1, 100),
                "mentor_name": f"Mentor_{random.randint(1, 10)}",
                "evaluation_score": random.randint(1, 5),
                "feedback": random.choice(["Excellent", "Good", "Average", "Poor"])
            }
            data.append(evaluation)
        return pd.DataFrame(data)

    def save_to_csv(self, filename):
        df = self.generate_data()
        df.to_csv(filename, index=False)
        return f"Data saved to {filename}"
