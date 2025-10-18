import uvicorn
from movelabs_security_example.app import app


def main():
    uvicorn.run(app, host="0.0.0.0", port=8000)
