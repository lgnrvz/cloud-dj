import sqlite3, json, sys, datetime
path = r'C:\Users\trackerteer\Cloud-DJ\genres-import.json'
recs = json.load(open(path, encoding='utf-8'))
db = r'C:\Users\trackerteer\Cloud-DJ\database.db'
conn = sqlite3.connect(db)
conn.execute("""CREATE TABLE IF NOT EXISTS song_meta (
    video_id TEXT PRIMARY KEY, artist TEXT, song TEXT, genre TEXT,
    source TEXT, fetched_at TEXT)""")
ts = datetime.datetime.now().isoformat(timespec='seconds')
n = 0
for r in recs:
    if not r.get('genre'):
        continue
    conn.execute("INSERT OR REPLACE INTO song_meta(video_id,artist,song,genre,source,fetched_at) "
                 "VALUES(?,?,?,?,?,?)",
                 (r['video_id'], r.get('artist'), r.get('song'), r['genre'], 'deezer', ts))
    n += 1
conn.commit()
print('imported', n, 'genre rows')
for row in conn.execute("SELECT genre, COUNT(*) c FROM song_meta GROUP BY genre ORDER BY c DESC LIMIT 12"):
    print('  ', row[0], row[1])
conn.close()
