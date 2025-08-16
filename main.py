from utils import run_llama

def financial_summary(report):
    prompt = f"Summarize this financial report for executives:\n{report}"
    return run_llama(prompt)

if __name__ == "__main__":
    report = open("finance.txt").read()
    print(financial_summary(report))
