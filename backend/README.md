# Backend — Hashem Portfolio API (FastAPI)

## تشغيل محلي

```bash
cd backend
python3 -m venv venv && source venv/bin/activate   # اختياري
pip install -r requirements.txt
python -m app.seed          # ينشئ قاعدة البيانات + حساب الأدمن + المحتوى الأساسي
uvicorn app.main:app --reload --port 8000
```

الـ API بيشتغل على: http://localhost:8000
التوثيق التلقائي (Swagger): http://localhost:8000/docs

**بيانات دخول الأدمن الافتراضية:**
- اسم المستخدم: `hashem`
- كلمة المرور: `changeme123`

⚠️ **مهم:** غيّر كلمة المرور بعد أول نشر (راجع قسم "تغيير كلمة المرور" تحت).

---

## النشر على Render (مجاني)

1. ارفع مجلد `backend` لمستودع GitHub منفصل (أو استخدم نفس المستودع).
2. من [render.com](https://render.com) → New → Web Service → اختر المستودع.
3. الإعدادات:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `bash start.sh`
   - **Environment Variables:**
     - `SECRET_KEY` → قيمة عشوائية طويلة وسرية (مهم جداً للأمان)
     - `ADMIN_USERNAME` → اسم المستخدم اللي تبيه
     - `ADMIN_PASSWORD` → كلمة مرور قوية
4. بعد النشر، انسخ رابط الخدمة (مثال: `https://hashem-portfolio-api.onrender.com`) — بتحتاجه للفرونت اند.

ملاحظة: الخطة المجانية على Render "تنام" بعد فترة عدم استخدام، وأول طلب بعدها ياخذ ثواني للاستيقاظ — طبيعي وما يأثر على البيانات.

### قاعدة البيانات
افتراضياً SQLite (ملف محلي، كافي لموقع شخصي). لو حبيت PostgreSQL لاحقاً (أفضل لأن SQLite على Render المجاني ينمسح مع كل نشر جديد لأن القرص مؤقت):
1. أنشئ PostgreSQL database من Render (مجاني كذلك بحد أقصى مساحة صغيرة).
2. أضف Environment Variable: `DATABASE_URL` بالقيمة اللي يعطيك ياها Render.
3. أضف `psycopg2-binary` إلى `requirements.txt`.

---

## تغيير كلمة مرور الأدمن

أسهل طريقة: عدّل `ADMIN_USERNAME` و `ADMIN_PASSWORD` في Environment Variables على Render وأعد النشر (Redeploy) — السكربت `seed.py` ما بيكرر الحساب لو موجود بنفس الاسم، فلو غيرت الباسورد لازم أول مرة تحذف قاعدة البيانات القديمة أو تنشئ مستخدم أدمن جديد يدوياً:

```bash
python -c "
from app.database import SessionLocal
from app import models, auth
db = SessionLocal()
u = db.query(models.AdminUser).filter_by(username='hashem').first()
u.hashed_password = auth.get_password_hash('كلمة_مرور_جديدة_قوية')
db.commit()
"
```

---

## هيكل المشروع

```
backend/
  app/
    main.py        # نقطة الدخول + تجميع كل الراوترات
    database.py     # اتصال SQLAlchemy
    models.py        # جداول قاعدة البيانات
    schemas.py        # Pydantic (تحقق من صحة البيانات)
    auth.py            # تسجيل الدخول وتوكن JWT
    seed.py             # تعبئة المحتوى الأساسي (يعمل مرة وحدة، آمن يتكرر)
    routers/
      auth.py          # /api/auth/login
      singletons.py    # /api/profile و /api/contact
      generic.py       # مصنع CRUD عام لباقي الأقسام
```

كل قسم (مشاريع، شهادات، خبرات...) عنده Endpoint خاص فيه:
`GET /api/{resource}/` عام للجميع، و `POST` / `PUT /{id}` / `DELETE /{id}` محمية بتسجيل دخول الأدمن فقط.
