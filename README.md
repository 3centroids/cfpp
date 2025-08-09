# Codeforces problem picker

Simple (and therefore suboptimal) Codeforces problem picker.
Work in progress.

## Features

- Fetch and cache problem data from https://codeforces.com/api/problemset.problems
- Filter problems by minimum and/or maximum rating and tags
- Filter problems by age (contestId)
- Show problems' tags
- Repeat `n` times
- Cache problemset (`--refresh` flag)

## Usage

```bash
python3 src/main.py [options]
```

- Linux/MacOS
```bash
./run.sh [options]
```

- Windows
```cmd
run.bat [options]
```

## Options

| Flag |
|---|
| -r --refresh |
| -l --min-rating |
| -u --max-rating |
| -t --tags |
| -n --count |
| -s --show_tags |
| -d --show_difficulty |
| --min-contest-id |
| --max-contest-id |

### Example:

```bash
./run.sh -l 2000 -u 2300 -t dp math "divide and conquer" -s -n 5
```

## TODOs

- [ ] possibility to exclude tags
- [ ] optimize filtering
- [ ] error handling
- [ ] test if `run.bat` works
