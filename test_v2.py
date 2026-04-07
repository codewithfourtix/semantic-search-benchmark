import chromadb 

client = chromadb.PersistentClient(path="./my_chromadb")

collection = client.get_or_create_collection("my_collection")

count = collection.count()
print(f"Number of documents in the collection: {count}")


if count == 0:
    print("Collection is empty. Adding documents...")
    collection.add(
        documents=[
            "Ronaldo scored an incredible goal last night.",
            "Python is a great programming language for beginners.",
            "The stock market crashed badly this week.",
            "Messi won the World Cup with Argentina.",
            "Machine learning is used in stock price prediction."
        ],
        ids=["id1", "id2", "id3", "id4", "id5"],
        metadatas=[
            {"category": "sports", "year": 2023},
            {"category": "technology", "year": 2022},
            {"category": "finance", "year": 2023},
            {"category": "sports", "year": 2022},
            {"category": "technology", "year": 2023}
        ]
    )
    print("Documents added successfully.")
else:
    print("Collection already has data. Skipping add.")

results = collection.query(
    query_texts=["football player scored a goal"],
    n_results=2
)
print("\nSearch Results:")
print(results['documents'])