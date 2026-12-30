import pytest

import db


@pytest.fixture
def conn():
    return db.connect(":memory:")


def test_save_and_update(conn):
    db.save_marks(conn, "1", "Asha", "DBMS", 50)
    db.save_marks(conn, "1", "Asha", "DBMS", 80)
    assert db.records(conn) == [("1", "Asha", "DBMS", 80)]


def test_rejects_invalid_marks(conn):
    with pytest.raises(ValueError):
        db.save_marks(conn, "1", "Asha", "DBMS", 101)


def test_report(conn):
    db.save_marks(conn, "1", "Asha", "DBMS", 80)
    db.save_marks(conn, "2", "Ravi", "DBMS", 30)
    assert db.course_report(conn) == [("DBMS", 55.0, 80, 50.0)]


def test_delete_removes_marks(conn):
    db.save_marks(conn, "1", "Asha", "DBMS", 80)
    assert db.delete_student(conn, "1")
    assert db.records(conn) == []
