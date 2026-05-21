# Multimodal RAG

A Dockerized FastAPI microservice platform for Retrieval-Augmented Generation (RAG). The system ingests documents, web pages, audio, and YouTube content; normalizes and chunks text; generates embeddings; stores vectors in ChromaDB; reranks results; and produces grounded answers using an LLM.

## Key Features

- API-first microservice design (FastAPI) with an API Gateway.
- Multimodal ingestion: PDF, DOCX, HTML, plain text, audio, and YouTube.
- Preprocessing: normalization, sentence-aware chunking, and metadata management.
- Embeddings via external model (NVIDIA NIM) and persistent vector storage using ChromaDB.
- Retrieval pipeline with neural reranking and context assembly for grounded generation.
- Docker-ready: each service has a Dockerfile and the stack can be orchestrated with `docker-compose`.

## Quickstart

Prerequisites: `Docker` (or Python 3.11+ to run services individually), `docker-compose`.

Run the full stack with Docker Compose:

```bash
docker compose up --build
```

This will start the API gateway, ingestion, preprocessing, embedding, vector store, retrieval, generation, and UI services as defined in `docker-compose.yml`.

Run a single service locally (example: gateway):

```bash
cd services/gateway
python -m uvicorn app.main:app --reload
```

Environment: copy `.env.example` to `.env` and fill in any external API keys (NVIDIA, Deepgram, etc.).

## Project Structure

Top-level folders:

- `services/` — individual microservices (ingestion, preprocessing, embedding, vector_store, retrieval, generation, gateway, ui)
- `shared/` — shared utilities, schemas and logging configuration
- `data/` — persisted uploads and vector DB files

See `PROJECT_DOCUMENTATION.md` for a detailed architecture overview and design rationale.

## Development

- Create a virtual environment and install dependencies per-service with `pip install -r services/<service>/requirements.txt`.
- Run the service's `app/main.py` or use `uvicorn` as shown above.
- Linting and tests: per-service `tests/` folders exist; run tests with your preferred test runner.

## Contributing

Contributions welcome. Open an issue or submit a pull request. Follow code style and include tests for new functionality.

## License

This repository does not include a license file. Add a `LICENSE` if you intend to make the project open source.

---

Repository: https://github.com/Vishnu-0509/MULTIMODAL-RAG
