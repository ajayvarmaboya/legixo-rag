from app.retrieval import retrieve


queries = [
    "What is the notice period?",
    "How much rent is payable for Unit 4B?",
    "What percentage did Northfield offer to pay?",
    "How many days before the hearing must written arguments be filed?",
    "What is the mediation requirement?",
]


if __name__ == "__main__":

    for query in queries:

        print("\n" + "=" * 80)
        print("QUERY:", query)
        print("=" * 80)

        results = retrieve(
            query,
            top_k=3,
        )

        for rank, result in enumerate(
            results,
            start=1,
        ):

            print(f"\n#{rank}")

            print(
                "Semantic:",
                round(
                    result["semantic_score"],
                    4,
                ),
            )

            print(
                "Keyword:",
                round(
                    result["keyword_score"],
                    4,
                ),
            )

            print(
                "Combined:",
                round(
                    result["combined_score"],
                    4,
                ),
            )

            print(
                "Source:",
                result["metadata"].get(
                    "source_file"
                ),
            )

            print(
                "Text:",
                result["metadata"].get(
                    "text",
                    "",
                )[:250]
            )