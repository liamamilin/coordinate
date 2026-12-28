import sqlite3, tempfile
from pathlib import Path
def run(mode, root):
    db = root / (mode + ".db")
    init = sqlite3.connect(db, isolation_level=None, timeout=0)
    observed_mode = init.execute("PRAGMA journal_mode=" + mode).fetchone()[0]
    init.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, v INTEGER)")
    init.executemany("INSERT INTO t VALUES (?,?)", [(1,10),(2,20)])
    init.close()
    r = sqlite3.connect(db, isolation_level=None, timeout=0)
    w = sqlite3.connect(db, isolation_level=None, timeout=0)
    try:
        r.execute("BEGIN")
        old = r.execute("SELECT SUM(v) FROM t").fetchone()[0]
        w.execute("BEGIN IMMEDIATE")
        w.execute("UPDATE t SET v=v+1")
        try:
            w.execute("COMMIT")
            commit_while_reader = "success"
        except sqlite3.OperationalError as e:
            commit_while_reader = getattr(e, "sqlite_errorname", str(e))
        same = r.execute("SELECT SUM(v) FROM t").fetchone()[0]
        r.execute("COMMIT")
        if w.in_transaction:
            w.execute("COMMIT")
        fresh = r.execute("SELECT SUM(v) FROM t").fetchone()[0]
        w.execute("BEGIN")
        w.execute("UPDATE t SET v=0 WHERE id=1")
        w.execute("ROLLBACK")
        after_rollback = r.execute("SELECT SUM(v) FROM t").fetchone()[0]
        print(dict(mode=observed_mode, reader_before=old, writer_commit_while_reader=commit_while_reader, reader_same_transaction=same, reader_new_transaction=fresh, after_rollback=after_rollback))
        assert (old,same,fresh,after_rollback)==(30,30,32,32)
        assert commit_while_reader==("success" if mode=="WAL" else "SQLITE_BUSY")
    finally:
        r.close(); w.close()
if __name__=="__main__":
    print("SQLite",sqlite3.sqlite_version)
    with tempfile.TemporaryDirectory() as d:
        for mode in ("DELETE","WAL"): run(mode,Path(d))
