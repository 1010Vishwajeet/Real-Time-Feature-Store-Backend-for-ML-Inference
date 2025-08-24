#!/bin/bash

# Run the FastAPI server
echo "Starting the Feature Store Backend..."
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
