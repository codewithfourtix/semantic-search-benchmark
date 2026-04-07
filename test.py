import chromadb

client = chromadb.Client()

collection = client.create_collection("my_collection")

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

print("=== Without Filter ===")
results = collection.query(
    query_texts=["football player scored a goal"],
    n_results=2
)
print(results['documents'])
print(results['distances'])


print("\n=== Only Sports Category ===")
results = collection.query(
    query_texts=["football player scored a goal"],
    n_results=2,
    where={"category": "sports"}  
)
print(results['documents'])
print(results['distances'])