
import chromadb
from chromadb.utils import embedding_functions

sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-mpnet-base-v2")

client = chromadb.PersistentClient(path="./my_chromadb")


collection = client.get_or_create_collection(name="my_collection",
embedding_function=sentence_transformer_ef)


count = collection.count()
print(f"Documents in collection: {count}")

if count == 0:
    print("Adding documents...")
    collection.add(
        documents=[
            "Ronaldo scored an incredible goal last night.",
            "Python is a great programming language for beginners.",
            "The stock market crashed badly this week.",
            "Messi won the World Cup with Argentina.",
            "Machine learning is used in stock price prediction.",
            "Real Madrid won the Champions League final.",
            "Interest rates are rising due to inflation.",
            "TensorFlow and PyTorch are popular deep learning frameworks."
        ],
        ids=["id1", "id2", "id3", "id4", "id5", "id6", "id7", "id8"],
        metadatas=[
            {"category": "sports", "year": 2023},
            {"category": "technology", "year": 2022},
            {"category": "finance", "year": 2023},
            {"category": "sports", "year": 2022},
            {"category": "technology", "year": 2023},
            {"category": "sports", "year": 2023},
            {"category": "finance", "year": 2023},
            {"category": "technology", "year": 2022}
        ]
    )
    print("Done.")

print("\n=== Search 1: Football related ===")
results = collection.query(
    query_texts=["who won a football trophy"],
    n_results=2
)
for doc, dist in zip(results['documents'][0], results['distances'][0]):
    print(f"  Distance: {dist:.3f} | {doc}")

print("\n=== Search 2: Money and economy ===")
results = collection.query(
    query_texts=["what is happening with money and economy"],
    n_results=2
)
for doc, dist in zip(results['documents'][0], results['distances'][0]):
    print(f"  Distance: {dist:.3f} | {doc}")

print("\n=== Search 3: AI and coding ===")
results = collection.query(
    query_texts=["tools used for artificial intelligence development"],
    n_results=2
)
for doc, dist in zip(results['documents'][0], results['distances'][0]):
    print(f"  Distance: {dist:.3f} | {doc}")