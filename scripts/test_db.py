import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

engine = create_engine(os.getenv('DATABASE_URL'))

with engine.connect() as conn:
    # Test 1 : connexion
    result = conn.execute(text('SELECT 1'))
    print('Connexion OK :', result.fetchone())

    # Test 2 : pgvector
    result = conn.execute(text(
        "SELECT extname FROM pg_extension WHERE extname = 'vector'"
    ))

    row = result.fetchone()

    if row:
        print('pgvector OK')
    else:
        print('ERREUR : pgvector non installé')
