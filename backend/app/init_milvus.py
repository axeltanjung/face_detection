from pymilvus import connections, FieldSchema, CollectionSchema, DataType, Collection, utility

def init_milvus():
    """Initialize Milvus collection if it doesn't exist"""
    connections.connect(host="milvus", port="19530")
    
    collection_name = "face_embeddings"
    
    # Check if collection exists
    if utility.has_collection(collection_name):
        print(f"Collection {collection_name} already exists")
        collection = Collection(collection_name)
        collection.load()
        return collection
    
    # Create collection if it doesn't exist
    fields = [
        FieldSchema("id", DataType.INT64, is_primary=True, auto_id=True),
        FieldSchema("identity_id", DataType.VARCHAR, max_length=64),
        FieldSchema("embedding", DataType.FLOAT_VECTOR, dim=512)
    ]
    
    schema = CollectionSchema(fields, "FACE-IDX biometric vectors")
    collection = Collection(collection_name, schema)
    
    # Create index
    collection.create_index(
        field_name="embedding",
        index_params={
            "index_type":"HNSW",
            "metric_type":"COSINE",
            "params":{"M":16,"efConstruction":200}
        }
    )
    
    collection.load()
    print(f"Collection {collection_name} created and loaded")
    return collection

# Initialize on import (for Docker startup)
try:
    init_milvus()
except Exception as e:
    print(f"Warning: Could not initialize Milvus: {e}")
