from setuptools import setup, find_packages

setup(
    name="feature_store_backend",
    version="0.1.0",
    description="Real-Time Feature Store Backend for ML Inference",
    author="Vishwajeet Kulkarni",
    packages=find_packages(),
    install_requires=[
        "fastapi",
        "uvicorn",
        "pydantic",
        "sqlalchemy",
        "psycopg2-binary",
        "pymongo",
        "python-dotenv",
        "pandas",
        "scikit-learn",
        "numpy",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
)