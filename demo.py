from agent import run

QUESTIONS = ["Đơn AN1001 của tôi đang ở đâu? SĐT 0901234567", "Kho còn PEN-01 không?", "Đơn AN9999 của tôi đang ở đâu?"]

if __name__ == "__main__":
    for question in QUESTIONS:
        print(f"Q: {question}")
        print(f"A: {run(question)}")

