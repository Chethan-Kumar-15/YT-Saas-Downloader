# API Documentation

## Endpoints

- `GET /` — service health check
- `POST /api/validate` — Validate a YouTube URL and return video metadata
  - Request JSON: `{ "url": "https://..." }`
  - Response: video info JSON
- `POST /api/download` — Stream a video/audio download
  - Parameters: `url`, `format_type` (mp4|webm|mp3), `quality` (best|1080p|720p|480p|360p)
  - Response: StreamingResponse with `Content-Disposition: attachment`
- `GET /api/history` — Retrieve recent download history (demo in-memory store)
  - Query param: `limit` (optional)

## Security & Rate Limiting
- Rate limiting is enforced per-IP (SimpleMemoryLimiter in demo; Redis-based limiter available for production)
- Inputs are validated and sanitized, filenames are sanitized before use
- Service sets secure headers via middleware
