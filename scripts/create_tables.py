import sys

sys.path.insert(0, ".")

from backend.models import Base, engine

Base.metadata.create_all(engine)

print("Tables créées avec succès !")
