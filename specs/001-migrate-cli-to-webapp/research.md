# Research Summary: Migrate CLI to Full-Stack Web App

## Decision: Technology Stack Selection
**Rationale**: Selected FastAPI with SQLModel for backend due to Python compatibility with existing CLI, excellent async support, and automatic API documentation. Next.js for frontend due to React ecosystem, server-side rendering capabilities, and file-based routing. Neon DB for serverless PostgreSQL with familiar SQL interface.

**Alternatives considered**:
- Backend: Django (too heavy), Flask (less opinionated), Express.js (different language)
- Frontend: React + Vite (more setup required), Vue.js (different ecosystem), SvelteKit (smaller ecosystem)
- Database: SQLite (less scalable), MongoDB (different paradigm), PostgreSQL (self-hosted option)

## Decision: Real-time Synchronization Implementation
**Rationale**: For a single-user application with real-time sync requirement, using Server-Sent Events (SSE) or WebSockets provides the best user experience with minimal complexity. TanStack Query will handle client-side caching and background updates.

**Alternatives considered**:
- Polling (inefficient, higher server load)
- Manual refresh (poor UX)
- WebSockets (more complex setup than needed)

## Decision: Tag Management System
**Rationale**: Using a many-to-many relationship between todos and tags with shared tags across all todos simplifies the data model while meeting requirements. SQLModel supports this pattern well.

**Alternatives considered**:
- Storing tags as JSON in todo record (violates normalization, harder to query)
- Single tag per todo (doesn't meet requirements)
- Hierarchical tags (more complex than needed)

## Decision: API Design Pattern
**Rationale**: RESTful API with standard HTTP methods and status codes follows the specification requirement for REST conventions. FastAPI will provide automatic OpenAPI documentation.

**Alternatives considered**:
- GraphQL (more complex, overkill for todo app)
- RPC-style endpoints (less standard, harder to consume)

## Decision: Frontend State Management
**Rationale**: TanStack Query (React Query) provides excellent server state management, caching, and synchronization capabilities that align with the real-time sync requirement. Works well with Next.js.

**Alternatives considered**:
- Redux Toolkit (more boilerplate, overkill)
- Zustand (client-side only, doesn't handle server sync well)
- React Context (not ideal for server state management)