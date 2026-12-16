from src.rag import ask_question

file_path = "data/uploads/sample.txt"

question = "What is Artificial Intelligence?"

answer = ask_question(
    file_path,
    question
)

print("\nQUESTION:", question)
print("\nRAG ANSWER:\n")
print(answer)