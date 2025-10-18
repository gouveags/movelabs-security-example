from fastapi import FastAPI

from movelabs_security_example.routes import auth, root, study_resources

app = FastAPI(
    title="MoveLabs Security Example",
    version="1.0.0",
    description="A security-focused FastAPI example demonstrating JWT authentication, secure password hashing, and protected endpoints with curated web security learning resources.",
)

app.include_router(root.router)
app.include_router(auth.router)
app.include_router(study_resources.router)
