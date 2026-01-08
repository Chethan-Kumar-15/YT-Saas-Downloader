# Deployment Guide

## Docker Compose (local)

1. Build and start services

```bash
docker-compose -f docker/docker-compose.yml up --build
```

2. Backend will be exposed on port 8000, frontend on port 3000 (if configured)

## Production

- Use the Dockerfile in `docker/` to build container images for the backend
- Use a managed Redis and PostgreSQL for production
- Configure secrets via environment variables (see `.env.example`)
- For frontend hosting, Vercel is recommended; backend can be deployed to AWS ECS/Fargate or any container host

## Notes
- Ensure you replace `SECRET_KEY` and other sensitive values in production
- Configure logging, monitoring, backups, and TLS for production deployments
