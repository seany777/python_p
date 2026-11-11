import os
import sqlite3
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "place.db")

CATE_ARRAY = [
    "MT1",
    "CS2",
    "CT1",
    "AT4",
    "AD5",
    "FD6",
    "CE7",
]


def init_db():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS places (
                cate TEXT NOT NULL,
                pref INTEGER NOT NULL,
                PRIMARY KEY (cate)
            )
        """)
        for i in CATE_ARRAY:
            cur.execute(
                "INSERT INTO places (cate,pref) VALUES (?,?) ON CONFLICT(cate) DO NOTHING",
                (i, 10),
            )
        conn.commit()
    except sqlite3.Error as e:
        print("DB 오류:", e)
        raise

    finally:
        if conn is not None:
            conn.close()


def load_cate():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        tot_tup = []
        for i in CATE_ARRAY:
            cur.execute(f"SELECT pref FROM places WHERE cate=?", (i,))
            tot_tup.append(cur.fetchone()[0])
        # print(tot_tup)
        tot = sum(tot_tup)
        random_n = random.randrange(1, tot + 1)
        index = 0
        for i in tot_tup:
            if random_n - i <= 0:

                return CATE_ARRAY[index]
            index += 1
            random_n -= i
        return CATE_ARRAY[1]
    except sqlite3.Error as e:
        print("DB 오류:", e)
    finally:
        if conn is not None:
            conn.close()


def apply_own(own_cate):
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("UPDATE places SET pref=pref+2 WHERE cate=?", (own_cate,))
        conn.commit()
    except sqlite3.Error as e:
        print("에러 발생이요", e)
    finally:
        if conn is not None:
            conn.close()
