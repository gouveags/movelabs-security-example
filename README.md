# MoveLabs Security Example

A production-grade FastAPI application demonstrating secure authentication patterns, JWT token handling, and protected endpoints with a curated web security learning path.

## Quick Start

```bash
# Install dependencies
uv sync

# Start the server
uv run start

# Server runs at http://localhost:8000
# API docs at http://localhost:8000/docs
```

## Run Tests

```bash
# Install dev dependencies
uv sync --dev

# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov
```

## Try the API

```bash
# In another terminal, with the server running
uv run python examples/usage_example.py
```

## Security Architecture

### Public Endpoints (No Authentication)
- `GET /` - Root endpoint with API info
- `GET /health` - Health check
- `POST /auth/register` - User registration
- `POST /auth/login` - Login (returns JWT token)

### Protected Endpoints (Requires JWT)
- `GET /auth/me` - Get current user info
- `GET /study-resources/` - Get all security learning resources
- `GET /study-resources/by-level/{level}` - Filter resources by difficulty
- `GET /study-resources/{id}` - Get specific resource

### Security Features

**Authentication Flow:**
1. User registers with username, email, password
2. Password is hashed with Argon2id (OWASP recommended)
3. Login returns JWT token (30-minute expiration)
4. Token must be sent in `Authorization: Bearer <token>` header for protected endpoints

**Key Security Patterns:**
- Password hashing with Argon2id (memory-hard, GPU-resistant)
- JWT tokens with short expiration (30 minutes)
- Token verification on every protected request
- Separation of authentication vs authorization
- No sensitive data in JWT payload
- Proper HTTP status codes (401 Unauthorized, 403 Forbidden)

**Default User:**
- Username: `johndoe`
- Password: `secret`

## Project Structure

```

src/movelabs_security_example/
├── core/
│   ├── config.py            # Settings (SECRET_KEY, token expiration)
│   ├── security.py          # JWT & password hashing functions
│   └── dependencies.py      # Auth dependency (get_current_user)
├── db/
│   ├── base.py              # Database interface
│   ├── json_store.py        # JSON file implementation
│   └── data/                # JSON data files
├── models/                  # Pydantic schemas
│   ├── auth.py
│   ├── user.py
│   └── study_resource.py
└── routes/                  # API endpoints
    ├── root.py
    ├── auth.py
    └── study_resources.py
```

## Learning Resources

The `/study-resources` endpoints provide a structured learning path covering:
- HTTPS & TLS fundamentals
- Password storage best practices
- JWT security
- OWASP Top 10 vulnerabilities
- SQL injection & XSS prevention
- API security best practices
- And more...

Resources are categorized by level (beginner -> intermediate -> advanced -> expert) and include authoritative sources from OWASP, Auth0, Cloudflare, and security experts.

## Exercise (For Learning)

**Challenge:** Build your own simplified authentication system from scratch.

This exercise helps you understand how authentication works by implementing the core concepts yourself. You'll learn about password hashing, token generation, and protecting routes.

**Step 1: Password Hashing (Beginner)**
Create a simple password hasher:
1. Write a function that takes a plain text password and returns a hashed version
2. Write a function that verifies a password against a hash
3. Test both functions to ensure they work correctly

**Step 2: Token Generation (Beginner)**
Create a basic token system:
1. Generate a simple token when a user "logs in" (can be a random string or UUID)
2. Store the token in memory (dictionary mapping token -> username)
3. Create a function to validate if a token exists and return the associated user

**Step 3: Login Endpoint (Intermediate)**
Build a basic login endpoint:
1. Create a POST `/my-auth/login` endpoint
2. Accept username and password in the request body
3. Verify the password against stored credentials
4. Return a token on success, or error on failure

**Step 4: Protected Endpoint (Intermediate)**
Add authentication to a route:
1. Create a GET `/my-auth/profile` endpoint
2. Check if the request includes a valid token (in headers or query params)
3. Return user info if token is valid, or 401 error if not

**Learning Goals:**
- Understand why we never store plain text passwords
- See how tokens authenticate requests
- Learn the difference between authentication (who are you?) and authorization (what can you do?)
- Appreciate why production systems use JWT and Argon2id

**Bonus Challenges:**
- Add token expiration (tokens become invalid after 5 minutes)
- Implement a logout endpoint that invalidates a token
- Add a registration endpoint
- Compare your implementation to the production version in this repo

**I'm available to:**
- Review your solution and provide detailed feedback
- Answer questions about implementation approaches
- Discuss security trade-offs and best practices
- Help you understand how your simple version differs from production-grade auth

Feel free to reach out!

---

**Author:** Gabriel Gouvêa
**Purpose:** Educational - demonstrating secure FastAPI auth patterns
