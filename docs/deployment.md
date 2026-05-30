# Deployment Guide

## Recommended Production Topology

- React static frontend on Cloud Run, Firebase Hosting, Vercel, or any CDN-backed static host.
- FastAPI backend on Cloud Run, GKE, or ECS.
- PostgreSQL on Cloud SQL, RDS, Neon, Supabase, or another managed Postgres provider.
- Redis on Memorystore, Elasticache, Upstash, or omitted unless background workers are added.
- Secret manager for `GOOGLE_API_KEY` and database credentials.

## Required Configuration

```bash
APP_ENV=production
BACKEND_CORS_ORIGINS=https://your-frontend.example.com
GOOGLE_API_KEY=...
GEMINI_MODEL=gemini-2.5-flash
DATABASE_URL=postgresql+asyncpg://...
```

## Migration

Apply `database/schema.sql` before starting the backend.

## Scaling Notes

- Run multiple backend replicas behind a load balancer.
- Move generation execution to a queue worker if workloads exceed request lifecycle expectations.
- Add Redis-backed job state if multiple workers need low-latency progress updates.
- Store generated reports in object storage for large exports.

## Security Checklist

- Restrict CORS to known frontend origins.
- Store API keys in a secret manager.
- Enable TLS at the edge and between services where supported.
- Use least-privilege database credentials.
- Add authentication before exposing generated projects publicly.
