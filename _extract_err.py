import json
import sqlite3

db = r"C:\Users\Shahrukh\.local\share\opencode\opencode.db"
con = sqlite3.connect(db)
cur = con.cursor()

sid = "ses_dbec95ec9ffeOaowYVbst6gv7b"
print("=== messages", sid)
for row in cur.execute(
    "SELECT seq, type, substr(data,1,500) FROM session_message WHERE session_id=? ORDER BY seq",
    (sid,),
):
    print(row[0], row[1], row[2].replace("\n", " ")[:420])
    print("---")

print("=== part types")
for row in cur.execute(
    """
    SELECT p.type, substr(p.data,1,240)
    FROM session_part p
    JOIN session_message m ON m.id = p.message_id
    WHERE m.session_id=?
    ORDER BY m.seq, p.ordinal
    """,
    (sid,),
):
    print(row[0], row[1].replace("\n", " ")[:220])
    print("---")
