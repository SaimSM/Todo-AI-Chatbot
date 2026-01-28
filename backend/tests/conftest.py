import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from backend.src.main import app
from backend.src.database import get_session

# Use an in-memory SQLite database for testing
testing_engine = create_engine("sqlite:///test.db")

def create_db_and_tables_test():
    SQLModel.metadata.create_all(testing_engine)

def drop_db_and_tables_test():
    SQLModel.metadata.drop_all(testing_engine)

@pytest.fixture(name="session")
def session_fixture():
    create_db_and_tables_test()
    with Session(testing_engine) as session:
        yield session
    drop_db_and_tables_test()

@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        yield session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()
