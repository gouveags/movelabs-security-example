from fastapi import APIRouter

router = APIRouter(tags=["root"])


@router.get("/")
def root():
    return {
        "message": "MoveLabs Security Example API",
        "version": "1.0.0",
        "endpoints": {
            "auth": "/auth",
            "study_resources": "/study-resources",
            "docs": "/docs",
        },
    }


@router.get("/health")
def health():
    return {"status": "healthy"}
