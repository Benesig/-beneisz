import json

from copy import deepcopy
from pathlib import Path

from utils.storyboard_validator import (
    validate_storyboard
)


def run_test(name, storyboard, bible, expected):

    print(f"\n{name}")

    try:

        validate_storyboard(storyboard, bible)

        actual = True

        print("Validation: PASS")

    except ValueError as error:

        actual = False

        print("Validation: FAIL")
        print(error)

    passed = actual == expected

    print(
        "Test Result:",
        "PASS" if passed else "FAIL"
    )

    return passed


def main():

    print("=" * 50)
    print("STORYBOARD VALIDATOR TEST")
    print("=" * 50)

    storyboard = json.loads(
        Path(
            "outputs/storyboard_normalized.json"
        ).read_text(encoding="utf-8")
    )

    bible = json.loads(
        Path(
            "outputs/visual_bible_reviewed.json"
        ).read_text(encoding="utf-8")
    )

    results = []

    # Test 1: Valid storyboard

    results.append(
        run_test(
            "TEST 1: Valid Storyboard",
            storyboard,
            bible,
            True
        )
    )

    # Test 2: Invalid character

    invalid = deepcopy(storyboard)

    invalid["scenes"][0]["characters"] = [
        "CHAR_999"
    ]

    results.append(
        run_test(
            "TEST 2: Invalid Character",
            invalid,
            bible,
            False
        )
    )

    # Test 3: Invalid duration

    invalid = deepcopy(storyboard)

    invalid["scenes"][0]["duration_seconds"] = -5

    results.append(
        run_test(
            "TEST 3: Invalid Duration",
            invalid,
            bible,
            False
        )
    )

    # Test 4: Missing scene

    invalid = deepcopy(storyboard)

    invalid["scenes"].pop()

    results.append(
        run_test(
            "TEST 4: Missing Scene",
            invalid,
            bible,
            False
        )
    )

    # Test 5: Invalid prop

    invalid = deepcopy(storyboard)

    invalid["scenes"][0]["props"] = [
        "PROP_999"
    ]

    results.append(
        run_test(
            "TEST 5: Invalid Prop",
            invalid,
            bible,
            False
        )
    )

    # Test 6: Missing action

    invalid = deepcopy(storyboard)

    del invalid["scenes"][0]["action"]

    results.append(
        run_test(
            "TEST 6: Missing Action",
            invalid,
            bible,
            False
        )
    )

    print("\n" + "=" * 50)
    print("FINAL TEST REPORT")
    print("=" * 50)

    print(
        f"Passed: {sum(results)}/{len(results)}"
    )

    if all(results):
        print("All tests passed!")
    else:
        raise SystemExit(1)


if __name__ == "__main__":
    main()