import json
import urllib.request


API_URL = "http://127.0.0.1:8000/ask"


def ask_question(question: str) -> dict:
    payload = json.dumps({
        "question": question
    }).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json"
        },
        method="POST",
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(
            response.read().decode("utf-8")
        )


def run_eval():

    with open(
        "eval/test_cases.json",
        "r",
        encoding="utf-8",
    ) as file:
        test_cases = json.load(file)

    passed = 0

    print("\n===== LEGIXO SELF-TEST =====\n")

    for case in test_cases:

        question = case["question"]
        expected_sources = set(
            case["expected_sources"]
        )
        answerable = case["answerable"]

        try:
            result = ask_question(question)

            returned_sources = {
                citation["source"]
                for citation in result["citations"]
            }

            if answerable:
                success = bool(
                    expected_sources
                    & returned_sources
                )
            else:
                success = (
                    len(returned_sources) == 0
                )

            status = "PASS" if success else "FAIL"

            if success:
                passed += 1

            print(
                f"[{status}] {case['id']}. "
                f"{question}"
            )

            print(
                f"      Sources: "
                f"{list(returned_sources)}"
            )

            print(
                f"      Answer: "
                f"{result['answer']}"
            )

            print()

        except Exception as error:

            print(
                f"[FAIL] {case['id']}. "
                f"{question}"
            )

            print(
                f"      Error: {error}\n"
            )

    total = len(test_cases)

    print("===== SUMMARY =====")
    print(f"Passed: {passed}/{total}")
    print(
        f"Failed: {total - passed}/{total}"
    )


if __name__ == "__main__":
    run_eval()