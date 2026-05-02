

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c6614a69a30a4260b924b1c03ae467c6-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3MDIwMDUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlNzRiLWMzMDEtNzA4OC05NmFmLWNlMjVmZTFkYTA3MyJdfSwicnciOnsibnMiOlsiMDE5ZGU3NGItYzMwMS03MDg4LTk2YWYtY2UyNWZlMWRhMDczIl19fSwicmlkIjoiZjg4MTAzMGEtOGE1Mi00NjJiLTk4ZDMtMDgwOTBhZDA0YzVmIn0.pNzucj3Yot50mxGXiorSQ6ykhyLweJXuDEeu0OUciGN-Mnhul6tuHsn1nsYwD6b09cTpd9-fnibyucNEBUtuDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

