import argparse
import random
from api import fetch_problems
from filter import filter_problems

def main():
    parser = argparse.ArgumentParser(description="Problem recommender CLI")
    parser.add_argument("-r", "--refresh", action="store_true", help="Refresh problem cache")
    parser.add_argument("-l", "--min-rating", type=int, help="Minimum problem difficulty rating")
    parser.add_argument("-u", "--max-rating", type=int, help="Maximum problem difficulty rating")
    parser.add_argument("-t", "--tags", nargs="*", help="List of tags to filter by")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of problems to show")
    parser.add_argument("-s", "--show-tags", action="store_true", help="Whether to print problem tags")
    parser.add_argument("-d", "--show-difficulty", action="store_true", help="Whether to print problem difficulty")
    parser.add_argument("--min-contest-id", type=int, default=None, help="Minimum contest ID (to filter newer problems)")
    parser.add_argument("--max-contest-id", type=int, default=None, help="Maximum contest ID (to filter older problems)")
    args = parser.parse_args()

    problems = fetch_problems(force_refresh=args.refresh)
    filtered = filter_problems(
        problems,
        min_rating=args.min_rating,
        max_rating=args.max_rating,
        tags=args.tags,
        min_contest_id=args.min_contest_id,
        max_contest_id=args.max_contest_id,
    )
    
    count = min(args.count, len(filtered))
    picks = random.sample(filtered, count)

    if len(picks) == 0:
        print("No problems found matching criteria.")

    for i, problem in enumerate(picks, 1):
        # print(problem)
        print(f"{i}.")
        print(f"{problem['name']} ({problem['contestId']} {problem['index']})")
        print(f"https://codeforces.com/contest/{problem['contestId']}/problem/{problem['index']}")
        if args.show_tags:
            tags = ", ".join(problem.get("tags", []))
            print(f"[{tags}]")
        if args.show_difficulty:
            print(problem['rating'])
        if i != len(picks):
            print() # new line

if __name__ == "__main__":
    main()
