# Executive OS Architecture

```mermaid
flowchart TD
    U[User via Web/Mobile] --> FE[React Dashboard]
    FE --> API[FastAPI Backend]
    API --> PM[Permission Manager]
    API --> PA[Planner Agent]
    API --> EA[Executor Agent]
    API --> MA[Memory Agent (Chroma)]
    API --> RA[Reflection Agent]

    EA --> G[Google APIs: Gmail + Calendar]
    EA --> P[Plaid API]
    API --> N[News Provider API]

    API --> PG[(PostgreSQL)]
    API --> R[(Redis)]
    MA --> C[(Chroma Local Vector DB)]
```

## Agent Responsibilities
- **Planner Agent**: breaks goals into executable tasks.
- **Executor Agent**: runs API tools through permission checks.
- **Memory Agent**: persists preferences, corrections, and behavioral patterns.
- **Reflection Agent**: weekly synthesis + prompt optimization suggestions.

## Security Model
- JWT for dashboard sessions.
- OAuth2 for Google account linking.
- Encrypted financial secrets with Fernet.
- All sensitive data sourced from environment variables.
