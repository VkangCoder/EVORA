# EVORA — Event Ticketing & Management Platform

Nền tảng bán vé và quản lý sự kiện. Backend FastAPI (Python async), frontend React 19 + TypeScript + Tailwind v4, dữ liệu trên PostgreSQL 16 và Redis 7.

- **Repository:** https://github.com/VkangCoder/EVORA
- **Quy ước cấu trúc & đặt tên frontend:** [docs/frontend-conventions.md](docs/frontend-conventions.md)
- **Nhánh gốc để tạo nhánh mới:** `main` · **Nhánh nhận Pull Request:** `develop`

---

## Mục lục

1. [Công nghệ sử dụng](#1-công-nghệ-sử-dụng)
2. [Yêu cầu môi trường](#2-yêu-cầu-môi-trường)
3. [Cấu trúc thư mục](#3-cấu-trúc-thư-mục)
4. [Cài đặt lần đầu](#4-cài-đặt-lần-đầu)
5. [Chạy dự án hằng ngày](#5-chạy-dự-án-hằng-ngày)
6. [Biến môi trường](#6-biến-môi-trường)
7. [Bảng lệnh đầy đủ](#7-bảng-lệnh-đầy-đủ)
8. [Kiểm tra bắt buộc trước khi push](#8-kiểm-tra-bắt-buộc-trước-khi-push)
9. [Quy trình Git](#9-quy-trình-git)
10. [Quy ước code](#10-quy-ước-code)
11. [Trạng thái dự án](#11-trạng-thái-dự-án)
12. [Xử lý sự cố thường gặp](#12-xử-lý-sự-cố-thường-gặp)

---

## 1. Công nghệ sử dụng

### Backend — `backend/`

| Thành phần                   | Gói                 | Phiên bản |
| ---------------------------- | ------------------- | --------- |
| Web framework                | `fastapi`           | 0.168.5   |
| ASGI server                  | `uvicorn[standard]` | 0.58.0    |
| Cấu hình                     | `pydantic-settings` | 2.16.4    |
| ORM (async)                  | `SQLAlchemy`        | 2.1.10    |
| Driver PostgreSQL            | `asyncpg`           | 0.32.0    |
| Cầu nối async cho SQLAlchemy | `greenlet`          | 3.5.6     |
| Migration                    | `alembic`           | 1.20.1    |
| Redis client                 | `redis`             | 8.2.1     |
| Test                         | `pytest`            | 9.2.0     |
| Lint + Format                | `ruff`              | 0.17.8    |

### Frontend — `frontend/`

| Thành phần        | Gói                                                                      | Phiên bản        |
| ----------------- | ------------------------------------------------------------------------ | ---------------- |
| UI library        | `react`, `react-dom`                                                     | 19.3.1           |
| Build tool        | `vite`                                                                   | 8.4.5            |
| Ngôn ngữ          | `typescript`                                                             | 6.0.3            |
| CSS               | `tailwindcss`, `@tailwindcss/vite`                                       | 4.3.5            |
| Component library | `shadcn` (style `radix-nova`)                                            | 4.24.1           |
| Primitives        | `radix-ui`                                                               | 1.10.1           |
| Icon              | `lucide-react`                                                           | 1.96.0           |
| Server state      | `@tanstack/react-query`                                                  | 5.108.11         |
| HTTP client       | `axios`                                                                  | 1.23.0           |
| Routing           | `react-router`                                                           | 8.5.5            |
| Variant class     | `class-variance-authority`                                               | 0.7.1            |
| Gộp class         | `cn` (gồm clsx + tailwind-merge)                                         | 0.5.2            |
| Animation         | `tw-animate-css`                                                         | 1.5.0            |
| Font              | `@fontsource/be-vietnam-pro`, `@fontsource-variable/bricolage-grotesque` | 6.0.1            |
| Lint              | `eslint` + `typescript-eslint`                                           | 10.17.0 / 8.76.0 |
| Format            | `prettier`                                                               | 3.10.3           |
| Format            | `prettier`                                                               | 3.10.3           |

### Hạ tầng — `docker-compose.yml`

| Service | Image         | Cổng   | Thông tin đăng nhập                      |
| ------- | ------------- | ------ | ---------------------------------------- |
| `db`    | `postgres:16` | `5432` | user `evora` / pass `evora` / db `evora` |
| `redis` | `redis:7`     | `6379` | không mật khẩu                           |

Dữ liệu PostgreSQL lưu ở Docker volume `pgdata`, không mất khi `docker compose down`.

---

## 2. Yêu cầu môi trường

| Công cụ        | Phiên bản                                               | Cách kiểm tra      |
| -------------- | ------------------------------------------------------- | ------------------ |
| Python         | >= 3.14                                                 | `python --version` |
| Node.js        | >= 22.13.0 (khuyến nghị 26.15.1, xem `frontend/.nvmrc`) | `node --version`   |
| npm            | >= 10.9.0 (dự án ghim `npm@11.21.3`)                    | `npm --version`    |
| Docker Desktop | bản mới, đang chạy                                      | `docker --version` |
| Git            | bản mới                                                 | `git --version`    |

Dùng `nvm` thì chạy `nvm use` trong `frontend/` để tự lấy đúng phiên bản Node theo `frontend/.nvmrc`.

---

## 3. Cấu trúc thư mục

```
EVORA/
├── .editorconfig                       Quy ước encoding, xuống dòng, thụt lề cho mọi editor
├── .gitignore                          Loại trừ .venv, node_modules, dist, .env
├── docker-compose.yml                  Định nghĩa service db (Postgres) + redis
├── README.md                           Tài liệu này
│
├── docs/
│   └── frontend-conventions.md         Quy ước cấu trúc & đặt tên frontend
│
├── .vscode/
│   ├── extensions.json                 Danh sách extension gợi ý cho cả team
│   └── settings.json                   Format on save, Ruff cho Python, Prettier cho FE
│
├── backend/
│   ├── .env                            Biến môi trường thật (KHÔNG commit)
│   ├── .env.example                    File mẫu kèm hướng dẫn (có commit)
│   ├── .venv/                          Virtualenv Python (KHÔNG commit)
│   ├── pyproject.toml                  Cấu hình Ruff
│   ├── requirements.txt                Dependency Python, chia nhóm, khai báo tay
│   └── app/
│       ├── main.py                     Khởi tạo FastAPI, endpoint / và /health
│       ├── db.py                       Async engine, session factory, Redis client
│       ├── core/
│       │   └── config.py               Lớp Settings đọc từ .env (pydantic-settings)
│       ├── api/                        [TRỐNG] Router theo từng domain nghiệp vụ
│       ├── models/                     [TRỐNG] SQLAlchemy models (bảng database)
│       ├── schemas/                    [TRỐNG] Pydantic schemas (request/response)
│       ├── services/                   [TRỐNG] Business logic
│       └── workers/                    [TRỐNG] Tác vụ nền, job bất đồng bộ
│
└── frontend/
    ├── .env                            Biến môi trường thật (KHÔNG commit) — hiện rỗng
    ├── .env.example                    File mẫu (có commit) — hiện rỗng
    ├── .nvmrc                          Phiên bản Node: 26.15.1
    ├── .prettierrc                     Cấu hình Prettier (nháy đơn, dấu ; , 100 cột)
    ├── .prettierignore                 Bỏ qua node_modules, dist, package-lock.json
    ├── .gitignore                      Bổ sung cho .gitignore gốc
    ├── components.json                 Cấu hình shadcn (style, alias, icon library)
    ├── eslint.config.js                Cấu hình ESLint (flat config)
    ├── index.html                      HTML gốc, nơi khai báo favicon và <title>
    ├── package.json                    Script npm và dependency
    ├── package-lock.json               Khoá phiên bản — PHẢI commit
    ├── tsconfig.json                   Tsconfig gốc, trỏ tới 2 file dưới
    ├── tsconfig.app.json               Tsconfig cho src/ (alias @/* -> ./src/*)
    ├── tsconfig.node.json              Tsconfig cho vite.config.ts
    ├── vite.config.ts                  Plugin React + Tailwind, port 3000, alias @
    ├── dist/                           Kết quả build (KHÔNG commit)
    ├── node_modules/                   Dependency (KHÔNG commit)
    │
    ├── public/                         Tài nguyên tĩnh, map thẳng vào URL gốc "/"
    │   ├── favicon.svg                 -> truy cập bằng /favicon.svg
    │   ├── favicon.ico
    │   ├── favicon-96x96.png
    │   ├── apple-touch-icon.png
    │   ├── web-app-manifest-192x192.png
    │   ├── web-app-manifest-512x512.png
    │   ├── site.webmanifest            Manifest PWA
    │   └── icons.svg                   Sprite icon của template Vite cũ
    │
    └── src/
        ├── main.tsx                    Điểm vào React, mount vào #root
        ├── App.tsx                     Component gốc
        ├── index.css                   Tailwind v4: @theme, biến màu, light/dark
        ├── App.css                     CSS còn sót của template Vite
        ├── assets/                     Ảnh/SVG được import vào code (qua bundler)
        │   ├── evora-2-sunrise-icon.svg
        │   ├── evora-2-sunrise-lockup.svg
        │   ├── evora-2-sunrise-lockup-reversed.svg
        │   ├── hero.png
        │   ├── react.svg
        │   └── vite.svg
        ├── components/
        │   └── ui/                     Component shadcn — sinh bằng CLI, hạn chế sửa tay
        │       ├── badge.tsx
        │       ├── button.tsx
        │       ├── card.tsx
        │       ├── dialog.tsx
        │       ├── input.tsx
        │       └── table.tsx
        ├── lib/
        │   └── utils.ts                Export hàm cn() để gộp class Tailwind
        └── public/                     [CẦN XOÁ] Bản sao thừa của favicon — xem mục 11
```

### Phân biệt `frontend/public/` và `frontend/src/assets/`

Đây là chỗ dễ nhầm nhất:

|                  | `frontend/public/`                           | `frontend/src/assets/`                 |
| ---------------- | -------------------------------------------- | -------------------------------------- |
| Cách dùng        | Ghi đường dẫn trong HTML/CSS: `/favicon.svg` | `import logo from '@/assets/logo.svg'` |
| Vite xử lý       | Copy nguyên xi ra gốc `dist/`, giữ tên       | Đóng gói, đổi tên kèm hash             |
| Có cache-busting | Không                                        | Có                                     |
| Dùng khi nào     | favicon, `robots.txt`, `site.webmanifest`    | ảnh, icon dùng trong component         |

Đường dẫn tới `public/` **bắt buộc có dấu `/` ở đầu**. Viết `href="public/favicon.svg"` (thiếu `/`) sẽ khiến Vite hiểu nhầm thành file nguồn và đóng gói thêm một bản trùng vào `dist/assets/`.

---

## 4. Cài đặt lần đầu

### Bước 1 — Clone repository

```bash
git clone https://github.com/VkangCoder/EVORA.git
cd EVORA
git checkout main
```

> Mọi nhánh làm việc đều tạo từ `main`, nên sau khi clone hãy đứng ở `main`. Xem [mục 9](#9-quy-trình-git).

### Bước 2 — Bật hạ tầng Docker

Chạy tại **thư mục gốc** (nơi có `docker-compose.yml`):

```bash
docker compose up -d
```

Kiểm tra 2 container đã chạy:

```bash
docker compose ps
```

Cả `db` và `redis` phải ở trạng thái `running`. Nếu báo cổng 5432 hoặc 6379 đang bận, xem [mục 12](#12-xử-lý-sự-cố-thường-gặp).

### Bước 3 — Backend

```bash
cd backend

# Tạo virtualenv
python -m venv .venv

# Kích hoạt
.\.venv\Scripts\Activate.ps1        # Windows PowerShell
source .venv/Scripts/activate       # Windows Git Bash
source .venv/bin/activate           # macOS / Linux

# Cài dependency
pip install -r requirements.txt
```

Tạo file `backend/.env` bằng cách copy từ mẫu:

```bash
Copy-Item .env.example .env         # Windows PowerShell
cp .env.example .env                # macOS / Linux / Git Bash
```

Mở `backend/.env` và thay placeholder bằng giá trị thật (khớp với `docker-compose.yml`):

```dotenv
DATABASE_URL=postgresql+asyncpg://evora:evora@localhost:5432/evora
REDIS_URL=redis://localhost:6379/0
```

> **Bắt buộc có file này.** `backend/app/core/config.py` khởi tạo `Settings()` ngay lúc import, `database_url` và `redis_url` là trường bắt buộc — thiếu sẽ ném `ValidationError` và server không khởi động được.

### Bước 4 — Frontend

```bash
cd frontend
nvm use                             # nếu có nvm, để khớp .nvmrc
npm install
```

Chưa cần tạo `frontend/.env` vì hiện chưa có biến nào được dùng.

### Bước 5 — Xác nhận cài đặt thành công

```bash
# Tại backend/ (venv đang bật)
uvicorn app.main:app --reload --port 8000
```

Mở http://localhost:8000/health — phải trả về:

```json
{ "db": "ok", "redis": "ok" }
```

Nếu thấy `"db": "error"` hoặc `"redis": "error"` thì Docker chưa chạy hoặc `DATABASE_URL`/`REDIS_URL` sai.

```bash
# Tại frontend/, mở terminal thứ hai
npm run dev
```

Mở http://localhost:3000 — thấy nút "Demo" là xong.

---

## 5. Chạy dự án hằng ngày

Cần **3 terminal**:

| Terminal | Thư mục      | Lệnh                                        | Địa chỉ               |
| -------- | ------------ | ------------------------------------------- | --------------------- |
| 1        | gốc `EVORA/` | `docker compose up -d` (chạy 1 lần, nền)    | —                     |
| 2        | `backend/`   | `uvicorn app.main:app --reload --port 8000` | http://localhost:8000 |
| 3        | `frontend/`  | `npm run dev`                               | http://localhost:3000 |

Các địa chỉ hữu ích:

- API docs (Swagger UI): http://localhost:8000/docs
- API docs (ReDoc): http://localhost:8000/redoc
- Health check: http://localhost:8000/health

**Lưu ý:** `uvicorn app.main:app` phải chạy khi đang đứng tại `backend/`, vì đường dẫn module là `app.main`. Chạy từ thư mục gốc sẽ báo `ModuleNotFoundError: No module named 'app'`.

---

## 6. Biến môi trường

### `backend/.env`

| Biến           | Bắt buộc | Giá trị cho môi trường dev                              |
| -------------- | -------- | ------------------------------------------------------- |
| `DATABASE_URL` | Có       | `postgresql+asyncpg://evora:evora@localhost:5432/evora` |
| `REDIS_URL`    | Có       | `redis://localhost:6379/0`                              |

Tiền tố phải là `postgresql+asyncpg://` (không phải `postgresql://` hay `psycopg2`), vì `backend/app/db.py` dùng `create_async_engine`.

### `frontend/.env`

Hiện rỗng. Khi frontend bắt đầu gọi API, biến **bắt buộc có tiền tố `VITE_`** mới được Vite expose ra client:

```dotenv
VITE_API_BASE_URL=http://localhost:8000
```

Dùng trong code: `import.meta.env.VITE_API_BASE_URL`.

> Biến không có tiền tố `VITE_` sẽ bị Vite bỏ qua — đây là cơ chế bảo vệ, tránh lộ secret ra bundle gửi tới trình duyệt.

### Nguyên tắc chung

- `.env` **không bao giờ** được commit, cũng không sửa hộ người khác — xem [quy định đầy đủ ở mục 9](#tuyệt-đối-không-đụng-vào-file-env). Đã được chặn ở `.gitignore` dòng 18–20.
- Thêm biến mới thì **phải** cập nhật `.env.example` tương ứng, chỉ ghi giá trị mẫu/placeholder, tuyệt đối không ghi mật khẩu hay API key thật.
- `.env.example` **có** commit, để đồng đội biết cần khai báo những gì.

---

## 7. Bảng lệnh đầy đủ

### Docker — chạy tại thư mục gốc `EVORA/`

| Lệnh                                            | Tác dụng                                             |
| ----------------------------------------------- | ---------------------------------------------------- |
| `docker compose up -d`                          | Bật PostgreSQL + Redis ở chế độ nền                  |
| `docker compose ps`                             | Xem trạng thái container                             |
| `docker compose logs -f db`                     | Theo dõi log PostgreSQL                              |
| `docker compose logs -f redis`                  | Theo dõi log Redis                                   |
| `docker compose stop`                           | Dừng container, giữ nguyên container và dữ liệu      |
| `docker compose down`                           | Xoá container, **giữ** dữ liệu trong volume `pgdata` |
| `docker compose down -v`                        | Xoá container **và xoá sạch dữ liệu** — cân nhắc kỹ  |
| `docker compose exec db psql -U evora -d evora` | Mở psql trong container                              |
| `docker compose exec redis redis-cli`           | Mở redis-cli trong container                         |

### Backend — chạy tại `backend/`, venv đang bật

| Lệnh                                        | Tác dụng                                   |
| ------------------------------------------- | ------------------------------------------ |
| `uvicorn app.main:app --reload --port 8000` | Dev server, tự reload khi sửa code         |
| `ruff check .`                              | Lint                                       |
| `ruff check --fix .`                        | Lint và tự sửa những lỗi sửa được          |
| `ruff format .`                             | Format code                                |
| `ruff format --check .`                     | Kiểm tra format, không sửa — dùng trong CI |
| `pytest`                                    | Chạy test                                  |
| `pytest -v`                                 | Chạy test, in chi tiết từng case           |
| `pip install -r requirements.txt`           | Cài lại dependency                         |

Alembic (**chưa khởi tạo**, xem [mục 11](#11-trạng-thái-dự-án)):

| Lệnh                                         | Tác dụng                                                    |
| -------------------------------------------- | ----------------------------------------------------------- |
| `alembic init -t async migrations`           | Khởi tạo migration — chỉ chạy một lần duy nhất cho cả dự án |
| `alembic revision --autogenerate -m "mô tả"` | Sinh file migration từ thay đổi của models                  |
| `alembic upgrade head`                       | Áp dụng toàn bộ migration còn thiếu                         |
| `alembic downgrade -1`                       | Lùi lại 1 bước                                              |
| `alembic current`                            | Xem đang ở revision nào                                     |

### Frontend — chạy tại `frontend/`

| Lệnh                          | Tác dụng                                              |
| ----------------------------- | ----------------------------------------------------- |
| `npm install`                 | Cài dependency theo `package-lock.json`               |
| `npm ci`                      | Cài sạch, đúng lock — dùng trong CI                   |
| `npm run dev`                 | Dev server tại cổng 3000, có HMR                      |
| `npm run build`               | Type-check (`tsc -b`) rồi build production ra `dist/` |
| `npm run preview`             | Chạy thử bản build trong `dist/`                      |
| `npm run lint`                | ESLint                                                |
| `npx prettier --check .`      | Kiểm tra format                                       |
| `npx prettier --write .`      | Format lại toàn bộ                                    |
| `npx shadcn@latest add <tên>` | Thêm component shadcn vào `src/components/ui/`        |

---

## 8. Kiểm tra bắt buộc trước khi push

**Không push code chưa qua đủ các bước dưới đây.** CI hay reviewer phát hiện lỗi mà lẽ ra lệnh ở máy bắt được là lãng phí thời gian cả team.

### Checklist

Chạy lần lượt, **mọi lệnh phải pass** mới được push.

#### Backend — tại `backend/`, venv đang bật

```bash
ruff format --check .      # 1. Định dạng đúng chuẩn
ruff check .               # 2. Không còn lỗi lint
pytest                     # 3. Toàn bộ test pass
```

#### Frontend — tại `frontend/`

```bash
npx prettier --check .     # 4. Định dạng đúng chuẩn
npm run lint               # 5. Không còn lỗi ESLint
npm run build              # 6. Type-check + build thành công
```

> **Bước 6 là quan trọng nhất.** `npm run dev` **không** kiểm tra kiểu dữ liệu — Vite chỉ gỡ bỏ phần type để chạy cho nhanh. Chỉ `npm run build` mới chạy `tsc -b`. Nghĩa là code có lỗi TypeScript vẫn chạy ngon lành ở máy bạn nhưng sẽ làm **hỏng build trên CI**. Luôn chạy `npm run build` trước khi push.

#### Kiểm tra thủ công

- [ ] `git status` không còn file rác, file tạm, file cá nhân
- [ ] `git diff --cached` đọc lại một lượt trước khi commit
- [ ] **Không có `backend/.env` hay `frontend/.env` trong diff** — kiểm tra bằng:
      `git diff --cached --name-only | grep -E "\.env$"` (không ra gì là an toàn)
- [ ] Không có secret, token, mật khẩu nào khác trong diff
- [ ] Không còn `console.log`, `print()`, code debug bỏ quên
- [ ] Thêm biến môi trường mới thì đã cập nhật `.env.example` tương ứng
- [ ] Thêm dependency mới thì `requirements.txt` hoặc `package.json` + `package-lock.json` đã được commit cùng

### Chạy gọn trong một lệnh

Windows PowerShell, đứng tại thư mục gốc:

```powershell
cd backend; .\.venv\Scripts\python.exe -m ruff format --check .; if ($?) { .\.venv\Scripts\python.exe -m ruff check . }; cd ..\frontend; if ($?) { npx prettier --check . }; if ($?) { npm run lint }; if ($?) { npm run build }; cd ..
```

Git Bash / macOS / Linux:

```bash
(cd backend && ruff format --check . && ruff check .) \
  && (cd frontend && npx prettier --check . && npm run lint && npm run build) \
  && echo "TẤT CẢ ĐỀU PASS — sẵn sàng push"
```

> **Lưu ý về `pytest`:** hiện dự án **chưa có test nào**, và pytest trả về **exit code 5** khi không thu được test nào — nên nó bị lược khỏi hai chuỗi lệnh trên, nếu không chuỗi `&&` sẽ dừng ngay tại đó. Khi đã có test đầu tiên, thêm `pytest` trở lại nhóm backend. Muốn đưa vào ngay từ giờ thì thêm cấu hình sau vào `backend/pyproject.toml`:
>
> ```toml
> [tool.pytest.ini_options]
> testpaths = ["tests"]
> addopts = "--strict-markers"
> ```

### Nếu có lệnh fail

| Lệnh fail                | Cách xử lý                                                          |
| ------------------------ | ------------------------------------------------------------------- |
| `ruff format --check .`  | Chạy `ruff format .` rồi commit lại                                 |
| `ruff check .`           | Chạy `ruff check --fix .`, phần còn lại sửa tay                     |
| `npx prettier --check .` | Chạy `npx prettier --write .` rồi commit lại                        |
| `npm run lint`           | Đọc kỹ lỗi, sửa tay. Không dùng `eslint-disable` nếu chưa hỏi team  |
| `npm run build`          | Thường là lỗi TypeScript — đọc tên file và số dòng trong log để sửa |

---

## 9. Quy trình Git

### Mô hình nhánh

Dự án dùng **3 tầng nhánh**:

| Ký hiệu | Nhánh                         | Vai trò                                                             | Ai được push                       |
| ------- | ----------------------------- | ------------------------------------------------------------------- | ---------------------------------- |
| **A**   | `main`                        | Code ổn định, đã phát hành. **Là điểm xuất phát của mọi nhánh mới** | Chỉ leader, qua merge từ `develop` |
| **B**   | `develop`                     | Nhánh tích hợp, nơi gom code của cả team để review                  | Chỉ qua Pull Request               |
| **C**   | `feature/*`, `fix/*`, `bug/*` | Nhánh làm việc cá nhân                                              | Dev tự push                        |

> **Điểm quan trọng, dễ làm sai:** nhánh C luôn được tạo **từ `main` (A)**, nhưng Pull Request lại nhắm vào **`develop` (B)**. Không tạo nhánh mới từ `develop`.

### Luồng code đi từ đâu tới đâu

```
         tạo nhánh mới                PR + leader duyệt           leader merge
main (A) ──────────────► C ──────────────────────────► develop (B) ──────────► main (A)
   ▲                  feature/fix/bug                                              │
   └──────────────────────────────────────────────────────────────────────────────┘
```

Tóm tắt 4 chặng:

1. **A → C** — dev tạo nhánh mới từ `main`
2. **C → C (remote)** — dev chạy build không lỗi rồi push nhánh C lên GitHub
3. **C → B** — dev mở Pull Request vào `develop`; không conflict, không lỗi thì **leader duyệt và merge**
4. **B → A** — **leader** merge `develop` vào `main`

Chặng 3 và 4 là việc của leader. Dev **không** tự merge, **không** push thẳng vào `main` hay `develop`.

### Đặt tên nhánh

```
feature/<mô-tả-ngắn>      Tính năng mới              feature/ticket-booking
fix/<mô-tả-ngắn>          Sửa lỗi                    fix/payment-timeout
bug/<mô-tả-ngắn>          Xử lý bug được báo         bug/duplicate-order
```

Dùng chữ thường, nối bằng dấu gạch ngang, không dấu tiếng Việt, không khoảng trắng.

### Quy trình đầy đủ cho dev

```bash
# ===== BƯỚC 1: Tạo nhánh C từ main (A) =====
git checkout main
git pull origin main
git checkout -b feature/ticket-booking

# ===== BƯỚC 2: Code =====
# ... viết code ...

# ===== BƯỚC 3: CHẠY KIỂM TRA Ở MỤC 8 — BẮT BUỘC =====
# Backend (tại backend/, venv đang bật):
#   ruff format --check .
#   ruff check .
# Frontend (tại frontend/):
#   npx prettier --check .
#   npm run lint
#   npm run build        <-- build KHÔNG LỖI mới được đi tiếp
#
# Còn lỗi thì quay lại bước 2. Tuyệt đối không push khi build đang fail.

# ===== BƯỚC 4: Xem lại thay đổi =====
git status
git diff

# ===== BƯỚC 5: Thêm file có chọn lọc =====
git add backend/app/api/tickets.py backend/app/schemas/ticket.py
#    Tránh "git add ." mù quáng.
#    TUYỆT ĐỐI KHÔNG thêm backend/.env và frontend/.env

# ===== BƯỚC 6: Kiểm tra lần cuối những gì sắp commit =====
git diff --cached
#    Nhìn kỹ: có file .env nào lọt vào không? có secret nào không?

# ===== BƯỚC 7: Commit =====
git commit -m "feat(ticket): thêm API đặt vé"

# ===== BƯỚC 8: Đồng bộ để PR không bị conflict =====
git fetch origin
git merge origin/develop
#    Nhánh C tạo từ main, nên code trên develop có thể mới hơn.
#    Merge develop vào C ngay tại máy để tự xử lý conflict trước,
#    thay vì để conflict lòi ra lúc mở PR.
#    Nếu có conflict: sửa file, git add <file>, git commit
#    Sau khi merge PHẢI CHẠY LẠI TOÀN BỘ KIỂM TRA Ở BƯỚC 3

# ===== BƯỚC 9: Push nhánh C =====
git push -u origin feature/ticket-booking

# ===== BƯỚC 10: Mở Pull Request =====
#    Trên GitHub: base = develop, compare = feature/ticket-booking
#    KHÔNG nhắm PR vào main.
#    Chờ leader review và merge. Dev không tự bấm Merge.
```

### Việc của leader

```bash
# Sau khi đã merge các PR từ nhánh C vào develop và develop ổn định:
git checkout main
git pull origin main
git merge origin/develop
git push origin main
```

Trước khi merge `develop` vào `main`, chạy lại toàn bộ kiểm tra ở [mục 8](#8-kiểm-tra-bắt-buộc-trước-khi-push) trên `develop`.

### Quy ước commit message

Theo chuẩn **Conventional Commits**:

```
<type>(<scope>): <mô tả ngắn, không viết hoa đầu, không dấu chấm cuối>
```

| Type       | Dùng khi                              |
| ---------- | ------------------------------------- |
| `feat`     | Thêm tính năng mới                    |
| `fix`      | Sửa lỗi                               |
| `refactor` | Đổi cấu trúc code, không đổi hành vi  |
| `perf`     | Cải thiện hiệu năng                   |
| `style`    | Format, khoảng trắng, không đổi logic |
| `test`     | Thêm hoặc sửa test                    |
| `docs`     | Tài liệu                              |
| `chore`    | Cấu hình, dependency, việc lặt vặt    |
| `build`    | Hệ thống build, CI                    |

`scope` là vùng ảnh hưởng, nên dùng cho dự án có cả BE lẫn FE: `backend`, `frontend`, `ticket`, `event`, `auth`, `db`, `docker`...

Ví dụ tốt:

```
feat(ticket): thêm API đặt vé theo suất chiếu
fix(auth): sửa lỗi token hết hạn không refresh
refactor(db): tách session factory khỏi db.py
chore(deps): nâng fastapi lên 0.168.5
docs(readme): bổ sung hướng dẫn chạy docker
```

Ví dụ cần tránh:

```
update                      Không nói lên điều gì
fix bug                     Bug nào?
sửa code                    Thiếu type, thiếu scope
feat: Thêm API đặt vé.      Viết hoa đầu, có dấu chấm cuối
```

Commit thân bài (phần sau dòng trống) dùng khi cần giải thích **tại sao** chứ không phải **cái gì** — phần "cái gì" đã nằm trong diff.

### Tuyệt đối không đụng vào file `.env`

Có **2 file `.env`** trong dự án, **cả hai đều không được commit, không được sửa hộ người khác, không được đưa vào PR**:

| File            | Ghi chú                               |
| --------------- | ------------------------------------- |
| `backend/.env`  | Chứa `DATABASE_URL`, `REDIS_URL`      |
| `frontend/.env` | Hiện rỗng, sau này chứa biến `VITE_*` |

Lý do: mỗi người có cấu hình máy khác nhau (cổng, mật khẩu, đường dẫn), và file này sẽ chứa mật khẩu/API key thật khi lên staging hay production. Một lần commit nhầm là secret nằm vĩnh viễn trong lịch sử Git, xoá đi vẫn còn.

Hai file này **đã được `.gitignore` chặn** (dòng 18–20 của `.gitignore` gốc), nên bình thường Git sẽ không thấy chúng. Nhưng phải tự giữ các nguyên tắc sau:

- **Không** dùng `git add -f .env` hay `git add --force` với bất kỳ file `.env` nào
- **Không** sửa `.gitignore` để bỏ chặn `.env`
- **Không** copy nội dung `.env` vào file khác rồi commit (ví dụ `env.txt`, `config.local.js`, hay dán vào README)
- **Không** sửa `.env` trên máy đồng đội hoặc yêu cầu họ gửi file `.env` qua chat
- Cần thêm biến mới thì sửa **`.env.example`** — đó mới là file được commit, và **chỉ ghi placeholder**, không ghi giá trị thật

Kiểm tra nhanh trước khi commit:

```bash
git diff --cached --name-only | grep -E "\.env$" && echo "DỪNG LẠI! Có file .env trong commit" || echo "An toàn"
```

Nếu lỡ `git add` nhầm, gỡ ra khỏi staging (file trên đĩa vẫn nguyên):

```bash
git restore --staged backend/.env
```

Nếu đã **lỡ commit** mà **chưa push**, báo leader ngay — cần gỡ khỏi lịch sử, không phải chỉ xoá file ở commit sau.

### Nguyên tắc chung

- **Mỗi commit là một thay đổi logic trọn vẹn.** Đừng gộp sửa lỗi + đổi format + thêm tính năng vào một commit.
- **Không bao giờ** `git push --force` lên `main` hay `develop`. Trên nhánh C của mình thì dùng `git push --force-with-lease` (an toàn hơn `--force` vì sẽ từ chối nếu có người khác vừa push).
- **Không commit** `.env`, `.venv/`, `node_modules/`, `dist/`, file IDE cá nhân.
- **Phải commit** `package-lock.json` — nó đảm bảo cả team cài đúng cùng phiên bản dependency.
- Merge hay rebase xong **luôn chạy lại** checklist mục 8, vì code của người khác vừa được trộn vào.
- Nhánh C đã merge xong thì xoá đi cho gọn: `git push origin --delete feature/ticket-booking`

### Pull Request

PR luôn có **base = `develop`**, **compare = nhánh C của bạn**.

Mô tả PR nên có:

1. **Làm gì** — tóm tắt thay đổi
2. **Tại sao** — vấn đề đang giải quyết, link issue nếu có
3. **Kiểm thử thế nào** — đã chạy lệnh gì, kết quả `npm run build` ra sao
4. **Ảnh chụp màn hình** — nếu có thay đổi giao diện

Trước khi bấm "Ready for review":

- [ ] GitHub báo **"Able to merge"** — không có conflict
- [ ] `npm run build` chạy không lỗi ở commit cuối cùng
- [ ] Đã tự đọc lại toàn bộ diff của chính mình trên tab "Files changed"
- [ ] Trong "Files changed" **không có** `backend/.env` hay `frontend/.env`

---

## 10. Quy ước code

### Áp dụng cho mọi file — `.editorconfig`

- Encoding UTF-8, xuống dòng **LF**, luôn có dòng trống cuối file
- Thụt lề bằng space: **4 space** cho `.py`, **2 space** cho phần còn lại
- Tự xoá khoảng trắng thừa cuối dòng (trừ `.md`)

### Python — `backend/pyproject.toml`

- Ruff lo cả lint lẫn format
- Độ dài dòng tối đa **88** ký tự
- Chuỗi dùng **nháy kép**
- Rule bật: `E4`, `E7`, `E9` (pycodestyle), `F` (pyflakes), `I` (isort — tự sắp xếp import)

Quy tắc đặt code theo lớp:

| Thư mục                 | Chứa gì                                   | Không chứa gì                     |
| ----------------------- | ----------------------------------------- | --------------------------------- |
| `backend/app/api/`      | Router, khai báo endpoint, validate input | Business logic, truy vấn SQL      |
| `backend/app/schemas/`  | Pydantic model cho request/response       | Logic nghiệp vụ                   |
| `backend/app/models/`   | SQLAlchemy model, định nghĩa bảng         | Logic nghiệp vụ                   |
| `backend/app/services/` | Business logic, điều phối truy vấn        | Đối tượng HTTP (Request/Response) |
| `backend/app/workers/`  | Job chạy nền, tác vụ định kỳ              | —                                 |
| `backend/app/core/`     | Cấu hình, bảo mật, tiện ích dùng chung    | Logic theo domain                 |

Endpoint **không** gọi thẳng database. Luồng đúng: `api/` → `services/` → `models/`.

### TypeScript / React — `frontend/.prettierrc`, `frontend/eslint.config.js`

- Prettier: nháy đơn cho TS, nháy kép cho JSX, có dấu `;`, `trailingComma: all`, **100 cột**
- `eslint-config-prettier` đặt cuối chuỗi config nên ESLint không tranh chấp format với Prettier
- React Compiler đang bật qua Babel plugin trong `frontend/vite.config.ts` — dev/build chậm hơn chút nhưng tự tối ưu re-render

Import dùng alias `@/` thay vì đường dẫn tương đối dài:

```ts
import { Button } from "@/components/ui/button"; // Nên
import { Button } from "../../components/ui/button"; // Tránh
```

Alias `@` được khai báo ở hai nơi và **phải khớp nhau**: `resolve.alias` trong `frontend/vite.config.ts` (cho lúc chạy) và `compilerOptions.paths` trong `frontend/tsconfig.app.json` (cho type-check).

### Tailwind CSS v4

- Toàn bộ design token khai báo trong `frontend/src/index.css` ở block `@theme inline`
- Màu dùng hệ **oklch**, có sẵn bộ light (`:root`) và dark (`.dark`)
- **Không** hardcode màu trong component. Dùng token ngữ nghĩa: `bg-background`, `text-foreground`, `border-border`, `bg-primary`...
- Gộp class bằng `cn()` từ `@/lib/utils` — hàm này xử lý được class Tailwind xung đột (`cn('px-2','px-4')` trả về `px-4`)

### Cấu trúc thư mục và đặt tên frontend

Quy định đầy đủ nằm ở tài liệu riêng: **[docs/frontend-conventions.md](docs/frontend-conventions.md)**. Tóm tắt những điểm bắt buộc:

| Quy ước                 | Giá trị                                                                |
| ----------------------- | ---------------------------------------------------------------------- |
| Kiến trúc               | Hybrid Atomic Design + Feature-based                                   |
| Tên thư mục và file     | ` PascalCase ` — khớp shadcn, tránh lỗi hoa/thường trên CI Linux         |
| Tên component           | `PascalCase`                                                           |
| Tên hook                | File `use-<tên>.ts`, hàm `use<Tên>`                                    |
| Entry point component   | `index.tsx` (Component Folder Pattern)                                 |
| Tầng atom               | Chính là `src/components/ui/` — **không** tạo thêm `components/atoms/` |
| Dùng chung >= 2 feature | `src/components/molecules/` hoặc `organisms/`                          |
| Chỉ 1 nghiệp vụ         | `src/features/<nghiệp-vụ>/`                                            |
| Import                  | Luôn dùng alias `@/`, type dùng `import type`                          |
| Gọi API                 | Qua hook của feature, **không** gọi `axios` trong component            |

### Component shadcn

- Sinh bằng CLI: `npx shadcn@latest add <tên>` — file ra `frontend/src/components/ui/`
- Đây là code của mình, được phép sửa, nhưng sửa tay sẽ mất khi chạy lại CLI để cập nhật
- Cấu hình nằm ở `frontend/components.json`: style `radix-nova`, base color `stone`, icon `lucide`

### VS Code

Mở project sẽ được gợi ý cài extension từ `.vscode/extensions.json`. `.vscode/settings.json` đã bật sẵn: format on save, tự sắp xếp import Python bằng Ruff, tự fix ESLint, và tắt cảnh báo "Unknown at rule" của Tailwind v4.

Dùng editor khác thì tự cấu hình tương đương, nếu không diff sẽ đầy nhiễu vì khác định dạng.

---

## 11. Trạng thái dự án

### Đã hoàn thành

- Khung thư mục backend phân lớp đầy đủ
- `backend/app/core/config.py` — lớp Settings đọc `.env`
- `backend/app/core/database.py` — async engine, `async_sessionmaker`, Redis client, dependency `get_session()`
- `backend/app/main.py` — endpoint `/health` kiểm tra thật kết nối DB và Redis
- `docker-compose.yml` — PostgreSQL 16 + Redis 7
- Frontend: Vite 8 + React 19 + TypeScript + Tailwind v4 + shadcn, 6 component UI, alias `@/`, bộ favicon, font Be Vietnam Pro và Bricolage Grotesque
- Toàn bộ cấu hình lint/format/editor cho cả hai phía

Kết quả kiểm tra tại thời điểm viết tài liệu:

| Lệnh                     | Kết quả                     |
| ------------------------ | --------------------------- |
| `ruff check .`           | Pass                        |
| `ruff format --check .`  | Pass — 3 file               |
| `npm run lint`           | Pass                        |
| `npm run build`          | Pass — 772ms                |
| `pytest`                 | Không có test (exit code 5) |
| `npx prettier --check .` | **Fail — 11 file**          |

### Chưa hoàn thành

- `backend/app/api/`, `models/`, `schemas/`, `services/`, `workers/` còn trống; `main.py` chưa gắn router nào
- Chưa có bảng nào trong database. `db.py` mới có engine/session, chưa có lớp `Base` kế thừa `DeclarativeBase`
- **Alembic chưa khởi tạo** — chưa có `backend/alembic.ini` và thư mục migration, dù `alembic` đã nằm trong `requirements.txt`
- Chưa có test nào, chưa có thư mục `backend/tests/`
- Chưa có `Dockerfile` cho backend/frontend — `docker-compose.yml` mới chỉ dựng hạ tầng
- Chưa có CI (GitHub Actions) để tự chạy checklist mục 8
- Chưa có `__init__.py` trong `backend/app/` và các thư mục con — hiện chạy được nhờ namespace package của Python 3, nhưng nên thêm trước khi bắt đầu import chéo giữa các module

### Việc cần dọn

| Việc                  | Vị trí                                                                                                                                            | Lý do                                                                                                                                                                             |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Xoá thư mục thừa      | `frontend/src/public/`                                                                                                                            | Chứa 7 file favicon trùng y hệt `frontend/public/` (đã đối chiếu md5). Vite chỉ đọc `publicDir` mặc định là `frontend/public`, nên thư mục này hoàn toàn vô dụng                  |
| Sửa đường dẫn favicon | `frontend/index.html`                                                                                                                             | 5 thẻ `<link>` đang ghi `href="public/..."` thiếu dấu `/` đầu, khiến Vite đóng gói thêm bản trùng vào `dist/assets/` (~36 KB thừa). Sửa thành `/favicon.svg`, `/favicon.ico`, ... |
| Đổi tên app           | `frontend/public/site.webmanifest`                                                                                                                | Vẫn là `"name": "MyWebSite"`, `"short_name": "MySite"`                                                                                                                            |
| Chạy Prettier         | 11 file                                                                                                                                           | `npx prettier --check .` đang fail, chủ yếu ở `src/components/ui/*.tsx` do shadcn CLI sinh ra theo style khác                                                                     |
| Thêm script `format`  | `frontend/package.json`                                                                                                                           | Đã cài Prettier nhưng chưa có `"format": "prettier --write ."` và `"format:check": "prettier --check ."`                                                                          |
| Sửa biến font         | `frontend/src/index.css`                                                                                                                          | `--font-sans` đang trỏ `'Inter Variable'` — font **không hề được cài**. Hai font đã cài (Be Vietnam Pro, Bricolage Grotesque) hiện không được dùng tới                            |
| Xoá file template     | `frontend/README.md`, `frontend/src/App.css`, `frontend/src/assets/{react,vite}.svg`, `frontend/src/assets/hero.png`, `frontend/public/icons.svg` | Còn sót từ template Vite, không liên quan dự án                                                                                                                                   |

---

## 12. Xử lý sự cố thường gặp

### `ModuleNotFoundError: No module named 'app'`

Đang chạy uvicorn từ sai thư mục. Phải `cd backend` trước.

### `ModuleNotFoundError: No module named 'fastapi'` (hoặc gói khác)

Chưa kích hoạt virtualenv, hoặc chưa cài dependency:

```bash
cd backend
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Kiểm tra venv đã bật chưa: dòng nhắc lệnh phải có tiền tố `(.venv)`.

### `ValidationError: 2 validation errors for Settings`

Thiếu `backend/.env` hoặc thiếu biến trong đó. Xem lại [mục 6](#6-biến-môi-trường).

### `/health` trả về `"db": "error"`

```bash
docker compose ps                 # container db có chạy không?
docker compose logs db            # log báo gì?
```

Kiểm tra `DATABASE_URL` trong `backend/.env` khớp với `POSTGRES_USER` / `POSTGRES_PASSWORD` / `POSTGRES_DB` trong `docker-compose.yml`.

### Cổng 5432 hoặc 6379 đang bị chiếm

Máy đã có PostgreSQL/Redis cài sẵn. Đổi cổng ngoài trong `docker-compose.yml`:

```yaml
ports: ["5433:5432"]
```

Rồi sửa `DATABASE_URL` trong `backend/.env` thành cổng `5433`.

### `Found another Vite dev process for this project`

Đã có dev server chạy sẵn ở cổng khác. Tắt tiến trình cũ, hoặc thêm cờ:

```bash
npm run dev -- --bypass-lock
```

### Hiện màn hình "Authorize Vite DevTools"

Tính năng xác thực của Vite DevTools, cấu hình tại key `devtools` trong `frontend/vite.config.ts`. Bấm vào magic-link mà Vite in ra terminal là xong. Muốn tắt hẳn thì thêm `clientAuth: false`, nhưng **không nên** vì file này được commit và sẽ tắt xác thực cho cả team.

### VS Code báo `Unknown at rule @apply` / `@theme`

Cảnh báo của trình kiểm tra CSS mặc định, không phải lỗi thật — Tailwind xử lý các at-rule này lúc build. Đã được tắt trong `.vscode/settings.json`. Cài extension `bradlc.vscode-tailwindcss` rồi _Developer: Reload Window_.

### `npm run dev` chạy ngon nhưng `npm run build` fail

Đúng như thiết kế. `npm run dev` không kiểm tra kiểu dữ liệu, chỉ `npm run build` mới chạy `tsc -b`. Đây chính là lý do [mục 8](#8-kiểm-tra-bắt-buộc-trước-khi-push) bắt buộc chạy `npm run build` trước khi push.

### Cần làm lại sạch môi trường backend

```bash
cd backend
deactivate                                  # nếu venv đang bật
Remove-Item -Recurse -Force .venv           # PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Cần làm lại sạch môi trường frontend

```bash
cd frontend
Remove-Item -Recurse -Force node_modules    # PowerShell
npm ci
```

Dùng `npm ci` thay vì `npm install` để cài đúng phiên bản trong `package-lock.json`.
