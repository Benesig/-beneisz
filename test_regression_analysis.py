import json

from pathlib import Path

from utils.quality_checker import (
    compare_repetition_issues
)


def main():

    run_dir = Path(
        "outputs/20261217_214514_240408"
    )

    original = json.loads(
        (run_dir / "best_draft.json").read_text(
            encoding="utf-8"
        )
    )

    candidate = json.loads(
        (run_dir / "targeted_candidate.json").read_text(
            encoding="utf-8"
        )
    )

    report = compare_repetition_issues(
        original,
        candidate
    )

    print("=" * 50)
    print("REGRESSION ANALYSIS")
    print("=" * 50)

    print(
        "Resolved:",
        len(report["resolved_issues"])
    )

    print(
        "New:",
        len(report["new_issues"])
    )

    print(
        "Remaining:",
        len(report["remaining_issues"])
    )

    print("\nNEW ISSUES:")

    for phrase, ids in report["new_issues"].items():

        print(f"{phrase}: {ids}")

    output_path = run_dir / "regression_report.json"

    output_path.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    print(f"\nSaved to: {output_path}")


if __name__ == "__main__":

    main()