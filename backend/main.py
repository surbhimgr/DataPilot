import pandas as pd 
import ollama

df = pd.read_csv("employee.csv")
# print(df.head())


user_query = input("ask query about data: ")

response = ollama.chat(
    model="phi3",
    messages=[
        {"role": "system", "content": "You are a data analysis assistant. Use the CSV summary to answer."},
        {"role": "user", "content": f"Here is the data:\n{df.head().to_string()}\n\nQuestion: {user_query}"}
    ]
)

print("\nAnalysis Result:")
print(response["message"]["content"])
