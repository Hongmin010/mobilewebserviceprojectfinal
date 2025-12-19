
## 실행
```bash
python -m venv .venv
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo --room-id central-3f --room-name "중앙도서관 3층 열람실" --seats 20(더미 데이터)
python manage.py runserver 0.0.0.0:8000
```

## 브라우저 확인
- 웹: http://127.0.0.1:8000/web/
- 로그인: http://127.0.0.1:8000/accounts/login/
- Admin: http://127.0.0.1:8000/admin/
