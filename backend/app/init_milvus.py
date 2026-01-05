from pymilvus import connections, FieldSchema, CollectionSchema, DataType, Collection

connections.connect(host="milvus", port="19530")

fields = [
    FieldSchema("id", DataType.INT64, is_primary=True, auto_id=True),
    FieldSchema("identity_id", DataType.VARCHAR, max_length=64),
    FieldSchema("embedding", DataType.FLOAT_VECTOR, dim=512)
]

schema = CollectionSchema(fields, "FACE-IDX biometric vectors")
collection = Collection("face_embeddings", schema)

collection.create_index(
    field_name="embedding",
    index_params={
        "index_type":"HNSW",
        "metric_type":"COSINE",
        "params":{"M":16,"efConstruction":200}
    }
)

collection.load()
