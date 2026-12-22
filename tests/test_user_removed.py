"""Removing an account takes its list along, and nobody else's."""

from datetime import datetime

from sqlalchemy import delete, func, select

from app import users
from app.db import SessionLocal
from conftest import Installed

w = Installed()
GONE, KEPT = 4711, 4712


def test_a_removed_accounts_list_goes(client):
    with SessionLocal() as db:
        w.ensure_table(db)
        for uid in (GONE, KEPT):
            db.execute(w.table.insert().values(user_id=uid, title={}, ids={}, added_at=datetime(2026, 1, 1)))
        db.commit()
        users.forget(db, GONE)
        db.commit()
        user = w.table.c.user_id
        left = dict(db.execute(select(user, func.count()).where(user.in_([GONE, KEPT])).group_by(user)).tuples().all())
        assert left == {KEPT: 1}
        db.execute(delete(w.table).where(user == KEPT))
        db.commit()
