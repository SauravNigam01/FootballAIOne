from graph import graph

def main():

    print("=" * 50)
    print("⚽ Football AI Assistant")
    print("Type 'exit' to quit")
    print("=" * 50)

    while True:

        query = input("\nAsk Football AI: ")

        if query.lower() == "exit":
            print("Goodbye!")
            break

        try:

            result = graph.invoke(
                {
                    "query": query,
                    "intent": "",
                    "articles": [],
                    "answer": ""
                }
            )

            print("\n" + "=" * 50)
            print("📰 SUMMARY")
            print("=" * 50)

            print(result["answer"])

            print("\n" + "=" * 50)
            print("🔗 SOURCES")
            print("=" * 50)

            articles = result.get("articles", [])

            if not articles:
                print("No sources found.")

            else:
                for idx, article in enumerate(articles, start=1):

                    print(f"\n{idx}. {article.get('title', 'No Title')}")
                    print(article.get("url", "No URL"))

        except Exception as e:
            print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()