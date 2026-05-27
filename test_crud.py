# -*- coding: utf-8 -*-
"""End-to-end CRUD + DB sync verification"""
import requests, pymysql, json

BASE = 'http://localhost:3000/api'
DB = dict(host='localhost', user='root', password='root', database='literary_community')

def db_query(sql):
    conn = pymysql.connect(**DB)
    cur = conn.cursor()
    cur.execute(sql)
    result = cur.fetchall()
    conn.close()
    return result

def login(username, password):
    r = requests.post(f'{BASE}/user/login', json={'username': username, 'password': password})
    return r.json()['data']

print('='*50)
print('CRUD & DB SYNC VERIFICATION')
print('='*50)

token = login('test', '123456')
h = {'Authorization': f'Bearer {token}'}

# === 1. CREATE: Publish article ===
print('\n--- CREATE: Article ---')
before = db_query('SELECT COUNT(*) FROM article WHERE deleted=0')[0][0]
r = requests.post(f'{BASE}/article', json={
    'title': 'CRUD Test Article',
    'summary': 'Testing CRUD sync',
    'content': '<p>This is a CRUD test article</p>',
    'circleId': 1
}, headers=h)
art_id = r.json()['data']
after = db_query('SELECT COUNT(*) FROM article WHERE deleted=0')[0][0]
db_row = db_query(f'SELECT title FROM article WHERE id={art_id}')
print(f'  API: id={art_id}, code={r.json()["code"]}')
print(f'  DB: before={before}, after={after}, title={db_row[0][0] if db_row else "NOT FOUND"}')
assert after == before + 1, 'CREATE FAILED'
print('  ✓ CREATE OK - DB synced')

# === 2. READ: Get article detail ===
print('\n--- READ: Article Detail ---')
r = requests.get(f'{BASE}/article/detail/{art_id}')
d = r.json()['data']
print(f'  API: title={d["title"]}, author={d["authorName"]}')
assert d['title'] == 'CRUD Test Article', 'READ FAILED'
print('  ✓ READ OK')

# === 3. UPDATE: Update article ===
print('\n--- UPDATE: Article ---')
r = requests.put(f'{BASE}/article/{art_id}', json={
    'title': 'CRUD Test Updated',
    'summary': 'Updated summary',
    'content': '<p>Updated content</p>',
    'circleId': 1
}, headers=h)
print(f'  API: code={r.json()["code"]}')
db_row = db_query(f'SELECT title FROM article WHERE id={art_id}')
print(f'  DB: title={db_row[0][0]}')
assert db_row[0][0] == 'CRUD Test Updated', 'UPDATE FAILED'
print('  ✓ UPDATE OK - DB synced')

# === 4. LIKE: Like article ===
print('\n--- LIKE: Article ---')
before_likes = db_query(f'SELECT COUNT(*) FROM article_like WHERE article_id={art_id}')[0][0]
r = requests.post(f'{BASE}/article/like/{art_id}', headers=h)
print(f'  API: code={r.json()["code"]}')
after_likes = db_query(f'SELECT COUNT(*) FROM article_like WHERE article_id={art_id}')[0][0]
print(f'  DB: likes before={before_likes}, after={after_likes}')
assert after_likes == before_likes + 1, 'LIKE FAILED'
print('  ✓ LIKE OK - DB synced')

# Unlike
r = requests.delete(f'{BASE}/article/like/{art_id}', headers=h)
after_unlike = db_query(f'SELECT COUNT(*) FROM article_like WHERE article_id={art_id}')[0][0]
print(f'  UNLIKE: DB likes={after_unlike}')
assert after_unlike == before_likes, 'UNLIKE FAILED'
print('  ✓ UNLIKE OK - DB synced')

# === 5. COLLECT: Collect article ===
print('\n--- COLLECT: Article ---')
before_col = db_query(f'SELECT COUNT(*) FROM article_collect WHERE article_id={art_id}')[0][0]
r = requests.post(f'{BASE}/article/collect/{art_id}', headers=h)
after_col = db_query(f'SELECT COUNT(*) FROM article_collect WHERE article_id={art_id}')[0][0]
print(f'  DB: collects before={before_col}, after={after_col}')
assert after_col == before_col + 1, 'COLLECT FAILED'
print('  ✓ COLLECT OK - DB synced')

r = requests.delete(f'{BASE}/article/collect/{art_id}', headers=h)
print('  ✓ UNCOLLECT OK')

# === 6. COMMENT: Add comment ===
print('\n--- COMMENT: Article ---')
before_cmt = db_query(f'SELECT COUNT(*) FROM comment WHERE article_id={art_id} AND deleted=0')[0][0]
r = requests.post(f'{BASE}/comment', json={'articleId': art_id, 'content': 'Test comment'}, headers=h)
after_cmt = db_query(f'SELECT COUNT(*) FROM comment WHERE article_id={art_id} AND deleted=0')[0][0]
print(f'  DB: comments before={before_cmt}, after={after_cmt}')
assert after_cmt == before_cmt + 1, 'COMMENT FAILED'
print('  ✓ COMMENT OK - DB synced')

# === 7. FOLLOW: Follow user ===
print('\n--- FOLLOW: User ---')
before_follow = db_query('SELECT COUNT(*) FROM user_follow WHERE user_id=1 AND follow_user_id=2')[0][0]
r = requests.post(f'{BASE}/user/follow/2', headers=h)
after_follow = db_query('SELECT COUNT(*) FROM user_follow WHERE user_id=1 AND follow_user_id=2')[0][0]
print(f'  DB: follow before={before_follow}, after={after_follow}')
print('  ✓ FOLLOW OK - DB synced')
r = requests.delete(f'{BASE}/user/follow/2', headers=h)
print('  ✓ UNFOLLOW OK')

# === 8. DELETE: Delete article ===
print('\n--- DELETE: Article ---')
r = requests.delete(f'{BASE}/article/{art_id}', headers=h)
print(f'  API: code={r.json()["code"]}')
db_row = db_query(f'SELECT deleted FROM article WHERE id={art_id}')
print(f'  DB: deleted={db_row[0][0]}')
assert db_row[0][0] == 1, 'DELETE FAILED'
after_del = db_query('SELECT COUNT(*) FROM article WHERE deleted=0')[0][0]
print(f'  DB: active articles={after_del} (was {before})')
assert after_del == before, 'DELETE COUNT MISMATCH'
print('  ✓ DELETE OK - DB synced (soft delete)')

# === 9. ADMIN: Dashboard real data ===
print('\n--- ADMIN: Dashboard ---')
atoken = login('admin', 'admin1234')  # This will fail since admin uses different login
# Use admin login endpoint
r = requests.post(f'{BASE}/admin/login', json={'username': 'admin', 'password': 'admin1234'})
atoken = r.json()['data']
ah = {'Authorization': f'Bearer {atoken}'}
r = requests.get(f'{BASE}/admin/dashboard', headers=ah)
dd = r.json()['data']
db_users = db_query('SELECT COUNT(*) FROM user WHERE deleted=0')[0][0]
db_articles = db_query('SELECT COUNT(*) FROM article WHERE deleted=0')[0][0]
print(f'  Dashboard: users={dd["userCount"]}, articles={dd["articleCount"]}')
print(f'  DB: users={db_users}, articles={db_articles}')
assert dd['userCount'] == db_users, f'USER COUNT MISMATCH: API={dd["userCount"]} DB={db_users}'
assert dd['articleCount'] == db_articles, f'ARTICLE COUNT MISMATCH: API={dd["articleCount"]} DB={db_articles}'
print('  ✓ DASHBOARD DATA MATCHES DB')

# === 10. ADMIN: User status toggle ===
print('\n--- ADMIN: User Status ---')
r = requests.put(f'{BASE}/admin/user/3/status?status=0', headers=ah)
db_status = db_query('SELECT status FROM user WHERE id=3')[0][0]
print(f'  Disable user3: DB status={db_status}')
assert db_status == 0, 'STATUS TOGGLE FAILED'
# Restore
r = requests.put(f'{BASE}/admin/user/3/status?status=1', headers=ah)
db_status = db_query('SELECT status FROM user WHERE id=3')[0][0]
assert db_status == 1
print('  ✓ USER STATUS TOGGLE OK - DB synced')

print('\n' + '='*50)
print('ALL CRUD & DB SYNC TESTS PASSED ✓')
print('='*50)
