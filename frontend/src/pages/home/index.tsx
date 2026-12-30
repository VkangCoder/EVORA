
import { useState } from 'react';
import { Link } from 'react-router';
import { ArrowRight } from 'lucide-react';

import { paths } from '@/routes/paths';



const events = [
  {
    id: 1,
    category: 'Music',
    type: 'CONCERT',
    title: 'Nhật Thực – Live in Concert',
    date: 'Sat 20 Feb · 19:30',
    city: 'TP. Hồ Chí Minh',
    price: '450.000đ',
    color: 'bg-[#FF6845]',
    artwork: 'circle',
    status: 'Selling fast',
  },
  {
    id: 2,
    category: 'Music',
    type: 'LIVE MUSIC',
    title: 'Sài Gòn Jazz Nights, Vol. 7',
    date: 'Fri 12 Feb · 20:00',
    city: 'TP. Hồ Chí Minh',
    price: '380.000đ',
    color: 'bg-[#24366F]',
    artwork: 'music',
    status: 'Few seats left',
  },
  {
    id: 3,
    category: 'Workshops',
    type: 'WORKSHOP',
    title: 'Gốm Tay: Ceramic Hands Workshop',
    date: 'Sun 14 Feb · 09:30',
    city: 'Hà Nội',
    price: '280.000đ',
    color: 'bg-[#C98F61]',
    artwork: 'pottery',
    status: 'On sale',
  },
  {
    id: 4,
    category: 'Live shows',
    type: 'LIVE SHOW',
    title: 'Hà Nội Stand-up Showcase',
    date: 'Sat 27 Feb · 19:00',
    city: 'Hà Nội',
    price: '220.000đ',
    color: 'bg-[#087C72]',
    artwork: 'chat',
    status: 'On sale',
  },
];

const categories = ['All', 'Music', 'Live shows', 'Workshops'];

export function Component() {
  const [activeCategory, setActiveCategory] = useState('All');
  const [selectedCity, setSelectedCity] = useState('All');
  const [selectedDate, setSelectedDate] = useState('All');

  const filteredEvents = events.filter((event) => {
    const matchesCategory =
      activeCategory === 'All' || event.category === activeCategory;

    const matchesCity =
      selectedCity === 'All' || event.city === selectedCity;

    const matchesDate =
      selectedDate === 'All' || event.date.includes('Feb');

    return matchesCategory && matchesCity && matchesDate;
  });

  return (
    <>
    <main>
      {/* =========================================
          HERO SECTION
      ========================================= */}
      <section className="bg-[#111111] px-6 py-12 text-white md:py-16">
        <div className="mx-auto grid max-w-[1240px] items-center gap-10 lg:grid-cols-2">

          {/* Nội dung giới thiệu */}
          <div className="flex flex-col items-start">
            <p className="mb-4 text-[11px] font-bold uppercase tracking-[0.18em] text-[#FF6748]">
              Featured · Sat 20 Feb 2027
            </p>

            <h1 className="max-w-[580px] text-5xl font-bold leading-[1.05] tracking-tight md:text-6xl">
              Discover
              <br />
              Your Moments.
            </h1>

            <p className="mt-5 max-w-[420px] text-sm leading-6 text-gray-300">
              Concerts, live shows and workshops across Vietnam.
              See exactly where you will sit before you pay.
            </p>

            <div className="mt-6 flex flex-wrap gap-3">
              <Link
                to={paths.eventSeats(1)}
                className="inline-flex items-center gap-2 rounded-xl bg-[#E94325] px-5 py-3 text-sm font-semibold transition hover:bg-[#FF5A38]"
              >
                Choose your seat
                <ArrowRight size={16} />
              </Link>

              <a
                href="#happening-soon"
                className="rounded-xl border border-white/30 px-5 py-3 text-sm font-semibold transition hover:bg-white/10"
              >
                Browse all events
              </a>
            </div>
          </div>

          {/* Banner sự kiện nổi bật */}
          <div className="relative mx-auto w-full max-w-[560px]">
            <div className="relative flex aspect-[1.3/1] items-center justify-center overflow-hidden rounded-[28px] bg-[#FF6845]">

              {/* Hình trang trí */}
              <div className="absolute left-[7%] top-[16%] flex flex-col gap-2">
                <span className="h-[3px] w-12 rounded-full bg-[#171717]" />
                <span className="h-[3px] w-9 rounded-full bg-[#171717]" />
                <span className="h-[3px] w-12 rounded-full bg-[#171717]" />
              </div>

              {/* Vòng tròn nghệ thuật */}
              <div className="relative flex aspect-square w-[58%] items-center justify-center rounded-full border border-white/70">
                <div className="absolute inset-[8%] rounded-full border border-dashed border-[#171717]" />

                <div className="flex size-[72%] items-center justify-center rounded-full bg-[#111111]" />

                <span className="absolute left-[12%] top-[30%] h-[18%] w-[5px] rotate-[20deg] rounded-full bg-white" />
              </div>

              {/* Thông tin sự kiện */}
              <div className="absolute inset-x-4 bottom-4 flex items-center justify-between gap-3 rounded-2xl bg-white p-3 text-[#171717] shadow-lg sm:inset-x-5 sm:bottom-5 sm:p-4">
                <div className="min-w-0">
                  <h2 className="truncate text-sm font-bold">
                    Nhật Thực – Live in Concert
                  </h2>

                  <p className="mt-1 truncate text-[10px] text-gray-500">
                    Nhà thi đấu Phú Thọ · TP. Hồ Chí Minh
                  </p>
                </div>

                <div className="shrink-0 text-right">
                  <p className="text-[10px] text-gray-500">from</p>
                  <p className="text-sm font-bold">450.000đ</p>
                </div>
              </div>
            </div>
          </div>

        </div>
      </section>

      {/* =========================================
          HAPPENING SOON
      ========================================= */}
      <section
        id="happening-soon"
        className="bg-[#F7F5EF] px-6 py-10 text-[#171717] md:py-12"
      >
        <div className="mx-auto max-w-[1240px]">

          {/* Tiêu đề và bộ lọc */}
          <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
            <h2 className="text-2xl font-bold tracking-tight">
              Happening soon
            </h2>

            <div className="flex flex-wrap items-center gap-2">
              {categories.map((category) => (
                <button
                  key={category}
                  type="button"
                  onClick={() => setActiveCategory(category)}
                  className={`rounded-full border px-4 py-2 text-xs font-medium transition ${
                    activeCategory === category
                      ? 'border-[#171717] bg-[#171717] text-white'
                      : 'border-gray-300 bg-white text-gray-700 hover:border-[#E94325] hover:text-[#E94325]'
                  }`}
                >
                  {category}
                </button>
              ))}

              {/* Lọc ngày */}
              <select
                value={selectedDate}
                onChange={(e) => setSelectedDate(e.target.value)}
                className="h-9 rounded-full border border-gray-300 bg-white px-3 text-xs outline-none focus:border-[#E94325]"
                aria-label="Filter by date"
              >
                <option value="All">Any date</option>
                <option value="Feb 2027">February 2027</option>
              </select>

              {/* Lọc thành phố */}
              <select
                value={selectedCity}
                onChange={(e) => setSelectedCity(e.target.value)}
                className="h-9 rounded-full border border-gray-300 bg-white px-3 text-xs outline-none focus:border-[#E94325]"
                aria-label="Filter by city"
              >
                <option value="All">City</option>
                <option value="TP. Hồ Chí Minh">
                  TP. Hồ Chí Minh
                </option>
                <option value="Hà Nội">Hà Nội</option>
              </select>
            </div>
          </div>

          {/* Danh sách sự kiện */}
          <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {filteredEvents.map((event) => (
              <Link
                key={event.id}
                to={paths.eventDetail(event.id)}
                className="group overflow-hidden rounded-2xl border border-[#E5E2D9] bg-white shadow-sm transition duration-300 hover:-translate-y-1 hover:shadow-lg"
              >
                {/* Hình minh họa */}
                <div
                  className={`relative flex aspect-[1.35/1] items-center justify-center overflow-hidden ${event.color}`}
                >
                  {event.artwork === 'circle' && (
                    <div className="relative flex aspect-square w-[52%] items-center justify-center rounded-full border border-white">
                      <div className="absolute inset-[10%] rounded-full border border-dotted border-[#171717]" />
                      <div className="size-[70%] rounded-full bg-[#111111]" />
                      <span className="absolute left-[10%] top-[28%] h-[20%] w-1 rotate-12 rounded-full bg-white" />
                    </div>
                  )}

                  {event.artwork === 'music' && (
                    <div className="flex h-[55%] items-end gap-3">
                      <span className="h-[55%] w-3 rounded-full bg-[#FFE8A3]" />
                      <span className="h-[90%] w-3 rounded-full bg-[#FFE8A3]" />
                      <span className="h-[75%] w-3 rounded-full bg-[#FFE8A3]" />
                      <span className="h-full w-3 rounded-full bg-[#FFE8A3]" />
                      <span className="h-[60%] w-3 rounded-full bg-[#FFE8A3]" />
                    </div>
                  )}

                  {event.artwork === 'pottery' && (
                    <div className="relative flex flex-col items-center">
                      <div className="mb-3 h-5 w-12 rounded-md bg-[#F9E6CA]" />
                      <div className="flex h-20 w-20 items-center justify-center rounded-t-full border-[5px] border-b-0 border-[#FFF2DB]">
                        <div className="h-10 w-10 rounded-t-full border-[4px] border-b-0 border-[#FFF2DB]" />
                      </div>
                    </div>
                  )}

                  {event.artwork === 'chat' && (
                    <div className="relative flex h-16 w-[70%] items-center justify-center gap-3 rounded-xl bg-[#FFE04E]">
                      <span className="size-2 rounded-full bg-[#087C72]" />
                      <span className="size-2 rounded-full bg-[#087C72]" />
                      <span className="size-2 rounded-full bg-[#087C72]" />
                      <div className="absolute -bottom-4 left-6 size-0 border-x-[12px] border-t-[16px] border-x-transparent border-t-[#FFE04E]" />
                    </div>
                  )}

                  {event.id === 2 && (
                    <span className="absolute right-[10%] top-[12%] size-4 rounded-full bg-[#FF6845]" />
                  )}
                </div>

                {/* Thông tin sự kiện */}
                <div className="p-4">
                  <p className="text-[10px] font-bold text-[#E94325]">
                    {event.type}
                  </p>

                  <h3 className="mt-1 min-h-[42px] text-sm font-bold leading-5 transition group-hover:text-[#E94325]">
                    {event.title}
                  </h3>

                  <p className="mt-2 text-[11px] text-gray-500">
                    {event.date} · {event.city}
                  </p>

                  <div className="mt-3 flex items-center justify-between gap-2">
                    <p className="text-sm font-bold">
                      from {event.price}
                    </p>

                    <span
                      className={`whitespace-nowrap rounded-full px-2 py-1 text-[9px] font-medium ${
                        event.status === 'Selling fast' ||
                        event.status === 'Few seats left'
                          ? 'bg-[#FFF0DB] text-[#A65B00]'
                          : 'bg-[#E4F4E9] text-[#287548]'
                      }`}
                    >
                      {event.status}
                    </span>
                  </div>
                </div>
              </Link>
            ))}
          </div>

          {/* Không có sự kiện */}
          {filteredEvents.length === 0 && (
            <div className="py-16 text-center">
              <p className="text-sm text-gray-500">
                No events found in this category.
              </p>

              <button
                type="button"
                onClick={() => {
                  setActiveCategory('All');
                  setSelectedCity('All');
                  setSelectedDate('All');
                }}
                className="mt-3 text-sm font-semibold text-[#E94325] hover:underline"
              >
                Clear filters
              </button>
            </div>
          )}
        </div>
      </section>
         {/* =========================================
          3. BOOKING STEPS
      ========================================= */}

      <section className="bg-[#F7F5EF] px-6 pb-12 pt-2 text-[#171717] md:pb-16">
        <div className="mx-auto max-w-[1240px]">

          <h2 className="mb-6 text-2xl font-bold tracking-tight">
            Your seat, in under two minutes
          </h2>

          <div className="grid grid-cols-1 gap-4 md:grid-cols-3">

            {/* Bước 1 */}
            <div className="rounded-2xl border border-[#E5E2D9] bg-white p-5 shadow-sm transition duration-300 hover:-translate-y-1 hover:shadow-md">

              <div className="mb-4 flex size-10 items-center justify-center rounded-xl bg-[#171717] text-sm font-bold text-white">
                1
              </div>

              <h3 className="mb-2 text-sm font-bold">
                Pick from the live seat map
              </h3>

              <p className="text-xs leading-5 text-gray-600">
                Zones, rows and tiers are drawn to scale.
                Available, held and sold seats are always marked.
              </p>

            </div>

            {/* Bước 2 */}
            <div className="rounded-2xl border border-[#E5E2D9] bg-white p-5 shadow-sm transition duration-300 hover:-translate-y-1 hover:shadow-md">

              <div className="mb-4 flex size-10 items-center justify-center rounded-xl bg-[#171717] text-sm font-bold text-white">
                2
              </div>

              <h3 className="mb-2 text-sm font-bold">
                We hold it for 10 minutes
              </h3>

              <p className="text-xs leading-5 text-gray-600">
                A visible countdown keeps your seats safe
                while you pay with VietQR from any banking app.
              </p>

            </div>

            {/* Bước 3 */}
            <div className="rounded-2xl border border-[#E5E2D9] bg-white p-5 shadow-sm transition duration-300 hover:-translate-y-1 hover:shadow-md">

              <div className="mb-4 flex size-10 items-center justify-center rounded-xl bg-[#171717] text-sm font-bold text-white">
                3
              </div>

              <h3 className="mb-2 text-sm font-bold">
                Get your QR e-ticket
              </h3>

              <p className="text-xs leading-5 text-gray-600">
                Once your transfer is confirmed, the ticket
                lands in your email and in My tickets.
              </p>

            </div>

          </div>
        </div>
      </section>
    </main>


  </>
  );
}

Component.displayName = 'HomePage';
