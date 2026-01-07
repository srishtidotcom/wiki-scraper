import sys
from src.fetch import fetch_summary
from src.summarize import shorten

def main():
    if len(sys.argv) > 1:
        term = " ".join(sys.argv[1:])
    else:
        term = input("Enter term to search on Wikipedia: ").strip()

    if not term:
        print("Please enter a valid term or phrase.")
        return

    summary = fetch_summary(term)

    if not summary:
        print("Wikipedia page not found or term is ambiguous.")
        return

    print("\nSummary:\n")
    print(shorten(summary))

if __name__ == "__main__":
    main()
