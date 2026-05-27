# -*- coding: utf-8 -*-
import requests, json

BASE = 'http://localhost:3000/api'

# 1. Login
r = requests.post(f'{BASE}/user/login', json={'username':'test','password':'123456'})
token = r.json()['data']
h = {'Authorization': f'Bearer {token}'}
print('=== 1. USER LOGIN OK ===')

# 2. Get user info
r = requests.get(f'{BASE}/user/info', headers=h)
d = r.json()['data']
print(f"2. UserInfo: {d['nickname']}, articles={d['articleCount']}, fans={d['fansCount']}")

# 3. Article list
r = requests.get(f'{BASE}/article/list?page=1&size=5')
d = r.json()['data']
print(f"3. ArticleList: total={d['total']}, items={len(d['records'])}")
if d['records']:
    first_art = d['records'][0]
    print(f"   First: id={first_art['id']}, title={first_art['title'][:20]}")

# 4. Circle list
r = requests.get(f'{BASE}/circle/list')
d = r.json()
print(f"4. CircleList: {len(d['data'])} circles")
for c in d['data'][:3]:
    print(f"   - {c['name']}")

# 5. Follow/Unfollow
r = requests.post(f'{BASE}/user/follow/2', headers=h)
print(f"5. Follow user2: code={r.json()['code']}")
r = requests.delete(f'{BASE}/user/follow/2', headers=h)
print(f"6. Unfollow user2: code={r.json()['code']}")

# 7. Publish article
art = {'title':'API Test Article','summary':'Test summary','content':'<p>Test content body</p>','circleId':1}
r = requests.post(f'{BASE}/article', json=art, headers=h)
d = r.json()
artId = d.get('data')
print(f"7. Publish article: code={d['code']}, id={artId}")

if artId:
    # 8. Detail
    r = requests.get(f'{BASE}/article/detail/{artId}')
    d = r.json()
    print(f"8. ArticleDetail: title={d['data']['title']}")

    # 9-10. Like/Unlike
    r = requests.post(f'{BASE}/article/like/{artId}', headers=h)
    print(f"9. Like: code={r.json()['code']}")
    r = requests.delete(f'{BASE}/article/like/{artId}', headers=h)
    print(f"10. Unlike: code={r.json()['code']}")

    # 11-12. Collect/Uncollect
    r = requests.post(f'{BASE}/article/collect/{artId}', headers=h)
    print(f"11. Collect: code={r.json()['code']}")
    r = requests.delete(f'{BASE}/article/collect/{artId}', headers=h)
    print(f"12. Uncollect: code={r.json()['code']}")

    # 13. Delete article
    r = requests.delete(f'{BASE}/article/{artId}', headers=h)
    print(f"13. Delete article: code={r.json()['code']}")

# 14. Comment
r = requests.post(f'{BASE}/comment', json={'articleId':1,'content':'Nice article!'}, headers=h)
d = r.json()
print(f"14. Comment: code={d['code']}")

# 15. Get comments
r = requests.get(f'{BASE}/comment/article/1')
d = r.json()
print(f"15. Comments on art1: {len(d['data'])} comments")

# 16. Notifications
r = requests.get(f'{BASE}/notification/list?page=1&size=5', headers=h)
print(f"16. Notifications: code={r.json()['code']}")

# 17. Collections
r = requests.get(f'{BASE}/article/collections?page=1&size=5', headers=h)
print(f"17. Collections: code={r.json()['code']}")

# 18. Drafts
r = requests.get(f'{BASE}/draft/list', headers=h)
print(f"18. Drafts: code={r.json()['code']}")

# 19. Circle detail
r = requests.get(f'{BASE}/circle/detail/1')
d = r.json()
print(f"19. CircleDetail: name={d['data']['name']}")

# 20. Join circle
r = requests.post(f'{BASE}/circle/join/1', headers=h)
print(f"20. JoinCircle: code={r.json()['code']}")

# 21. Recommend
r = requests.get(f'{BASE}/recommend/articles?limit=5')
print(f"21. Recommend: code={r.json()['code']}")

# 22. Achievement
r = requests.get(f'{BASE}/achievement/list', headers=h)
print(f"22. Achievements: code={r.json()['code']}")

# 23. User follow list
r = requests.get(f'{BASE}/user/follow/list/1')
print(f"23. FollowList: code={r.json()['code']}")

# 24. User fans list
r = requests.get(f'{BASE}/user/fans/list/1')
print(f"24. FansList: code={r.json()['code']}")

# 25. Update user info
r = requests.put(f'{BASE}/user/info', json={'nickname':'清风明月','bio':'Test bio update'}, headers=h)
print(f"25. UpdateInfo: code={r.json()['code']}")

# Verify DB change
r = requests.get(f'{BASE}/user/info', headers=h)
print(f"    Verified bio: {r.json()['data']['bio']}")

# Restore
r = requests.put(f'{BASE}/user/info', json={'nickname':'清风明月','bio':'喜欢诗词，热爱生活'}, headers=h)

print('\n=== USER TESTS COMPLETE ===')

# === ADMIN TESTS ===
print('\n=== ADMIN TESTS ===')
r = requests.post(f'{BASE}/admin/login', json={'username':'admin','password':'admin1234'})
d = r.json()
print(f"A1. AdminLogin: code={d['code']}")
atoken = d.get('data','')
ah = {'Authorization': f'Bearer {atoken}'}

# Dashboard
r = requests.get(f'{BASE}/admin/dashboard', headers=ah)
d = r.json()
if d['code'] == 200:
    dd = d['data']
    print(f"A2. Dashboard: users={dd.get('totalUsers')}, articles={dd.get('totalArticles')}, comments={dd.get('totalComments')}")
else:
    print(f"A2. Dashboard FAILED: {d['message']}")

# User list
r = requests.get(f'{BASE}/admin/user/list?page=1&size=5', headers=ah)
d = r.json()
print(f"A3. UserList: code={d['code']}, total={d['data']['total'] if d['code']==200 else 'ERR'}")

# Article list
r = requests.get(f'{BASE}/admin/article/list?page=1&size=5', headers=ah)
d = r.json()
print(f"A4. ArticleList: code={d['code']}, total={d['data']['total'] if d['code']==200 else 'ERR'}")

# Comment list
r = requests.get(f'{BASE}/admin/comment/list?page=1&size=5', headers=ah)
d = r.json()
print(f"A5. CommentList: code={d['code']}")

# Circle list
r = requests.get(f'{BASE}/admin/circle/list?page=1&size=5', headers=ah)
d = r.json()
print(f"A6. CircleList: code={d['code']}")

# Verify DB sync - check article count
import pymysql
conn = pymysql.connect(host='localhost', user='root', password='root', database='literary_community')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM article WHERE deleted=0')
db_count = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM comment WHERE deleted=0')
cmt_count = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM user WHERE deleted=0')
usr_count = cur.fetchone()[0]
conn.close()
print(f"\nA7. DB Verify: users={usr_count}, articles={db_count}, comments={cmt_count}")

print('\n=== ALL TESTS COMPLETE ===')
