"""Compare two UTF-8 JSON objects mapping case IDs to string labels."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate ID: {key}")
        result[key] = value
    return result


def read(path):
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(data, dict) or any(
        not key.strip() or not isinstance(value, str) or not value.strip()
        for key, value in data.items()
    ):
        raise ValueError(f"{path}: expected nonblank IDs and string labels")
    return data


def score(gold, answers):
    if not gold or answers.keys() - gold.keys():
        raise ValueError("empty reference set or unexpected prediction IDs")
    wrong = sorted(k for k, v in answers.items() if gold[k] != v)
    correct = len(answers) - len(wrong)
    return dict(total=len(gold), correct=correct, answered=len(answers),
                accuracy=correct / len(gold), coverage=len(answers) / len(gold),
                wrong=wrong, missing=sorted(gold.keys() - answers.keys()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gold", type=Path)
    parser.add_argument("predictions", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(score(read(args.gold), read(args.predictions)), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
