
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL


DATABASE_URL = URL.create(

    drivername='postgresql+psycopg2',

    username='postgres.kfxjuslvfmqmhagrbomg',
    password='0Oevz5i9Pm7eoIm6',
    host='aws-1-ap-south-1.pooler.supabase.com',
    port=5432,
    database='postgres'
)
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
