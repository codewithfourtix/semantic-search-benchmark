import chromadb
import time
import shutil
import os
from benchmark_data import DOCUMENTS, QUERY_TESTS, get_metadata_for_doc

class BenchmarkRunner:
    def __init__(self):
        self.results = []
    
    def setup_collection(self, model_name, db_path):
        if os.path.exists(db_path):
            shutil.rmtree(db_path)
        
        client = chromadb.PersistentClient(path=db_path)
        
        if model_name == "default":
            collection = client.get_or_create_collection("benchmark_collection")
        else:
            from chromadb.utils import embedding_functions
            ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=model_name)
            collection = client.get_or_create_collection(
                "benchmark_collection",
                embedding_function=ef
            )
        
        return collection, client
    
    def add_documents(self, collection, model_name):
        docs_with_ids = [
            (doc, f"doc_{i}", get_metadata_for_doc(i))
            for i, doc in enumerate(DOCUMENTS)
        ]
        
        start = time.time()
        collection.add(
            documents=[d[0] for d in docs_with_ids],
            ids=[d[1] for d in docs_with_ids],
            metadatas=[d[2] for d in docs_with_ids]
        )
        add_time = time.time() - start
        
        return add_time
    
    def run_queries(self, collection, model_name):
        query_results = []
        
        for test in QUERY_TESTS:
            start = time.time()
            results = collection.query(
                query_texts=[test["query"]],
                n_results=3
            )
            query_time = time.time() - start
            
            top_distance = results['distances'][0][0] if results['distances'][0] else None
            top_document = results['documents'][0][0] if results['documents'][0] else None
            
            query_results.append({
                "query": test["description"],
                "query_time": query_time,
                "top_distance": top_distance,
                "top_document": top_document[:50] + "..." if top_document else "N/A"
            })
        
        return query_results
    
    def benchmark_model(self, model_name, db_path):
        print(f"\nTesting: {model_name}")
        print("=" * 80)
        
        collection, client = self.setup_collection(model_name, db_path)
        
        add_time = self.add_documents(collection, model_name)
        print(f"Documents added in: {add_time:.3f}s")
        
        query_results = self.run_queries(collection, model_name)
        
        avg_query_time = sum(q["query_time"] for q in query_results) / len(query_results)
        avg_distance = sum(q["top_distance"] for q in query_results) / len(query_results)
        
        print(f"Avg query time: {avg_query_time:.4f}s")
        print(f"Avg relevance distance: {avg_distance:.4f} (lower is better)")
        
        print(f"\n{'Query':<30} {'Time (ms)':<12} {'Distance':<12} {'Top Result':<25}")
        print("-" * 80)
        for q in query_results:
            print(f"{q['query']:<30} {q['query_time']*1000:<12.2f} {q['top_distance']:<12.4f} {q['top_document']:<25}")
        
        try:
            client.delete_collection("benchmark_collection")
        except:
            pass
        
        return {
            "model": model_name,
            "add_time": add_time,
            "avg_query_time": avg_query_time,
            "avg_distance": avg_distance,
            "queries": query_results
        }


def main():
    print("\n" + "="*80)
    print("ChromaDB Embedding Model Benchmark")
    print("="*80)
    print(f"Documents: {len(DOCUMENTS)}")
    print(f"Queries: {len(QUERY_TESTS)}")
    
    runner = BenchmarkRunner()
    
    models_to_test = [
        ("default", "./benchmark_db_default"),
        ("all-MiniLM-L6-v2", "./benchmark_db_minilm"),
        ("all-mpnet-base-v2", "./benchmark_db_mpnet"),
    ]
    
    all_results = []
    
    for model_name, db_path in models_to_test:
        result = runner.benchmark_model(model_name, db_path)
        all_results.append(result)
    
    print("\n\n" + "="*80)
    print("SUMMARY COMPARISON")
    print("="*80)
    print(f"{'Model':<25} {'Add Time (s)':<15} {'Avg Query (s)':<15} {'Avg Distance':<15}")
    print("-" * 80)
    
    for result in all_results:
        print(f"{result['model']:<25} {result['add_time']:<15.4f} {result['avg_query_time']:<15.4f} {result['avg_distance']:<15.4f}")
    
    print("\nWINNERS:")
    fastest_add = min(all_results, key=lambda x: x['add_time'])
    fastest_query = min(all_results, key=lambda x: x['avg_query_time'])
    best_relevance = min(all_results, key=lambda x: x['avg_distance'])
    
    print(f"  Fastest add: {fastest_add['model']}")
    print(f"  Fastest query: {fastest_query['model']}")
    print(f"  Best relevance: {best_relevance['model']}")
    
    print("\nCleaning up databases...")
    for _, db_path in models_to_test:
        try:
            if os.path.exists(db_path):
                shutil.rmtree(db_path)
        except Exception as e:
            print(f"  Could not delete {db_path}: {type(e).__name__}")
    
    print("\nBenchmark complete!\n")


if __name__ == "__main__":
    main()
