
# ۳. فایل راهنمای فارسی (راهنمای-کامل-فارسی.md)

```markdown
# راهنمای کامل آزمایشگاه تزریق SQL

## فهرست مطالب

1. [مقدمه و معرفی](#مقدمه-و-معرفی)
2. [ساختار پروژه](#ساختار-پروژه)
3. [نصب و راه‌اندازی](#نصب-و-راهاندازی)
4. [راهنمای گام به گام](#راهنمای-گام-به-گام)
5. [وظایف فایل‌ها](#وظایف-فایلها)
6. [آزمایش‌های عملی](#آزمایشهای-عملی)
7. [ابزارهای تست](#ابزارهای-تست)
8. [روش‌های دفاعی](#روشهای-دفاعی)
9. [گزارش‌گیری](#گزارشگیری)
10. [عیب‌یابی](#عیبیابی)
11. [بهترین روش‌ها](#بهترین-روشها)
12. [منابع آموزشی](#منابع-آموزشی)

## مقدمه و معرفی

### 🎯 هدف پروژه
آزمایشگاه تزریق SQL یک محیط آموزشی جامع برای:
- یادگیری مفاهیم تزریق SQL
- آزمایش تکنیک‌های مختلف نفوذ
- پیاده‌سازی روش‌های دفاعی
- توسعه مهارت‌های امنیتی

### 👥 مخاطبان
- توسعه‌دهندگان وب
- متخصصان امنیت
- دانشجویان کامپیوتر
- علاقه‌مندان به امنیت سایبری

### ⚠️ نکات مهم
- این پروژه **فقط برای اهداف آموزشی** طراحی شده است
- استفاده از آن برای تست سیستم‌های بدون مجوز **غیرقانونی** است
- شما مسئول استفاده از این ابزارها هستید

## ساختار پروژه

### 📁 ساختار کلی

sqlite-injection-lab/
├── 📁 database/ # مدیریت پایگاه داده
├── 📁 scripts/ # اسکریپت‌های تست
├── 📁 app/ # برنامه اصلی
├── 📁 payloads/ # مجموعه پیلودها
├── 📁 logs/ # فایل‌های لاگ
├── 📁 reports/ # گزارش‌های تست
├── config.py # تنظیمات
├── README.md # راهنمای انگلیسی
└── راهنمای-کامل-فارسی.md # این فایل

text

### 📊 جزئیات ساختار

#### 1. پوشه `database/`
database/
├── app.db # فایل اصلی دیتابیس SQLite
├── db_manager.py # مدیریت و راه‌اندازی دیتابیس
└── schema.sql # طرح ساختار دیتابیس

text

#### 2. پوشه `scripts/`
scripts/
├── advanced_attacks.py # حملات پیشرفته
├── automated_pentest.py # تست خودکار نفوذ
├── ids_system.py # سیستم تشخیص نفوذ
├── sqlmap_integration.py # یکپارچه‌سازی با SQLMap
└── 📁 exploit_scripts/ # اسکریپت‌های اکسپلویت اختصاصی
├── time_based_exploit.py # اکسپلویت Time-Based
├── union_exploit.py # اکسپلویت Union-Based
├── blind_exploit.py # اکسپلویت Blind-Based
├── second_order_exploit.py # اکسپلویت Second-Order
└── error_based_exploit.py # اکسپلویت Error-Based

text

#### 3. پوشه `app/`
app/
├── vulnerable_app.py # برنامه اصلی Flask
├── secure_db.py # کتابخانه امن دیتابیس
├── waf_middleware.py # فایروال برنامه وب
├── 📁 templates/ # قالب‌های HTML
│ ├── index.html # صفحه اصلی
│ ├── vulnerable_login.html # لاگین آسیب‌پذیر
│ ├── secure_login.html # لاگین امن
│ ├── dashboard.html # داشبورد
│ ├── vulnerable_search.html # جستجوی آسیب‌پذیر
│ └── vulnerable_report.html # گزارش آسیب‌پذیر
└── 📁 static/ # فایل‌های استاتیک
└── style.css # استایل CSS

text

#### 4. پوشه `payloads/`
payloads/
├── sqlite_payloads.txt # پیلودهای مخصوص SQLite
├── bypass_waf.txt # پیلودهای عبور از WAF
├── advanced_injection.txt # پیلودهای پیشرفته
└── payload_generator.py # تولید کننده پیلود

text

## نصب و راه‌اندازی

### پیش‌نیازهای نرم‌افزاری

#### 1. نصب Python
```bash
# بررسی نسخه Python
python --version
# خروجی باید 3.8 یا بالاتر باشد
2. نصب pip
bash
# بررسی نصب pip
pip --version
3. نصب Git (اختیاری)
bash
# برای دریافت پروژه از GitHub
git --version
🚀 راه‌اندازی پروژه
مرحله 1: دریافت پروژه
bash
# روش 1: دانلود مستقیم
# از GitHub پروژه را دانلود و extract کنید

# روش 2: استفاده از Git
git clone https://github.com/username/sqlite-injection-lab.git
cd sqlite-injection-lab
مرحله 2: نصب وابستگی‌ها
bash
# نصب کتابخانه‌های مورد نیاز
pip install flask sqlite3 requests beautifulsoup4

# یا اگر فایل requirements.txt موجود است
pip install -r requirements.txt
مرحله 3: راه‌اندازی دیتابیس
bash
# اجرای اسکریپت مدیریت دیتابیس
python database/db_manager.py
خروجی موفق:

text
==================================================
SQLite Database Manager for SQL Injection Lab
==================================================
Database path: /path/to/app.db
Database setup completed successfully!
Users: 5
Products: 7
مرحله 4: اجرای برنامه
bash
# اجرای برنامه Flask
python app/vulnerable_app.py
خروجی موفق:

text
============================================================
SQL Injection Lab - Vulnerable Application
============================================================
URL: http://localhost:5000
Database: /path/to/database/app.db
============================================================
 * Running on http://localhost:5000
 * Press CTRL+C to quit
مرحله 5: دسترسی به برنامه
مرورگر خود را باز کنید

به آدرس زیر بروید:

text
http://localhost:5000
صفحه اصلی آزمایشگاه را مشاهده خواهید کرد

🔧 تنظیمات پیشرفته
تغییر پورت برنامه
python
# در فایل config.py
APP_PORT = 5000  # تغییر به پورت مورد نظر
تغییر تنظیمات دیتابیس
python
# در فایل config.py
DATABASE_PATH = 'path/to/your/database.db'
فعال/غیرفعال کردن WAF
python
# در فایل config.py
WAF_ENABLED = True  # یا False
راهنمای گام به گام
📚 گام 1: آشنایی با محیط
1.1 بازدید از صفحه اصلی
آدرس: http://localhost:5000

شامل: معرفی پروژه، لینک‌های سریع، راهنمای شروع

1.2 بررسی بخش‌های مختلف
بخش آسیب‌پذیر (قرمز)

بخش امن (سبز)

ابزارهای تست

راهنمای شروع سریع

1.3 اعتبارهای تست
text
مدیر سیستم:
  کاربر: admin
  رمز: Admin123

کاربر عادی:
  کاربر: user1
  رمز: User123

کاربر تست:
  کاربر: test
  رمز: Test123
🧪 گام 2: آزمایش صفحه‌های آسیب‌پذیر
2.1 لاگین آسیب‌پذیر
به آدرس بروید: http://localhost:5000/vulnerable_login

فرم لاگین را مشاهده می‌کنید

تست پیلودها:

پیلود 1: بای‌پس لاگین

text
کاربری: ' OR '1'='1
رمز: هر چیزی
پیلود 2: دسترسی به ادمین

text
کاربری: admin'--
رمز: هر چیزی
پیلود 3: تست UNION

text
کاربری: ' UNION SELECT 1,2,3--
رمز: هر چیزی
نتایج را مشاهده کنید

2.2 جستجوی آسیب‌پذیر
به آدرس بروید: http://localhost:5000/vulnerable_search?q=test

کادر جستجو را پیدا کنید

تست پیلودها:

پیلود 1: استخراج جدول‌ها

text
' UNION SELECT name, sql, NULL, NULL FROM sqlite_master--
پیلود 2: استخراج کاربران

text
' UNION SELECT username, password_hash, email, NULL FROM users--
پیلود 3: تشخیص ستون‌ها

text
' ORDER BY 1--
' ORDER BY 2--
' ORDER BY 3--
نتایج جستجو را تحلیل کنید

2.3 گزارش آسیب‌پذیر
به آدرس بروید: http://localhost:5000/vulnerable_report

فرم فیلتر تاریخ را پر کنید

تست پیلودهای Time-Based:

پیلود 1: تاخیر ساده

text
2024-01-01' AND (SELECT randomblob(1000000000))--
پیلود 2: تاخیر شرطی

text
2024-01-01' AND (SELECT CASE WHEN (1=1) THEN randomblob(1000000000) ELSE 0 END)--
پاسخ‌های تاخیردار را مشاهده کنید

2.4 پروفایل کاربر
به آدرس بروید: http://localhost:5000/vulnerable_profile/1

تست پیلودهای Second-Order:

text
/vulnerable_profile/1' OR '1'='1
/vulnerable_profile/1' UNION SELECT 1,2,3--
🛡️ گام 3: آزمایش صفحه‌های امن
3.1 لاگین امن
به آدرس بروید: http://localhost:5000/secure_login

همان پیلودهای بخش آسیب‌پذیر را تست کنید

مشاهده کنید که پیلودها کار نمی‌کنند

بررسی ویژگی‌های امنیتی:

Parameterized Queries

Input Validation

Rate Limiting

🔧 گام 4: استفاده از ابزارهای تست
4.1 تست خودکار نفوذ
bash
# اجرای تست جامع
python scripts/automated_pentest.py http://localhost:5000
مراحل اجرا:

تشخیص نقاط انتهایی

تست هر پارامتر

شناسایی آسیب‌پذیری‌ها

تولید گزارش

4.2 تست پیشرفته
bash
# اجرای همه تکنیک‌ها
python scripts/advanced_attacks.py
تکنیک‌های تست شده:

Boolean-Based Injection

Union-Based Injection

Time-Based Injection

Error-Based Injection

4.3 سیستم تشخیص نفوذ
bash
# راه‌اندازی IDS
python scripts/ids_system.py
ویژگی‌های IDS:

مانیتورینگ بلادرنگ

تشخیص الگوهای تزریق

هشدار امنیتی

بلاک IP های مشکوک

4.4 یکپارچه‌سازی با SQLMap
bash
# تست اولیه
python scripts/sqlmap_integration.py http://localhost:5000/vulnerable_login --basic

# تست پیشرفته
python scripts/sqlmap_integration.py http://localhost:5000/vulnerable_login --advanced

# تست WAF Bypass
python scripts/sqlmap_integration.py http://localhost:5000/vulnerable_login --waf
📊 گام 5: تحلیل نتایج
5.1 بررسی گزارش‌ها
پوشه reports/ را بررسی کنید

انواع گزارش‌ها:

pentest_report_*.json: گزارش تست نفوذ

exploitation_report_*.json: گزارش اکسپلویت

sqlmap_report_*.json: گزارش SQLMap

5.2 تحلیل لاگ‌ها
پوشه logs/ را بررسی کنید

انواع لاگ‌ها:

app.log: لاگ برنامه

database.log: لاگ دیتابیس

ids.log: لاگ سیستم تشخیص نفوذ

waf_attacks.log: لاگ حملات بلاک شده

وظایف فایل‌ها
🗄️ فایل‌های مدیریت دیتابیس
1. database/db_manager.py
ایجاد و تنظیم پایگاه داده

ایجاد جداول و روابط

درج داده‌های نمونه

مدیریت connection pool

لاگ‌گیری عملیات دیتابیس

python
# مثال استفاده
from database.db_manager import AdvancedDatabaseManager

db = AdvancedDatabaseManager()
db.setup_database()  # ایجاد دیتابیس
db.test_connection()  # تست اتصال
2. database/schema.sql
تعریف ساختار کامل دیتابیس

ایجاد جداول، ایندکس‌ها، ویوها

درج داده‌های اولیه

تعریف توگرها (Triggers)

🌐 فایل‌های برنامه وب
3. app/vulnerable_app.py
برنامه اصلی Flask

تعریف routeهای آسیب‌پذیر

مدیریت session

لاگ‌گیری و گزارش‌گیری

python
# مثال یک route آسیب‌پذیر
@app.route('/vulnerable_login')
def vulnerable_login():
    # کوئری ناامن با string concatenation
    query = f"SELECT * FROM users WHERE username = '{username}'"
    # ...
4. app/secure_db.py
کتابخانه امن برای دسترسی به دیتابیس

Parameterized Queries

اعتبارسنجی ورودی

Rate Limiting

تشخیص حملات

python
# مثال استفاده امن
from app.secure_db import SecureSQLiteConnection

secure_db = SecureSQLiteConnection('path/to/db.db')
result = secure_db.execute_secure(
    "SELECT * FROM users WHERE username = ?",
    (username,),
    user_id=1,
    ip="192.168.1.1"
)
5. app/waf_middleware.py
فایروال برنامه وب

تشخیص الگوهای خطرناک

Rate Limiting

بلاک IP های مشکوک

python
# مثال استفاده
from app.waf_middleware import waf

@app.before_request
def apply_waf():
    return waf.middleware(lambda: None)()
🧪 فایل‌های تست و اکسپلویت
6. scripts/advanced_attacks.py
تست تمام تکنیک‌های تزریق SQL

تشخیص خودکار آسیب‌پذیری

تولید گزارش جامع

bash
# اجرا
python scripts/advanced_attacks.py http://localhost:5000
7. scripts/automated_pentest.py
تست خودکار نفوذ

اسکن نقاط انتهایی

ارزیابی ریسک

تولید گزارش

bash
# اجرا
python scripts/automated_pentest.py http://localhost:5000
8. scripts/ids_system.py
سیستم تشخیص نفوذ

مانیتورینگ بلادرنگ

تحلیل الگوها

هشدار امنیتی

bash
# اجرا
python scripts/ids_system.py
9. scripts/sqlmap_integration.py
واسط با SQLMap

اجرای خودکار SQLMap

پردازش نتایج

تولید گزارش

bash
# اجرا
python scripts/sqlmap_integration.py http://localhost:5000/vulnerable_login --advanced
💣 فایل‌های اکسپلویت اختصاصی
10. exploit_scripts/time_based_exploit.py
اکسپلویت Time-Based Blind SQLi

استخراج داده با تاخیر زمانی

تشخیص نسخه دیتابیس

دامپ جداول

bash
# اجرا
python scripts/exploit_scripts/time_based_exploit.py http://localhost:5000/vulnerable_report
11. exploit_scripts/union_exploit.py
اکسپلویت Union-Based SQLi

تشخیص تعداد ستون‌ها

استخراج ساختار دیتابیس

بازیابی داده

bash
# اجرا
python scripts/exploit_scripts/union_exploit.py http://localhost:5000/vulnerable_search?q=test
12. exploit_scripts/blind_exploit.py
اکسپلویت Boolean-Based Blind SQLi

استخراج بیتی داده

تحلیل پاسخ‌های True/False

استخراج هش رمز عبور

bash
# اجرا
python scripts/exploit_scripts/blind_exploit.py http://localhost:5000/vulnerable_login
13. exploit_scripts/error_based_exploit.py
اکسپلویت Error-Based SQLi

استخراج داده از پیام‌های خطا

استفاده از CAST و توابع

تشخیص اطلاعات سیستم

bash
# اجرا
python scripts/exploit_scripts/error_based_exploit.py http://localhost:5000/vulnerable_login
14. exploit_scripts/second_order_exploit.py
اکسپلویت Second-Order SQLi

تست ذخیره و اجرای پیلود

افزایش سطح دسترسی

تغییر داده‌های کاربران دیگر

bash
# اجرا
python scripts/exploit_scripts/second_order_exploit.py http://localhost:5000
🎯 فایل‌های پیلود
15. payloads/payload_generator.py
تولید خودکار پیلود

دسته‌بندی پیلودها

تولید انواع encoding

ذخیره در فایل

bash
# اجرا
python payloads/payload_generator.py
16. فایل‌های پیلود متنی
sqlite_payloads.txt: پیلودهای مخصوص SQLite

bypass_waf.txt: تکنیک‌های عبور از WAF

advanced_injection.txt: پیلودهای پیشرفته

🎨 فایل‌های قالب و استایل
17. قالب‌های HTML
index.html: صفحه اصلی

vulnerable_login.html: لاگین آسیب‌پذیر

secure_login.html: لاگین امن

dashboard.html: داشبورد کاربر

vulnerable_search.html: جستجوی آسیب‌پذیر

vulnerable_report.html: گزارش آسیب‌پذیر

18. app/static/style.css
استایل‌های CSS کلی

انیمیشن‌ها

responsive design

تم رنگی متناسب

⚙️ فایل‌های پیکربندی
19. config.py
تنظیمات کلی پروژه

مسیرهای فایل‌ها

تنظیمات امنیتی

ایجاد پوشه‌های لازم

python
# مثال تنظیمات
DATABASE_PATH = 'database/app.db'
APP_PORT = 5000
WAF_ENABLED = True
MAX_LOGIN_ATTEMPTS = 5
آزمایش‌های عملی
🧪 آزمایش 1: بای‌پس احراز هویت
هدف
عبور از سیستم احراز هویت بدون داشتن اعتبار معتبر

مراحل
به صفحه http://localhost:5000/vulnerable_login بروید

در فیلد کاربری وارد کنید: ' OR '1'='1

در فیلد رمز هر چیزی وارد کنید

روی دکمه Login کلیک کنید

مشاهده می‌کنید که وارد سیستم شده‌اید

تحلیل
کوئری اجرا شده: SELECT * FROM users WHERE username = '' OR '1'='1' AND password_hash = 'hash'

شرط '1'='1 همیشه true است

بنابراین کوئری همه کاربران را برمی‌گرداند

🧪 آزمایش 2: استخراج ساختار دیتابیس
هدف
به دست آوردن اطلاعات درباره جداول دیتابیس

مراحل
به صفحه http://localhost:5000/vulnerable_search بروید

در کادر جستجو وارد کنید:

text
' UNION SELECT name, sql, NULL, NULL FROM sqlite_master--
روی دکمه Search کلیک کنید

لیست جداول و ساختار آنها را مشاهده می‌کنید

تحلیل
جدول sqlite_master حاوی metadata دیتابیس است

ستون name: نام جدول

ستون sql: دستور CREATE TABLE

با UNION این داده‌ها به نتایج جستجو اضافه می‌شوند

🧪 آزمایش 3: تزریق Time-Based Blind
هدف
تشخیص وجود داده با استفاده از تاخیر زمانی

مراحل
به صفحه http://localhost:5000/vulnerable_report بروید

در فیلد From Date وارد کنید:

text
2024-01-01' AND (SELECT CASE WHEN (SELECT COUNT(*) FROM users WHERE username='admin')>0 THEN randomblob(1000000000) ELSE 0 END)--
روی دکمه Filter کلیک کنید

اگر پاسخ با تاخیر همراه بود، کاربر admin وجود دارد

تحلیل
تابع randomblob() در SQLite زمان‌بر است

اگر شرط true باشد، تابع اجرا و تاخیر ایجاد می‌شود

اگر false باشد، تابع اجرا نمی‌شود و پاسخ سریع است

🧪 آزمایش 4: Second-Order Injection
هدف
ذخیره پیلود و اجرای آن در عملیات بعدی

مراحل
به صفحه http://localhost:5000/vulnerable_profile/1 بروید

آدرس را تغییر دهید به:

text
http://localhost:5000/vulnerable_profile/1' UNION SELECT 1,2,3,4--
مشاهده کنید که کوئری اجرا می‌شود

اگر خطایی مشاهده کردید، تعداد ستون‌ها را تنظیم کنید

تحلیل
پیلود در URL ذخیره می‌شود

هنگام لود صفحه، پیلود اجرا می‌شود

این نوع تزریق در عملیات read/write بعدی اثر می‌گذارد

ابزارهای تست
🔧 ابزار 1: تست خودکار نفوذ
ویژگی‌ها
اسکن خودکار نقاط انتهایی

تست تمام پارامترها

شناسایی انواع تزریق

تولید گزارش جامع

دستورات
bash
# تست کامل
python scripts/automated_pentest.py http://localhost:5000

# تست یک endpoint خاص
python scripts/automated_pentest.py http://localhost:5000/vulnerable_login
خروجی
گزارش JSON در پوشه reports/

سطح خطر هر آسیب‌پذیری

پیلودهای موفق

توصیه‌های اصلاحی

🔧 ابزار 2: سیستم تشخیص نفوذ
ویژگی‌ها
مانیتورینگ بلادرنگ

تشخیص الگوهای خطرناک

هشدار امنیتی

بلاک IP های مشکوک

دستورات
bash
# راه‌اندازی IDS
python scripts/ids_system.py

# اجرا در پس‌زمینه
nohup python scripts/ids_system.py > ids.log 2>&1 &
خروجی
لاگ‌های امنیتی در logs/ids.log

هشدارهای بلادرنگ در کنسول

لیست IP های بلاک شده

🔧 ابزار 3: یکپارچه‌سازی با SQLMap
ویژگی‌ها
اجرای خودکار SQLMap

پردازش نتایج

تولید گزارش

پشتیبانی از WAF Bypass

دستورات
bash
# تست اولیه
python scripts/sqlmap_integration.py http://localhost:5000/vulnerable_login --basic

# تست پیشرفته
python scripts/sqlmap_integration.py http://localhost:5000/vulnerable_login --advanced

# تست WAF Bypass
python scripts/sqlmap_integration.py http://localhost:5000/vulnerable_login --waf
خروجی
گزارش SQLMap در پوشه reports/sqlmap_*/

داده‌های دامپ شده

خلاصه نتایج

🔧 ابزار 4: تولید کننده پیلود
ویژگی‌ها
تولید خودکار پیلود

دسته‌بندی پیلودها

encoding های مختلف

ذخیره در فایل

دستورات
bash
# تولید همه پیلودها
python payloads/payload_generator.py

# تولید پیلود خاص
python -c "from payloads.payload_generator import PayloadGenerator; pg = PayloadGenerator(); print(pg.get_random_payload('union'))"
خروجی
فایل‌های متنی در پوشه payloads/

فایل JSON شامل همه پیلودها

دسته‌بندی شده بر اساس نوع

روش‌های دفاعی
🛡️ دفاع 1: Parameterized Queries
پیاده‌سازی
python
# کد ناامن
def insecure_login(username, password):
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

# کد امن
def secure_login(username, password):
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
مزایا
جدا بودن داده از دستور

جلوگیری از تفسیر داده به عنوان دستور

پشتیبانی از همه دیتابیس‌ها

🛡️ دفاع 2: اعتبارسنجی ورودی
پیاده‌سازی
python
def validate_input(input_str):
    # طول ورودی
    if len(input_str) > 100:
        return False
    
    # کاراکترهای خطرناک
    dangerous = ["'", '"', '--', '/*', '*/', ';', '=', 'OR', 'AND', 'UNION']
    input_upper = input_str.upper()
    for char in dangerous:
        if char.upper() in input_upper:
            return False
    
    # pattern matching
    sql_patterns = [
        r"SELECT.*FROM",
        r"INSERT.*INTO",
        r"UPDATE.*SET",
        r"DELETE.*FROM",
        r"DROP.*TABLE",
        r"UNION.*SELECT"
    ]
    
    for pattern in sql_patterns:
        if re.search(pattern, input_upper):
            return False
    
    return True
مزایا
جلوگیری از ورود پیلودها

کاهش سطح حمله

تشخیص زودهنگام حملات

🛡️ دفاع 3: Least Privilege Principle
پیاده‌سازی در SQLite
sql
-- ایجاد کاربر با حداقل دسترسی
-- در SQLite این کار از طریق برنامه انجام می‌شود

-- در کد Python
def create_connection():
    conn = sqlite3.connect('database.db')
    
    # غیرفعال کردن دسترسی‌های خطرناک
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA secure_delete = ON")
    conn.execute("PRAGMA locking_mode = EXCLUSIVE")
    
    return conn
مزایا
محدودیت دسترسی به داده

کاهش آسیب‌پذیری

کنترل بهتر منابع

🛡️ دفاع 4: Web Application Firewall
پیاده‌سازی
python
class WebApplicationFirewall:
    def __init__(self):
        self.rules = [
            # SQL Injection rules
            {'pattern': r"(?i)(\b(union|select|insert|update|delete|drop)\b.*\b(from|where|into|values|set)\b)", 'score': 10},
            {'pattern': r"['\"]\s*(or|and)\s*['\"]?\s*[=<>]?\s*['\"]?\s*\w*\s*['\"]?\s*=\s*['\"]?\s*\w*", 'score': 15},
            {'pattern': r"(--|#|/\*|\*/)", 'score': 8},
            
            # XSS rules
            {'pattern': r"(<script.*?>.*?</script>|<script.*?/>)", 'score': 20},
            {'pattern': r"(onload|onerror|onclick|onmouseover)\s*=", 'score': 15},
        ]
    
    def inspect_request(self, request):
        total_score = 0
        for rule in self.rules:
            if re.search(rule['pattern'], request.data):
                total_score += rule['score']
        
        if total_score >= 25:
            return {'block': True, 'score': total_score}
        return {'block': False, 'score': total_score}
مزایا
تشخیص خودکار حملات

Rate Limiting

بلاک IP های مشکوک

لاگ‌گیری کامل

🛡️ دفاع 5: لاگ‌گیری و مانیتورینگ
پیاده‌سازی
python
class SecurityLogger:
    def __init__(self):
        import logging
        self.logger = logging.getLogger('Security')
        self.logger.setLevel(logging.DEBUG)
        
        # File handler
        fh = logging.FileHandler('logs/security.log')
        fh.setLevel(logging.DEBUG)
        
        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        
        self.logger.addHandler(fh)
    
    def log_attack(self, ip, payload, score):
        self.logger.warning(f"Attack detected - IP: {ip}, Payload: {payload[:100]}, Score: {score}")
        
        # همچنین در دیتابیس ذخیره شود
        self.log_to_database(ip, payload, score)
    
    def log_to_database(self, ip, payload, score):
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO attack_log (ip_address, payload, score, timestamp)
            VALUES (?, ?, ?, datetime('now'))
        ''', (ip, payload[:500], score))
        conn.commit()
        conn.close()
مزایا
ردیابی حملات

تحلیل الگوها

هشدار بلادرنگ

مستندات امنیتی

گزارش‌گیری
📈 انواع گزارش‌ها
1. گزارش تست نفوذ
محل: reports/pentest_report_*.json

محتوا:

json
{
  "target": "http://localhost:5000",
  "timestamp": "2024-01-01 12:00:00",
  "vulnerabilities": [
    {
      "endpoint": "/vulnerable_login",
      "parameter": "username",
      "technique": "boolean_based",
      "severity": "high",
      "payload": "' OR '1'='1",
      "recommendation": "Use parameterized queries"
    }
  ],
  "summary": {
    "total_vulnerabilities": 5,
    "high_severity": 3,
    "medium_severity": 2,
    "low_severity": 0
  }
}
2. گزارش اکسپلویت
محل: reports/exploitation_report_*.json

محتوا:

json
{
  "target": "http://localhost:5000",
  "technique": "union_based",
  "extracted_data": {
    "tables": ["users", "products", "orders"],
    "users": [
      {"username": "admin", "email": "admin@example.com"},
      {"username": "user1", "email": "user1@example.com"}
    ],
    "database_version": "3.35.0"
  },
  "execution_time": "120.5 seconds",
  "payloads_used": ["' UNION SELECT 1,2,3--", "' UNION SELECT name, sql FROM sqlite_master--"]
}
3. گزارش SQLMap
محل: reports/sqlmap_*/

فایل‌ها:

target/log: لاگ کامل اجرا

target/*.csv: داده‌های دامپ شده

summary.txt: خلاصه نتایج

📊 تحلیل گزارش‌ها
مراحل تحلیل
اولویت‌بندی: شروع با آسیب‌پذیری‌های High Severity

تکرارپذیری: تست مجدد آسیب‌پذیری‌ها

تاثیر: بررسی اثر آسیب‌پذیری بر سیستم

اصلاح: پیاده‌سازی راه‌حل‌های پیشنهادی

تست مجدد: اطمینان از رفع آسیب‌پذیری

مثال تحلیل
python
import json

def analyze_report(report_file):
    with open(report_file, 'r') as f:
        report = json.load(f)
    
    print(f"تعداد آسیب‌پذیری‌ها: {len(report['vulnerabilities'])}")
    
    # گروه‌بندی بر اساس severity
    severity_count = {'high': 0, 'medium': 0, 'low': 0}
    for vuln in report['vulnerabilities']:
        severity_count[vuln['severity']] += 1
    
    print(f"High: {severity_count['high']}, Medium: {severity_count['medium']}, Low: {severity_count['low']}")
    
    # نمایش 5 آسیب‌پذیری برتر
    print("\nآسیب‌پذیری‌های مهم:")
    for i, vuln in enumerate(report['vulnerabilities'][:5], 1):
        print(f"{i}. {vuln['endpoint']} - {vuln['technique']} - {vuln['severity']}")
        print(f"   پیلود: {vuln['payload'][:50]}...")
        print(f"   توصیه: {vuln['recommendation']}\n")
📋 ایجاد گزارش سفارشی
گزارش متن ساده
python
def create_text_report(report_data, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("گزارش تست نفوذ\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"هدف: {report_data['target']}\n")
        f.write(f"تاریخ: {report_data['timestamp']}\n")
        f.write(f"تعداد آسیب‌پذیری‌ها: {len(report_data['vulnerabilities'])}\n\n")
        
        f.write("آسیب‌پذیری‌ها:\n")
        f.write("-" * 40 + "\n")
        
        for i, vuln in enumerate(report_data['vulnerabilities'], 1):
            f.write(f"\n{i}. {vuln['technique'].upper()}\n")
            f.write(f"   نقطه انتهایی: {vuln['endpoint']}\n")
            f.write(f"   پارامتر: {vuln['parameter']}\n")
            f.write(f"   سطح خطر: {vuln['severity']}\n")
            f.write(f"   پیلود: {vuln['payload'][:80]}\n")
            f.write(f"   توصیه: {vuln['recommendation']}\n")
گزارش HTML
python
def create_html_report(report_data, filename):
    html = f"""
    <!DOCTYPE html>
    <html dir="rtl" lang="fa">
    <head>
        <meta charset="UTF-8">
        <title>گزارش تست نفوذ</title>
        <style>
            body {{ font-family: 'Vazirmatn', sans-serif; direction: rtl; }}
            .vuln-high {{ background-color: #f8d7da; border-right: 5px solid #dc3545; }}
            .vuln-medium {{ background-color: #fff3cd; border-right: 5px solid #ffc107; }}
            .vuln-low {{ background-color: #d1ecf1; border-right: 5px solid #17a2b8; }}
        </style>
    </head>
    <body>
        <h1>گزارش تست نفوذ</h1>
        <p>هدف: {report_data['target']}</p>
        <p>تاریخ: {report_data['timestamp']}</p>
        
        <h2>خلاصه</h2>
        <p>تعداد آسیب‌پذیری‌ها: {len(report_data['vulnerabilities'])}</p>
        
        <h2>جزئیات آسیب‌پذیری‌ها</h2>
    """
    
    for vuln in report_data['vulnerabilities']:
        severity_class = f"vuln-{vuln['severity']}"
        html += f"""
        <div class="{severity_class}" style="padding: 10px; margin: 10px 0;">
            <h3>{vuln['technique']}</h3>
            <p><strong>نقطه انتهایی:</strong> {vuln['endpoint']}</p>
            <p><strong>پارامتر:</strong> {vuln['parameter']}</p>
            <p><strong>سطح خطر:</strong> {vuln['severity']}</p>
            <p><strong>پیلود:</strong> <code>{vuln['payload'][:100]}</code></p>
            <p><strong>توصیه:</strong> {vuln['recommendation']}</p>
        </div>
        """
    
    html += """
    </body>
    </html>
    """
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html)
عیب‌یابی
🐛 مشکلات رایج و راه‌حل‌ها
مشکل 1: خطای اتصال به دیتابیس
text
خطا: sqlite3.OperationalError: unable to open database file
راه‌حل‌ها:

bash
# 1. بررسی وجود فایل دیتابیس
ls -la database/app.db

# 2. بررسی دسترسی‌ها
chmod 755 database/app.db
chmod 755 database/

# 3. بررسی مسیر در config.py
# فایل config.py را باز کرده و DATABASE_PATH را بررسی کنید

# 4. ایجاد دیتابیس دستی
python database/db_manager.py --force
مشکل 2: پورت در حال استفاده
text
خطا: OSError: [Errno 98] Address already in use
راه‌حل‌ها:

bash
# 1. پیدا کردن فرآیند
lsof -ti:5000

# 2. پایان دادن به فرآیند
kill -9 $(lsof -ti:5000)

# 3. تغییر پورت
# در فایل config.py:
# APP_PORT = 5001

# 4. استفاده از پورت دیگر در اجرا
python app/vulnerable_app.py --port 5001
مشکل 3: خطای کتابخانه‌ها
text
خطا: ModuleNotFoundError: No module named 'flask'
راه‌حل‌ها:

bash
# 1. نصب کتابخانه‌ها
pip install flask sqlite3 requests beautifulsoup4

# 2. نصب مجدد
pip uninstall flask
pip install flask

# 3. استفاده از virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
مشکل 4: خطای قالب‌های HTML
text
خطا: TemplateNotFound: index.html
راه‌حل‌ها:

bash
# 1. بررسی مسیر قالب‌ها
ls -la app/templates/

# 2. بررسی تنظیمات Flask
# در فایل vulnerable_app.py:
# template_folder='app/templates'

# 3. کپی قالب‌ها
cp -r templates/ app/templates/

# 4. تغییر encoding فایل‌ها
for file in app/templates/*.html; do
    iconv -f ISO-8859-1 -t UTF-8 "$file" > "${file}.utf8"
    mv "${file}.utf8" "$file"
done
مشکل 5: خطای Unicode در خروجی
text
خطا: UnicodeEncodeError: 'charmap' codec can't encode character
راه‌حل‌ها:

python
# 1. تنظیم encoding در Python
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 2. تنظیم environment variable
# در ترمینال:
export PYTHONIOENCODING=utf-8

# در Windows:
set PYTHONIOENCODING=utf-8

# 3. استفاده از codecs
import codecs
with codecs.open('file.txt', 'w', 'utf-8') as f:
    f.write(text)
🔍 دیباگینگ پیشرفته
فعال کردن لاگ‌گیری دقیق
python
# در فایل vulnerable_app.py
import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/debug.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
مانیتورینگ کوئری‌های دیتابیس
python
# در فایل secure_db.py
import sqlite3
import time

def execute_with_logging(query, params=None):
    start_time = time.time()
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    
    execution_time = time.time() - start_time
    
    # لاگ کردن
    with open('logs/sql_queries.log', 'a', encoding='utf-8') as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {execution_time:.4f}s - {query[:200]}\n")
    
    return cursor.fetchall()
تست واحد برای آسیب‌پذیری‌ها
python
import unittest
import requests

class TestSQLInjection(unittest.TestCase):
    def setUp(self):
        self.base_url = "http://localhost:5000"
    
    def test_union_injection(self):
        response = requests.get(f"{self.base_url}/vulnerable_search", params={'q': "' UNION SELECT 1,2,3--"})
        self.assertNotEqual(response.status_code, 500, "Server error on UNION injection")
    
    def test_boolean_injection(self):
        response = requests.post(f"{self.base_url}/vulnerable_login", 
                                data={'username': "' OR '1'='1", 'password': 'test'})
        self.assertNotIn('error', response.text.lower(), "Boolean injection failed")
    
    def test_secure_endpoint(self):
        response = requests.post(f"{self.base_url}/secure_login",
                                data={'username': "' OR '1'='1", 'password': 'test'})
        self.assertNotIn('welcome', response.text.lower(), "Secure endpoint vulnerable")

if __name__ == '__main__':
    unittest.main()
بهترین روش‌ها
💡 برای توسعه‌دهندگان
1. همیشه از Parameterized Queries استفاده کنید
python
# بد
cursor.execute(f"SELECT * FROM users WHERE username = '{username}'")

# خوب
cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
2. ورودی کاربر را اعتبارسنجی کنید
python
def validate_user_input(input_str, max_length=100, allowed_chars=None):
    # طول
    if len(input_str) > max_length:
        return False
    
    # کاراکترهای مجاز
    if allowed_chars:
        for char in input_str:
            if char not in allowed_chars:
                return False
    
    # الگوهای خطرناک
    dangerous_patterns = [
        r"['\"]\s*(or|and)\s*['\"]",
        r"--|#|/\*|\*/",
        r";\s*\w",
        r"union\s+select",
        r"insert\s+into",
        r"update\s+\w+\s+set",
        r"delete\s+from",
        r"drop\s+table",
        r"truncate\s+table",
    ]
    
    import re
    for pattern in dangerous_patterns:
        if re.search(pattern, input_str, re.IGNORECASE):
            return False
    
    return True
3. از کمترین سطح دسترسی استفاده کنید
python
# در SQLite
conn = sqlite3.connect('database.db')

# غیرفعال کردن دسترسی‌های خطرناک
conn.execute("PRAGMA secure_delete = ON")
conn.execute("PRAGMA locking_mode = EXCLUSIVE")

# فقط دسترسی‌های لازم
# (در SQLite این کار در سطح برنامه انجام می‌شود)
4. خطاها را به کاربر نمایش ندهید
python
try:
    result = cursor.execute(query, params)
except sqlite3.Error as e:
    # لاگ کردن خطا
    logger.error(f"Database error: {e}")
    
    # نمایش پیام عمومی به کاربر
    return "خطای سیستمی رخ داده است. لطفا دوباره تلاش کنید."
5. به طور منظم تست امنیتی انجام دهید
bash
# تست ماهانه
python scripts/automated_pentest.py http://localhost:5000

# تست پس از هر تغییر
python -m pytest tests/security_tests.py

# تست با ابزارهای خارجی
sqlmap -u "http://localhost:5000/vulnerable_login" --batch
💡 برای تست نفوذ
1. فقط روی سیستم‌های مجاز تست انجام دهید
مجوز کتبی بگیرید

محدوده تست را مشخص کنید

زمان تست را هماهنگ کنید

2. از داده‌های تست استفاده کنید
python
# داده‌های تست ایمن
test_data = {
    'safe': ['test123', 'user@example.com', 'کلمه عبور'],
    'malicious': ["' OR '1'='1", "admin'--", "' UNION SELECT 1,2,3--"]
}
3. گزارش‌های کامل تهیه کنید
python
def create_comprehensive_report(findings):
    report = {
        'executive_summary': '',
        'technical_details': [],
        'risk_assessment': {},
        'recommendations': [],
        'evidence': [],
        'appendix': {}
    }
    
    # پر کردن گزارش
    return report
4. آسیب‌پذیری‌ها را مسئولانه گزارش دهید
آسیب‌پذیری را مستند کنید

به مالک سیستم گزارش دهید

زمان مناسب برای رفع بدهید

پس از رفع، تست مجدد انجام دهید

5. قوانین و مقررات را رعایت کنید
قوانین کشوری

قوانین بین‌المللی

اخلاق حرفه‌ای

حریم خصوصی

💡 برای مدیریت پروژه
1. محیط توسعه امن
bash
# جدا کردن محیط توسعه و تولید
# development/
# production/

# استفاده از environment variables
export DATABASE_URL="sqlite:///dev.db"
export SECRET_KEY="dev-secret-key"
export DEBUG=True
2. کنترل نسخه امن
bash
# عدم commit اطلاعات حساس
echo "database/app.db" >> .gitignore
echo "config.py" >> .gitignore
echo "*.log" >> .gitignore

# استفاده از git-secrets
git secrets --install
git secrets --add 'password.*='
git secrets --add 'secret_key.*='
3. مستندسازی کامل
python
"""
ماژول: secure_db.py
توضیحات: کتابخانه امن برای دسترسی به دیتابیس

ویژگی‌ها:
- Parameterized Queries
- Input Validation
- Rate Limiting
- Attack Detection

نکات امنیتی:
1. همیشه از execute_secure استفاده کنید
2. پارامترها را به صورت tuple ارسال کنید
3. IP کاربر را برای لاگ‌گیری ارسال کنید

مثال:
    secure_db.execute_secure(
        "SELECT * FROM users WHERE username = ?",
        (username,),
        user_id=user_id,
        ip=request.remote_addr
    )
"""
4. آموزش مستمر تیم
جلسات هفتگی امنیتی

کارگاه‌های عملی

اشتراک دانش

تمرین‌های گروهی

5. مانیتورینگ و بهبود مستمر
python
class SecurityMetrics:
    def __init__(self):
        self.metrics = {
            'attacks_blocked': 0,
            'false_positives': 0,
            'response_time': [],
            'vulnerabilities_fixed': 0
        }
    
    def track_attack(self, attack_type, blocked):
        if blocked:
            self.metrics['attacks_blocked'] += 1
        # ...
    
    def generate_monthly_report(self):
        # تولید گزارش ماهانه
        pass
منابع آموزشی
📚 منابع فارسی
کتاب‌ها
"امنیت برنامه‌های وب" - انتشارات نص

"تست نفوذ وب" - انتشارات کیان رایانه

"SQL Injection به زبان ساده" - انتشارات دیباگران

وبسایت‌ها
امنیت IT ایران (https://www.itsecurity.ir)

پرتو安全 (https://partoweb.net)

سیسوگ (https://sysog.ir)

دوره‌های آموزشی
دوره امنیت وب - دانشگاه شریف

کارگاه تست نفوذ - مؤسسه کهکشان نور

دوره CEH فارسی - آکادمی امنیت

📚 منابع انگلیسی
مستندات رسمی
OWASP SQL Injection Prevention Cheat Sheet

SQLite Security

Flask Security Considerations

کتاب‌ها
"The Web Application Hacker's Handbook" - Stuttard & Pinto

"SQL Injection Attacks and Defense" - Justin Clarke

"Black Hat Python" - Justin Seitz

دوره‌های آنلاین
Web Security Fundamentals - Coursera

SQL Injection for Beginners - Udemy

Advanced Penetration Testing - Cybrary

🛠️ ابزارهای پیشرفته
اسکنرهای امنیتی
SQLMap: ابزار تست تزریق SQL

Burp Suite: پلتفرم تست امنیت وب

OWASP ZAP: اسکنر امنیت وب رایگان

Nessus: اسکنر آسیب‌پذیری

Acunetix: اسکنر وب اپلیکیشن

فریم‌ورک‌های تست نفوذ
Metasploit: فریم‌ورک تست نفوذ

Cobalt Strike: پلتفرم تست نفوذ

Empire: فریم‌ورک post-exploitation

BeEF: فریم‌ورک اکسپلویت مرورگر

ابزارهای تحلیل امنیتی
Wireshark: آنالیزور شبکه

IDA Pro: دیساسمبلر و دیباگر

Ghidra: فریم‌ورک reverse engineering

Volatility: آنالیز حافظه

🎓 تمرین‌های عملی
آزمایشگاه‌های آنلاین
OWASP WebGoat: برنامه آموزشی امنیت وب

DVWA (Damn Vulnerable Web App): وب‌اپلیکیشن آسیب‌پذیر

bWAPP: برنامه باگ‌یابی وب

HackTheBox: پلتفرم تمرین هک قانونی

TryHackMe: پلتفرم آموزش امنیت

چالش‌های امنیتی
CTF (Capture The Flag): مسابقات امنیتی

Bug Bounty Programs: برنامه‌های باگ بانتی

Security Labs: آزمایشگاه‌های مجازی

Code Review Exercises: تمرین بررسی کد

🤝 جامعه و انجمن‌ها
انجمن‌های فارسی
انجمن امنیت اطلاعات ایران

گروه‌های تلگرامی امنیت

فروم‌های تخصصی امنیت

انجمن‌های بین‌المللی
OWASP: انجمن امنیت وب

ISACA: انجمن حسابرسی و کنترل سیستم‌های اطلاعاتی

(ISC)²: انجمن متخصصان امنیت سایبری

SANS Institute: مؤسسه آموزش امنیت

کنفرانس‌ها
Black Hat: کنفرانس امنیتی

DEF CON: کنفرانس هکرها

RSA Conference: کنفرانس امنیت اطلاعات

HITB: کنفرانس امنیتی مالزی

نتیجه‌گیری
آزمایشگاه تزریق SQL یک محیط آموزشی کامل برای یادگیری مفاهیم امنیت وب است. با استفاده از این پروژه می‌توانید:

یادگیری عملی: مفاهیم تئوری را در عمل ببینید

تست امنیتی: برنامه‌های خود را تست کنید

دفاع: روش‌های دفاعی را پیاده‌سازی کنید

گزارش‌گیری: گزارش‌های امنیتی تولید کنید

نکات پایانی
برای توسعه‌دهندگان
امنیت را از ابتدا در نظر بگیرید

به طور مداوم آموزش ببینید

از ابزارهای امنیتی استفاده کنید

کدهای خود را بررسی کنید

برای متخصصان امنیت
به روز بمانید

در جامعه مشارکت کنید

دانش خود را به اشتراک بگذارید

اخلاق حرفه‌ای را رعایت کنید

برای مدیران
فرهنگ امنیتی ایجاد کنید

منابع کافی اختصاص دهید

آموزش مستمر تیم

مانیتورینگ و بهبود مستمر

🔮 آینده پروژه
برنامه‌های توسعه آینده
پشتیبانی از دیتابیس‌های دیگر (MySQL, PostgreSQL)

افزودن آسیب‌پذیری‌های بیشتر (XSS, CSRF, etc.)

توسعه رابط کاربری پیشرفته

اضافه کردن ماژول‌های آموزشی تعاملی

مشارکت در توسعه
گزارش باگ‌ها

پیشنهاد ویژگی‌های جدید

توسعه کد

بهبود مستندات

📞 ارتباط با ما
برای گزارش مشکلات، پیشنهادات یا سوالات:

GitHub Issues

Email: security-lab@example.com

Telegram Channel: @sql_injection_lab

یادداشت پایانی: امنیت یک سفر است، نه مقصد. همیشه در حال یادگیری باشید و مسئولیت‌پذیر باشید.

ساخته شده با ❤️ برای جامعه امنیت سایبری ایران

© 2024 آزمایشگاه تزریق SQL - کلیه حقوق محفوظ است.

text

این راهنمای فارسی کامل شامل همه بخش‌های مورد نیاز شماست. می‌توانید آن را در فایلی به نام `راهنمای-کامل-فارسی.md` ذخیره کنید.
