# Face Detection System

A complete face detection and recognition system built with FastAPI, InsightFace, Milvus, and PostgreSQL.

## Features

- **Face Enrollment**: Register faces with employee code and name
- **Real-time Recognition**: WebSocket-based streaming face recognition
- **Vector Storage**: Efficient face embedding storage using Milvus
- **Identity Management**: PostgreSQL-based identity management with pgvector extension

## Architecture

- **Backend**: FastAPI application with InsightFace for face detection
- **Vector Database**: Milvus for efficient similarity search
- **Relational Database**: PostgreSQL with pgvector extension
- **Frontend**: React-based UI (in development)

## Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)

## Quick Start

1. **Clone the repository** (if not already done)

2. **Start all services**:
   ```bash
   docker-compose up -d
   ```

3. **Wait for services to initialize** (especially Milvus, which may take a minute)

4. **Access the API**:
   - API: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - Frontend: http://localhost:5173 (if UI is configured)

## API Endpoints

### POST /enroll
Enroll a new face identity.

**Request Body**:
```json
{
  "emp_code": "EMP001",
  "full_name": "John Doe",
  "images_base64": ["base64_encoded_image1", "base64_encoded_image2"]
}
```

**Response**:
```json
{
  "identity_id": "uuid",
  "inserted": 2
}
```

### WebSocket /stream
Real-time face recognition stream.

**Message Format** (Client -> Server):
```json
{
  "frame_base64": "base64_encoded_image"
}
```

**Response Format** (Server -> Client):
```json
{
  "status": "recognized|unknown|no_face",
  "name": "John Doe",  // if recognized
  "confidence": 0.85   // similarity score
}
```

### GET /health
Health check endpoint.

## Configuration

### Recognition Threshold
Edit `backend/app/config.py`:
- `RECOG_THRESHOLD`: Minimum similarity score for recognition (default: 0.65)
- `BLACKLIST_THRESHOLD`: Threshold for blacklist detection (default: 0.55)

### Database Connections
- PostgreSQL: `dbname=faceidx user=postgres password=postgres host=db`
- Milvus: `host=milvus port=19530`

## Development

### Backend Development

1. **Install dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Run locally** (ensure Docker services are running):
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

### Database Schema

The PostgreSQL schema includes:
- `identities`: Employee identity information
- `face_embeddings`: Face embedding vectors (512 dimensions)
- `recognition_logs`: Recognition event logs

## Troubleshooting

1. **Milvus connection errors**: Wait for Milvus to fully initialize (check logs: `docker-compose logs milvus`)

2. **Face not detected**: Ensure images are clear, well-lit, and contain visible faces

3. **Low recognition accuracy**: 
   - Increase number of enrollment images
   - Adjust `RECOG_THRESHOLD` in config.py
   - Ensure good quality enrollment images

## License

MIT

