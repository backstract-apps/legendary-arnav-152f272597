

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b55cd3d199554b98a5d87ac834d65c5d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3NDk3NjUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlYTI0LTkzMDEtNzk2OS05OTgwLTZmYWMwZDlhNmVjMSJdfSwicnciOnsibnMiOlsiMDE5ZGVhMjQtOTMwMS03OTY5LTk5ODAtNmZhYzBkOWE2ZWMxIl19fSwicmlkIjoiMzcwOWU1NjEtZTNiMi00NjgzLTlkNzgtMTM3N2ViMjBjNmQxIn0.1suOUBMBf_4DKAM06W0EDFSEi-j7ilp0SWnO6YNIcslKXjzqVujOBCUgK6sEWBd8crwW_-sc2nbyQaCr1UmDDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

