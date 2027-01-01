# Quy ước cấu trúc & đặt tên — Frontend

Tài liệu này quy định cách tổ chức thư mục, đặt tên file và phân tầng component cho `frontend/`. Áp dụng **Hybrid Atomic Design** kết hợp **Feature-based Architecture**.

Đọc [README.md](../README.md) trước để nắm cách cài đặt và chạy dự án.

---

## Mục lục

1. [Phân tích hiện trạng](#1-phân-tích-hiện-trạng)
2. [Nguyên tắc kiến trúc](#2-nguyên-tắc-kiến-trúc)
3. [Cấu trúc thư mục](#3-cấu-trúc-thư-mục)
4. [Quy ước đặt tên](#4-quy-ước-đặt-tên)
5. [Component Folder Pattern](#5-component-folder-pattern)
6. [Đặt component ở đâu — cây quyết định](#6-đặt-component-ở-đâu--cây-quyết-định)
7. [Quy ước theo thư viện](#7-quy-ước-theo-thư-viện)
8. [Import và alias](#8-import-và-alias)
9. [TypeScript](#9-typescript)
10. [Những việc không nên làm](#10-những-việc-không-nên-làm)
11. [Checklist khi thêm file mới](#11-checklist-khi-thêm-file-mới)
12. [Việc cần làm để áp dụng cấu trúc này](#12-việc-cần-làm-để-áp-dụng-cấu-trúc-này)

---

## 1. Phân tích hiện trạng

### Thư viện đã cài trong `frontend/package.json`

| Nhóm | Gói | Phiên bản | Vai trò trong kiến trúc |
|---|---|---|---|
| UI primitives | `radix-ui` | 1.10.1 | Nền của shadcn/ui |
| Component | `shadcn` | 4.24.1 | Sinh component vào `src/components/ui/` |
| Styling | `tailwindcss`, `@tailwindcss/vite` | 4.3.5 | Token trong `src/index.css` |
| Variant | `class-variance-authority` | 0.7.1 | Khai báo biến thể component |
| Gộp class | `cn` | 0.5.2 | Hàm `cn()` trong `src/lib/utils.ts` |
| Icon | `lucide-react` | 1.96.0 | Icon toàn dự án |
| **Server state** | `@tanstack/react-query` | 5.108.11 | Cache, fetch, invalidate dữ liệu từ API |
| **HTTP client** | `axios` | 1.23.0 | Gọi API backend |
| **Routing** | `react-router` | 8.5.5 | Điều hướng |
| Animation | `tw-animate-css` | 1.5.0 | Hiệu ứng |
| Font | `@fontsource/*` | 6.0.1 | Be Vietnam Pro, Bricolage Grotesque |

### Hiện trạng `frontend/src/`

```
src/
├── main.tsx              Mount React, chưa có Provider nào
├── App.tsx               Chỉ render 1 <Button>Demo</Button>
├── index.css             Tailwind v4 token, light/dark
├── App.css               Còn sót từ template Vite
├── assets/               Logo EVORA + file thừa của template
├── components/ui/        6 component shadcn: badge, button, card, dialog, input, table
├── lib/utils.ts          Export cn()
└── public/               Thư mục thừa, cần xoá
```

**Chưa có:** router, Provider của TanStack Query, axios instance, trang nào, feature nghiệp vụ nào. Ba thư viện `@tanstack/react-query`, `axios`, `react-router` đã cài nhưng **chưa được import ở bất kỳ đâu** trong `src/`.

### Hai vấn đề về dependency cần xử lý trước

#### `helmet@9.0.0` là gói sai

`frontend/package.json` đang có `"helmet": "^9.0.0"`. Đây **không phải** React Helmet. Mô tả chính thức của gói:

> help secure Express/Connect apps with various HTTP headers

Đây là middleware bảo mật cho **Express.js chạy ở Node**, hoàn toàn không hoạt động trong ứng dụng React chạy trên trình duyệt. Entry point của nó là `./index.cjs` (CommonJS cho Node), không phải ESM cho bundler.

**React 19 đã có sẵn tính năng quản lý thẻ `<head>`**, không cần thư viện ngoài. Chỉ cần render trực tiếp, React tự nâng (hoist) lên `<head>`:

```tsx
// src/pages/event-detail/index.tsx
export function Component() {
  const { data: event } = useEventDetail(slug);

  return (
    <>
      <title>{`${event.name} — EVORA`}</title>
      <meta name="description" content={event.summary} />
      <link rel="canonical" href={`https://evora.vn/events/${event.slug}`} />

      <article>{/* nội dung */}</article>
    </>
  );
}
```

Khuyến nghị: **gỡ gói sai đi**, dùng cơ chế sẵn có của React 19.

```bash
cd frontend
npm uninstall helmet
```

Chỉ cài `react-helmet-async` nếu sau này thật sự cần SSR hoặc cần gộp/ghi đè meta tag theo nhiều tầng — lúc đó mới cân nhắc, đừng cài sẵn.

#### `react-router` v8 không cần `react-router-dom`

Từ v7, `react-router-dom` đã được gộp vào `react-router`. Dự án đang ở **v8.5.5**, nên:

```tsx
import { createBrowserRouter, RouterProvider, Outlet, Link } from 'react-router'; // Đúng
import { BrowserRouter } from 'react-router-dom';                                 // SAI, đừng cài
```

---

## 2. Nguyên tắc kiến trúc

### Hai trục tổ chức

| Trục | Câu hỏi | Thư mục |
|---|---|---|
| **Atomic Design** | Component này *lớn cỡ nào*, *tái sử dụng rộng đến đâu*? | `components/` |
| **Feature-based** | Code này *thuộc nghiệp vụ nào*? | `features/` |

Nguyên tắc phân định:

> **Dùng chung nhiều nghiệp vụ → `components/`. Chỉ phục vụ một nghiệp vụ → `features/<tên>/`.**

### Ánh xạ tầng Atomic vào dự án

| Tầng Atomic | Thư mục thật | Ghi chú |
|---|---|---|
| **Atoms** | `src/components/ui/` | **Chính là shadcn/ui.** Không tạo thêm `components/atoms/` |
| **Molecules** | `src/components/molecules/` | Ghép vài atom, dùng chung nhiều nơi |
| **Organisms** | `src/components/organisms/` | Khối lớn có cấu trúc: header, footer, bảng dữ liệu |
| **Templates** | `src/layouts/` | Khung trang, chứa `<Outlet />` |
| **Pages** | `src/pages/` | Trang gắn với route |

> **Không tạo `src/components/atoms/`.** `components/ui/` đã đúng là tầng atom rồi. Tạo thêm một thư mục nữa chỉ làm team phân vân không biết `Button` nằm ở đâu. Đây là ví dụ điển hình của tầng kiến trúc thừa.

### Tránh over-engineering

Dự án hiện mới có 6 component và chưa có trang nào. **Đừng tạo sẵn cả cây thư mục rỗng.** Tạo thư mục khi có file đầu tiên cần bỏ vào.

Thứ tự hợp lý khi bắt đầu:

1. `src/lib/` — axios instance, query client (cần ngay)
2. `src/routes/` — khai báo route (cần ngay)
3. `src/layouts/` — khung trang (cần ngay)
4. `src/pages/` — trang đầu tiên
5. `src/features/` — khi trang bắt đầu có nghiệp vụ thật
6. `src/components/molecules/`, `organisms/` — **chỉ khi** một component được dùng ở từ 2 feature trở lên

---

## 3. Cấu trúc thư mục

Cấu trúc mục tiêu cho `frontend/src/`:

```
src/
├── main.tsx                          Mount React + bọc các Provider
├── index.css                         Tailwind v4 token
├── vite-env.d.ts                     Khai báo kiểu cho biến môi trường
│
├── assets/                           Ảnh, SVG import vào code
│   ├── evora-2-sunrise-icon.svg
│   └── evora-2-sunrise-lockup.svg
│
├── components/
│   ├── ui/                           [SHADCN] Atoms — sinh bằng CLI, giữ nguyên quy ước
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   └── dialog.tsx
│   ├── molecules/                    Dùng chung >= 2 feature
│   │   ├── search-input/
│   │   │   └── index.tsx
│   │   └── empty-state.tsx           Component 1 file thì để phẳng
│   └── organisms/                    Khối lớn dùng chung
│       ├── app-header/
│       │   ├── index.tsx
│       │   ├── nav-links.tsx         File con, chỉ app-header dùng (colocation)
│       │   └── user-menu.tsx
│       └── data-table/
│           └── index.tsx
│
├── layouts/                          Templates — khung trang, chứa <Outlet />
│   ├── main-layout/
│   │   └── index.tsx                 Header + Outlet + Footer
│   ├── auth-layout/
│   │   └── index.tsx                 Khung trang đăng nhập/đăng ký
│   └── dashboard-layout/
│       └── index.tsx                 Sidebar + Outlet, cho ban tổ chức
│
├── pages/                            Pages — mỗi thư mục là một route
│   ├── home/
│   │   └── index.tsx
│   ├── event-list/
│   │   └── index.tsx
│   ├── event-detail/
│   │   ├── index.tsx
│   │   └── event-detail-skeleton.tsx Chỉ trang này dùng (colocation)
│   ├── checkout/
│   │   └── index.tsx
│   └── not-found/
│       └── index.tsx
│
├── features/                         Feature-based — gom theo nghiệp vụ
│   ├── auth/
│   │   ├── api/
│   │   │   └── auth.api.ts           Hàm gọi API thuần
│   │   ├── components/
│   │   │   └── login-form/
│   │   │       └── index.tsx
│   │   ├── hooks/
│   │   │   ├── use-login.ts          useMutation đăng nhập
│   │   │   └── use-current-user.ts   useQuery user hiện tại
│   │   ├── types/
│   │   │   └── auth.types.ts
│   │   └── constants/
│   │       └── auth.constants.ts
│   │
│   ├── event/
│   │   ├── api/
│   │   │   └── event.api.ts
│   │   ├── components/
│   │   │   ├── event-card/
│   │   │   │   ├── index.tsx
│   │   │   │   └── event-card.types.ts
│   │   │   └── event-filter/
│   │   │       └── index.tsx
│   │   ├── hooks/
│   │   │   ├── use-event-list.ts
│   │   │   └── use-event-detail.ts
│   │   ├── queries/
│   │   │   └── event.queries.ts      queryOptions + query key
│   │   └── types/
│   │       └── event.types.ts
│   │
│   ├── ticket/
│   └── order/
│
├── hooks/                            Hook dùng chung, không gắn nghiệp vụ
│   ├── use-debounce.ts
│   └── use-media-query.ts
│
├── lib/                              Khởi tạo thư viện bên thứ ba
│   ├── utils.ts                      Export cn() — shadcn yêu cầu đúng đường dẫn này
│   ├── axios.ts                      Axios instance + interceptor
│   └── query-client.ts               Cấu hình QueryClient
│
├── routes/                           Khai báo router
│   ├── index.tsx                     createBrowserRouter
│   └── paths.ts                      Hằng số đường dẫn
│
├── types/                            Type dùng chung toàn dự án
│   ├── api.types.ts                  PaginatedResponse, ApiError
│   └── common.types.ts
│
├── constants/                        Hằng số dùng chung
│   └── config.ts                     Đọc biến import.meta.env
│
└── utils/                            Hàm thuần, không phụ thuộc React
    ├── format-currency.ts
    └── format-date.ts
```

### Phân biệt `lib/` và `utils/`

| | `src/lib/` | `src/utils/` |
|---|---|---|
| Chứa gì | Khởi tạo và cấu hình thư viện ngoài | Hàm thuần của dự án |
| Ví dụ | `axios.ts`, `query-client.ts`, `utils.ts` (cn) | `format-currency.ts`, `format-date.ts` |
| Phụ thuộc thư viện ngoài | Có | Không (hoặc rất ít) |

> `src/lib/utils.ts` nằm ở `lib/` vì đó là **quy ước bắt buộc của shadcn** — `frontend/components.json` khai báo `"utils": "@/lib/utils"`. Không di chuyển file này, nếu không CLI shadcn sẽ sinh import sai.

### Phân biệt `features/<x>/components/` và `components/`

```
Component chỉ dùng trong 1 feature   ->  features/<x>/components/
Component dùng ở >= 2 feature        ->  components/molecules/ hoặc organisms/
Component do shadcn CLI sinh ra      ->  components/ui/   (không đụng vào)
```

Khi một component trong feature bắt đầu được feature thứ hai dùng tới, **lúc đó mới** chuyển ra `components/`. Đừng đoán trước.

---

## 4. Quy ước đặt tên

### Bảng tổng hợp

| Loại | Quy ước | Ví dụ đúng | Ví dụ sai |
|---|---|---|---|
| **Thư mục component / layout / page** | `PascalCase` | `EventCard/`, `MainLayout/` | `event-card/`, `event_card/` |
| **Thư mục gom nhóm** | `kebab-case` | `pages/customer/`, `lib/`, `mocks/` | `pages/Customer/` |
| **File component** | `PascalCase.tsx` hoặc `index.tsx` | `HomePage.tsx`, `Header.tsx`, `index.tsx` | `home-page.tsx` |
| **File trong `components/ui/`** | `kebab-case.tsx` | `button.tsx`, `dropdown-menu.tsx` | **Không sửa** — shadcn CLI sinh ra |
| **Tên component** | `PascalCase` | `function EventCard()` | `function eventCard()` |
| **File hook** | `use-<tên>.ts` | `use-event-list.ts` | `useEventList.ts` |
| **Tên hook** | `camelCase`, bắt đầu bằng `use` | `useEventList` | `EventListHook` |
| **File API** | `<domain>.api.ts` | `event.api.ts` | `eventApi.ts`, `api-event.ts` |
| **File query** | `<domain>.queries.ts` | `event.queries.ts` | `eventQueries.ts` |
| **File type** | `<domain>.types.ts` | `event.types.ts` | `IEvent.ts`, `types-event.ts` |
| **Tên type / interface** | `PascalCase`, **không** tiền tố `I` | `Event`, `EventFilter` | `IEvent`, `TEvent` |
| **File hằng số** | `<domain>.constants.ts` | `auth.constants.ts` | `Constants.ts` |
| **Giá trị hằng số** | `UPPER_SNAKE_CASE` | `MAX_TICKET_PER_ORDER` | `maxTicketPerOrder` |
| **File util** | `kebab-case.ts`, động từ | `format-currency.ts` | `currencyUtils.ts` |
| **Tên hàm / biến** | `camelCase` | `formatCurrency`, `isLoading` | `FormatCurrency` |
| **File store** | `<domain>.store.ts` | `cart.store.ts` | `useCartStore.ts` |
| **File test** | `<tên file>.test.ts(x)` | `event-card.test.tsx` | `test-event-card.tsx` |
| **Biến môi trường** | `VITE_UPPER_SNAKE` | `VITE_API_BASE_URL` | `API_BASE_URL` |

### Vì sao component dùng `PascalCase`, riêng `components/ui/` giữ `kebab-case`

Dự án chọn `PascalCase` cho file component để **tên file trùng tên component** — mở tab editor là biết ngay đang sửa component nào, và `import HomePage from '@/pages/customer/HomePage'` không phải dịch tên qua lại.

Ngoại lệ bắt buộc là `src/components/ui/`: shadcn CLI sinh file theo `kebab-case` (`button.tsx`, `dropdown-menu.tsx`) và sẽ **ghi đè** mỗi lần cập nhật component, nên đừng đổi tên chúng. Ranh giới rất rõ: trong `components/ui/` thì kebab-case, ngoài ra thì PascalCase.

**Cảnh báo về casing:** Windows và macOS không phân biệt hoa thường trong tên file, Linux thì có. CI chạy trên Linux, nên `import '@/components/card'` trỏ tới thư mục tên `Card/` sẽ fail trên CI dù chạy ngon ở máy. Khi đổi tên file/thư mục, **luôn đổi kèm mọi import trỏ tới nó** và chạy `npm run build` để `tsc` bắt lỗi lệch casing.

### Quy ước đặt tên theo ngữ nghĩa

```
Component hiển thị danh sách      <Domain>List                 EventList, TicketList
Component hiển thị 1 phần tử      <Domain>Card                 EventCard
Component chi tiết                <Domain>Detail               EventDetail
Form                              <Domain>Form                 LoginForm, EventForm
Modal / Dialog                    <Domain><Hành động>Dialog     EventDeleteDialog
Trang                             <Tên>Page                    EventListPage
Layout                            <Tên>Layout                  MainLayout
Skeleton                          <Domain>Skeleton             EventCardSkeleton
```

Hook:

```
Lấy danh sách      use<Domain>List      useEventList
Lấy chi tiết       use<Domain>Detail    useEventDetail
Tạo mới            useCreate<Domain>    useCreateEvent
Cập nhật           useUpdate<Domain>    useUpdateEvent
Xoá                useDelete<Domain>    useDeleteEvent
```

### Tên file `index.tsx` — dùng khi nào

| Dùng `index.tsx` | Không dùng |
|---|---|
| Entry point của Component Folder Pattern | Thư mục chỉ gom file, không có component chính |
| `pages/`, `layouts/`, component tuỳ biến | `components/ui/` (shadcn sinh file phẳng) |

**Không tạo file `index.ts` chỉ để re-export** (barrel file) ở mọi thư mục. Barrel file làm chậm build, dễ gây import vòng, và làm cây phụ thuộc khó đọc. Chỉ dùng `index.tsx` khi nó **chính là** component chính của thư mục đó.

---

## 5. Component Folder Pattern

### Khi nào dùng

| Số file | Cách tổ chức |
|---|---|
| Component một file, không có file phụ | File phẳng: `components/molecules/empty-state.tsx` |
| Component có file phụ (sub-component, type, hook, test riêng) | Thư mục + `index.tsx` |

Bắt đầu bằng file phẳng. Khi cần thêm file phụ thì mới chuyển thành thư mục — đừng tạo thư mục cho component 10 dòng.

### Cấu trúc một thư mục component

```
features/event/components/event-card/
├── index.tsx                  Component chính, export default
├── event-card-skeleton.tsx    Trạng thái loading, chỉ event-card dùng
├── event-card.types.ts        Props và type riêng (nếu đủ lớn)
└── use-event-card.ts          Logic riêng của component này
```

### Ví dụ cụ thể

```tsx
// src/features/event/components/event-card/index.tsx
import { Calendar, MapPin } from 'lucide-react';
import { Link } from 'react-router';

import { Badge } from '@/components/ui/badge';
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { paths } from '@/routes/paths';
import { formatCurrency } from '@/utils/format-currency';
import { formatDate } from '@/utils/format-date';

import type { EventCardProps } from './event-card.types';

export default function EventCard({ event }: EventCardProps) {
  return (
    <Card className="transition-shadow hover:shadow-lg">
      <CardHeader>
        <Link to={paths.eventDetail(event.slug)} className="font-heading text-lg">
          {event.name}
        </Link>
        <Badge variant="secondary">{event.category}</Badge>
      </CardHeader>
      <CardContent className="text-muted-foreground space-y-2 text-sm">
        <p className="flex items-center gap-2">
          <Calendar className="size-4" />
          {formatDate(event.startAt)}
        </p>
        <p className="flex items-center gap-2">
          <MapPin className="size-4" />
          {event.venue}
        </p>
        <p className="text-foreground font-medium">{formatCurrency(event.minPrice)}</p>
      </CardContent>
    </Card>
  );
}
```

```ts
// src/features/event/components/event-card/event-card.types.ts
import type { Event } from '../../types/event.types';

export interface EventCardProps {
  event: Event;
}
```

### File Colocation

File chỉ phục vụ **một** component hoặc **một** feature thì đặt ngay cạnh nó, không đẩy lên thư mục dùng chung:

```
Đúng:
features/event/components/event-card/event-card-skeleton.tsx
pages/event-detail/event-detail-skeleton.tsx

Sai:
components/skeletons/event-card-skeleton.tsx     <- gom skeleton vào một chỗ là sai
types/event-card.types.ts                        <- type của 1 component không thuộc types/ chung
```

Lý do: xoá component thì xoá luôn cả thư mục, không để lại file mồ côi rải rác khắp dự án.

---

## 6. Đặt component ở đâu — cây quyết định

```
Component này là gì?
│
├─ Do shadcn CLI sinh ra?
│     -> src/components/ui/        KHÔNG đổi tên, KHÔNG di chuyển
│
├─ Là khung trang, có <Outlet />?
│     -> src/layouts/<tên>-layout/index.tsx
│
├─ Là trang gắn với một route?
│     -> src/pages/<tên>/index.tsx
│
├─ Chỉ phục vụ một nghiệp vụ (event, ticket, order, auth)?
│     -> src/features/<nghiệp-vụ>/components/<tên>/
│
└─ Dùng chung từ 2 nghiệp vụ trở lên?
      │
      ├─ Ghép vài atom, nhỏ gọn (input có icon, ô trống, chip)?
      │     -> src/components/molecules/
      │
      └─ Khối lớn, có cấu trúc riêng (header, footer, bảng dữ liệu)?
            -> src/components/organisms/
```

### Ví dụ áp dụng cho nghiệp vụ EVORA

| Component | Vị trí | Lý do |
|---|---|---|
| `Button`, `Card`, `Dialog` | `components/ui/` | shadcn sinh ra |
| `AppHeader`, `AppFooter` | `components/organisms/` | Mọi trang đều dùng |
| `SearchInput`, `EmptyState` | `components/molecules/` | Dùng ở cả event, ticket, order |
| `EventCard`, `EventFilter` | `features/event/components/` | Chỉ nghiệp vụ sự kiện |
| `TicketTypeSelector` | `features/ticket/components/` | Chỉ nghiệp vụ vé |
| `OrderSummary` | `features/order/components/` | Chỉ nghiệp vụ đơn hàng |
| `LoginForm`, `RegisterForm` | `features/auth/components/` | Chỉ nghiệp vụ xác thực |
| `MainLayout`, `DashboardLayout` | `layouts/` | Khung trang |
| `HomePage`, `EventListPage` | `pages/` | Gắn route |

---

## 7. Quy ước theo thư viện

### 7.1 Axios — `src/lib/axios.ts`

**Một instance duy nhất** cho toàn dự án. Không gọi `axios.get()` trực tiếp trong component.

```ts
// src/lib/axios.ts
import axios from 'axios';

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 10_000,
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  },
);
```

Cần thêm biến vào `frontend/.env` và `frontend/.env.example`:

```dotenv
VITE_API_BASE_URL=http://localhost:8000
```

**Tầng API nằm trong feature**, mỗi hàm chỉ làm một việc là gọi và trả dữ liệu:

```ts
// src/features/event/api/event.api.ts
import { api } from '@/lib/axios';
import type { PaginatedResponse } from '@/types/api.types';

import type { Event, EventFilter } from '../types/event.types';

export async function getEvents(filter: EventFilter) {
  const { data } = await api.get<PaginatedResponse<Event>>('/events', { params: filter });
  return data;
}

export async function getEventBySlug(slug: string) {
  const { data } = await api.get<Event>(`/events/${slug}`);
  return data;
}
```

Quy tắc:

- File `*.api.ts` **không** chứa logic React, **không** import hook
- File `*.api.ts` **không** bắt lỗi — để TanStack Query và interceptor lo
- Tên hàm theo động từ: `getEvents`, `createEvent`, `updateEvent`, `deleteEvent`

### 7.2 TanStack Query

#### Cấu hình — `src/lib/query-client.ts`

```ts
// src/lib/query-client.ts
import { QueryClient } from '@tanstack/react-query';

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 60_000,
      retry: 1,
      refetchOnWindowFocus: false,
    },
  },
});
```

#### Query key — quy ước bắt buộc

Query key phải **phân cấp theo nghiệp vụ**, khai báo tập trung trong `*.queries.ts` của feature. Không viết chuỗi key rải rác trong component.

```ts
// src/features/event/queries/event.queries.ts
import { queryOptions } from '@tanstack/react-query';

import { getEventBySlug, getEvents } from '../api/event.api';
import type { EventFilter } from '../types/event.types';

export const eventKeys = {
  all: ['events'] as const,
  lists: () => [...eventKeys.all, 'list'] as const,
  list: (filter: EventFilter) => [...eventKeys.lists(), filter] as const,
  details: () => [...eventKeys.all, 'detail'] as const,
  detail: (slug: string) => [...eventKeys.details(), slug] as const,
};

export const eventListQuery = (filter: EventFilter) =>
  queryOptions({
    queryKey: eventKeys.list(filter),
    queryFn: () => getEvents(filter),
  });

export const eventDetailQuery = (slug: string) =>
  queryOptions({
    queryKey: eventKeys.detail(slug),
    queryFn: () => getEventBySlug(slug),
  });
```

Cấu trúc phân cấp này cho phép invalidate theo nhóm:

```ts
queryClient.invalidateQueries({ queryKey: eventKeys.all });      // Toàn bộ event
queryClient.invalidateQueries({ queryKey: eventKeys.lists() });  // Chỉ các danh sách
```

#### Hook — bọc query lại cho component dùng

```ts
// src/features/event/hooks/use-event-list.ts
import { useQuery } from '@tanstack/react-query';

import { eventListQuery } from '../queries/event.queries';
import type { EventFilter } from '../types/event.types';

export function useEventList(filter: EventFilter) {
  return useQuery(eventListQuery(filter));
}
```

```ts
// src/features/event/hooks/use-create-event.ts
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { createEvent } from '../api/event.api';
import { eventKeys } from '../queries/event.queries';

export function useCreateEvent() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: createEvent,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: eventKeys.lists() });
    },
  });
}
```

Quy tắc:

- Component **không** gọi `useQuery` với `queryFn` viết inline — luôn qua hook của feature
- `queryOptions()` giúp TypeScript suy ra kiểu dữ liệu tự động, ưu tiên dùng
- Mutation thành công thì `invalidateQueries` ở `onSuccess`, không tự set cache bằng tay trừ khi có lý do rõ ràng

### 7.3 React Router v8

#### Khai báo đường dẫn — `src/routes/paths.ts`

Tập trung mọi đường dẫn vào một chỗ. Không viết chuỗi `'/events/' + slug` rải rác.

```ts
// src/routes/paths.ts
export const paths = {
  home: '/',
  eventList: '/events',
  eventDetail: (slug: string) => `/events/${slug}`,
  checkout: '/checkout',
  login: '/login',
  register: '/register',
  dashboard: {
    root: '/dashboard',
    events: '/dashboard/events',
    orders: '/dashboard/orders',
  },
} as const;
```

#### Router — `src/routes/index.tsx`

Dùng `createBrowserRouter` kèm `lazy` để tách bundle theo route.

```tsx
// src/routes/index.tsx
import { createBrowserRouter } from 'react-router';

import MainLayout from '@/layouts/main-layout';
import NotFoundPage from '@/pages/not-found';

export const router = createBrowserRouter([
  {
    path: '/',
    Component: MainLayout,
    children: [
      { index: true, lazy: () => import('@/pages/home') },
      { path: 'events', lazy: () => import('@/pages/event-list') },
      { path: 'events/:slug', lazy: () => import('@/pages/event-detail') },
      { path: 'checkout', lazy: () => import('@/pages/checkout') },
    ],
  },
  { path: '*', Component: NotFoundPage },
]);
```

Để `lazy` hoạt động, trang phải export đúng tên `Component`:

```tsx
// src/pages/event-list/index.tsx
export function Component() {
  return <main>{/* nội dung */}</main>;
}

Component.displayName = 'EventListPage';
```

#### Layout — `src/layouts/MainLayout/index.tsx`

```tsx
// src/layouts/main-layout/index.tsx
import { Outlet } from 'react-router';

import AppFooter from '@/components/organisms/app-footer';
import AppHeader from '@/components/organisms/app-header';

export default function MainLayout() {
  return (
    <div className="bg-background flex min-h-dvh flex-col">
      <AppHeader />
      <main className="flex-1">
        <Outlet />
      </main>
      <AppFooter />
    </div>
  );
}
```

Quy tắc:

- Import từ `react-router`, **không** từ `react-router-dom`
- Dùng `<Link to={paths.eventDetail(slug)}>`, không viết chuỗi thẳng
- Mỗi route trỏ tới một thư mục trong `src/pages/`

### 7.4 Quản lý thẻ `<head>` — dùng React 19, không dùng `helmet`

Như đã nêu ở [mục 1](#1-phân-tích-hiện-trạng), gói `helmet` trong `package.json` là middleware Express, sai hoàn toàn. React 19 tự nâng các thẻ metadata lên `<head>`.

```tsx
// src/pages/event-detail/index.tsx
import { useParams } from 'react-router';

import { useEventDetail } from '@/features/event/hooks/use-event-detail';

import EventDetailSkeleton from './event-detail-skeleton';

export function Component() {
  const { slug } = useParams<{ slug: string }>();
  const { data: event, isPending } = useEventDetail(slug!);

  if (isPending) return <EventDetailSkeleton />;

  return (
    <>
      <title>{`${event.name} — EVORA`}</title>
      <meta name="description" content={event.summary} />
      <meta property="og:title" content={event.name} />
      <meta property="og:image" content={event.bannerUrl} />
      <link rel="canonical" href={`https://evora.vn/events/${event.slug}`} />

      <article>{/* nội dung */}</article>
    </>
  );
}

Component.displayName = 'EventDetailPage';
```

Thẻ mặc định cho toàn site vẫn đặt tĩnh trong `frontend/index.html`. Thẻ theo từng trang thì render trong component như trên.

### 7.5 Gộp Provider — `src/main.tsx`

```tsx
// src/main.tsx
import { QueryClientProvider } from '@tanstack/react-query';
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { RouterProvider } from 'react-router';

import { queryClient } from '@/lib/query-client';
import { router } from '@/routes';

import './index.css';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <RouterProvider router={router} />
    </QueryClientProvider>
  </StrictMode>,
);
```

Sau khi chuyển sang router, `src/App.tsx` và `src/App.css` không còn tác dụng — xoá cả hai.

### 7.6 State management

Phân loại trước khi chọn công cụ:

| Loại state | Công cụ | Ghi chú |
|---|---|---|
| Dữ liệu từ server | **TanStack Query** | Đã cài. Đừng copy sang state khác |
| State trong một component | `useState` | Mặc định |
| State chia sẻ vài component gần nhau | Truyền props, hoặc `useState` ở component cha | Đủ dùng trong phần lớn trường hợp |
| State toàn cục thật sự (giỏ vé, theme) | Context, hoặc cài thêm `zustand` khi cần | **Chưa cài gì cả — chỉ cài khi thật sự cần** |

> Sai lầm phổ biến nhất: nhét dữ liệu API vào store toàn cục. TanStack Query **đã là** lớp cache cho server state. Dùng cả hai là tự tạo ra hai nguồn sự thật phải đồng bộ thủ công.

---

## 8. Import và alias

### Luôn dùng alias `@/`

```ts
import { Button } from '@/components/ui/button'; // Đúng
import { Button } from '../../../components/ui/button'; // Sai
```

Ngoại lệ duy nhất: file **trong cùng một thư mục component hoặc cùng một feature** thì dùng đường dẫn tương đối.

```ts
// Trong src/features/event/components/event-card/index.tsx
import type { EventCardProps } from './event-card.types'; // Đúng
import { getEvents } from '../../api/event.api'; // Chấp nhận được, cùng feature
```

Alias `@` khai báo ở **hai nơi, phải khớp nhau**:

| File | Khai báo | Dùng cho |
|---|---|---|
| `frontend/vite.config.ts` | `resolve.alias` | Lúc chạy và build |
| `frontend/tsconfig.app.json` | `compilerOptions.paths` | Type-check |

Sửa một nơi mà quên nơi kia thì `npm run dev` chạy được nhưng `npm run build` fail — hoặc ngược lại.

### Thứ tự import

```ts
// 1. Thư viện ngoài
import { useQuery } from '@tanstack/react-query';
import { Calendar } from 'lucide-react';
import { Link } from 'react-router';

// 2. Import tuyệt đối trong dự án (@/)
import { Badge } from '@/components/ui/badge';
import { paths } from '@/routes/paths';
import { formatCurrency } from '@/utils/format-currency';

// 3. Import tương đối trong cùng feature/component
import { getEvents } from '../api/event.api';
import type { EventCardProps } from './event-card.types';
```

Dùng `import type` cho những thứ chỉ là kiểu dữ liệu — `frontend/tsconfig.app.json` đang bật `verbatimModuleSyntax: true` nên việc này là **bắt buộc**, không phải tuỳ chọn.

---

## 9. TypeScript

### Quy tắc

- **Không dùng `any`.** Chưa biết kiểu thì dùng `unknown` rồi thu hẹp dần
- Props của component khai báo bằng `interface`, đặt tên `<Component>Props`
- Type dữ liệu nghiệp vụ đặt trong `features/<x>/types/<x>.types.ts`
- Type dùng chung (response bọc ngoài, phân trang) đặt trong `src/types/api.types.ts`
- **Không** thêm tiền tố `I` hay `T` vào tên type

### Type dùng chung

```ts
// src/types/api.types.ts
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  pageSize: number;
}

export interface ApiError {
  detail: string;
  code?: string;
}
```

```ts
// src/features/event/types/event.types.ts
export type EventStatus = 'draft' | 'published' | 'cancelled' | 'ended';

export interface Event {
  id: string;
  slug: string;
  name: string;
  summary: string;
  bannerUrl: string;
  venue: string;
  startAt: string;
  endAt: string;
  minPrice: number;
  category: string;
  status: EventStatus;
}

export interface EventFilter {
  q?: string;
  category?: string;
  page?: number;
  pageSize?: number;
}
```

Dùng union type (`'draft' | 'published'`) thay cho `enum` — nhẹ hơn, và `frontend/tsconfig.app.json` đang bật `erasableSyntaxOnly: true` nên `enum` sẽ báo lỗi khi build.

### Biến môi trường có kiểu

```ts
// src/vite-env.d.ts
/// <reference types="vite/client" />

interface ImportMetaEnv {
  readonly VITE_API_BASE_URL: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
```

---

## 10. Những việc không nên làm

| Việc | Vì sao sai |
|---|---|
| Tạo `src/components/atoms/` | `components/ui/` đã là tầng atom. Hai thư mục cùng vai trò khiến không ai biết `Button` ở đâu |
| Tạo sẵn cây thư mục rỗng | Thư mục rỗng không giúp ích gì, còn làm cây dự án nhiễu. Tạo khi có file đầu tiên |
| Barrel file `index.ts` re-export ở mọi thư mục | Chậm build, dễ import vòng, khó lần dấu phụ thuộc |
| Bọc component shadcn lại chỉ để đổi màu | Sửa thẳng `components/ui/<tên>.tsx` hoặc truyền `className` + `cn()` |
| Sửa tên file trong `components/ui/` | shadcn CLI sẽ ghi đè khi cập nhật |
| Gọi `axios.get()` trong component | Phá vỡ tầng API, không tái sử dụng, mất interceptor |
| Copy dữ liệu từ `useQuery` vào `useState` | Tạo hai nguồn sự thật, cache của Query thành vô nghĩa |
| Gom type của mọi feature vào `src/types/` | Type của một nghiệp vụ thuộc về nghiệp vụ đó (colocation) |
| Gom skeleton/loading vào `components/skeletons/` | Skeleton chỉ phục vụ một component, phải nằm cạnh nó |
| Viết chuỗi đường dẫn thẳng trong `<Link to="/events/abc">` | Đổi route là phải tìm sửa khắp nơi. Dùng `paths` |
| Dùng `any` cho dữ liệu API | Mất toàn bộ lợi ích type safety, lỗi dồn sang runtime |
| Tạo `services/` song song với `features/<x>/api/` | Hai chỗ cùng chức năng gọi API |
| Đặt file `PascalCase.tsx` | Lệch với shadcn, và gây lỗi phân biệt hoa thường trên CI chạy Linux |

### Về `services/` và `stores/`

Hai thư mục này nằm trong danh sách tham khảo, nhưng **dự án hiện chưa cần**:

- `services/` — chức năng gọi API đã nằm ở `features/<x>/api/`. Tạo thêm `services/` là trùng vai trò. Chỉ cân nhắc nếu sau này có logic tích hợp bên thứ ba không thuộc nghiệp vụ nào (cổng thanh toán, bản đồ, gửi mail)
- `stores/` — chưa cài thư viện state toàn cục nào. TanStack Query lo server state, `useState` lo local state. Chỉ tạo khi thật sự có state toàn cục (ví dụ giỏ vé giữ qua nhiều trang)

---

## 11. Checklist khi thêm file mới

Trước khi tạo file, tự trả lời:

- [ ] Component này thuộc tầng nào? (xem [cây quyết định ở mục 6](#6-đặt-component-ở-đâu--cây-quyết-định))
- [ ] Đã có component nào làm được việc tương tự chưa? (tránh trùng lặp)
- [ ] Tên file đã đúng `kebab-case` chưa?
- [ ] Tên component đã đúng `PascalCase` và khớp ngữ nghĩa chưa?
- [ ] Có file nào chỉ phục vụ component này không? Nếu có, đã đặt cạnh nó chưa?
- [ ] Có dùng `any` chỗ nào không?
- [ ] Import đã dùng alias `@/` chưa? Type đã dùng `import type` chưa?
- [ ] Có gọi API trực tiếp trong component không? (phải qua hook của feature)
- [ ] Có tạo thư mục hay tầng trung gian nào chưa thật sự cần không?

Sau khi viết xong, chạy kiểm tra ở [mục 8 của README](../README.md#8-kiểm-tra-bắt-buộc-trước-khi-push):

```bash
cd frontend
npx prettier --check .
npm run lint
npm run build
```

---

## 12. Việc cần làm để áp dụng cấu trúc này

Theo thứ tự:

1. `npm uninstall helmet` — gỡ gói sai (xem [mục 1](#1-phân-tích-hiện-trạng))
2. Xoá `frontend/src/public/` — thư mục trùng lặp
3. Thêm `VITE_API_BASE_URL` vào `frontend/.env` và `frontend/.env.example`
4. Tạo `src/vite-env.d.ts` — khai báo kiểu cho biến môi trường
5. Tạo `src/lib/axios.ts` và `src/lib/query-client.ts`
6. Tạo `src/types/api.types.ts`
7. Tạo `src/routes/paths.ts` và `src/routes/index.tsx`
8. Tạo `src/layouts/MainLayout/index.tsx`
9. Tạo `src/pages/home/index.tsx` và `src/pages/not-found/index.tsx`
10. Viết lại `src/main.tsx` với `QueryClientProvider` + `RouterProvider`
11. Xoá `src/App.tsx` và `src/App.css`
12. Tạo feature đầu tiên `src/features/event/` theo mẫu ở [mục 7](#7-quy-ước-theo-thư-viện)

Các thư mục `components/molecules/`, `components/organisms/`, `hooks/`, `constants/`, `utils/`, `features/ticket/`, `features/order/` — **tạo khi có file đầu tiên cần bỏ vào**, không tạo trước.
