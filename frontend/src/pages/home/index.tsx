
import { useState } from 'react';
import { Link } from 'react-router';
import { ArrowRight } from 'lucide-react';
import EventCard from '@/components/organisms/event-card';
import { paths } from '@/routes/paths';
import { categories, events } from './eventMock';

export default function HomePage () {
  const [activeCategory, setActiveCategory] = useState('All');
  const [selectedCity, setSelectedCity] = useState('All');
  const [selectedDate, setSelectedDate] = useState('All');

  const filteredEvents = events.filter((event) => {
    const matchesCategory =
      activeCategory === 'All' || event.category === activeCategory;

    const matchesCity =
      selectedCity === 'All' || event.city === selectedCity;

    const matchesDate =
  selectedDate === 'All' || event.date.includes(selectedDate);

    return matchesCategory && matchesCity && matchesDate;
  });

  return (

    <main>
      {/* HERO SECTION */}
      <section className="bg-[#111111] px-6 py-12 text-white md:py-16">
        <div className="mx-auto grid max-w-310 items-center gap-10 lg:grid-cols-2">

          {/* Nội dung giới thiệu */}
          <div className="flex flex-col items-start">
            <p className="mb-4 text-[11px] font-bold uppercase tracking-[0.18em] text-[#FF6748]">
              Featured · Sat 20 Feb 2027
            </p>

            <h1 className="max-w-145 text-5xl font-bold leading-[1.05] tracking-tight md:text-6xl">
              Discover
              <br />
              Your Moments.
            </h1>

            <p className="mt-5 max-w-105 text-sm leading-6 text-gray-300">
              Concerts, live shows and workshops across Vietnam.
              See exactly where you will sit before you pay.
            </p>

            <div className="mt-6 flex flex-wrap gap-3">
              <Link
                to={paths.events.detail(1)}
                className="inline-flex items-center gap-2 rounded-xl bg-[#E94325] px-5 py-3 text-sm font-semibold transition hover:bg-[#FF5A38]"
              >
                Choose your seat
                <ArrowRight size={16} />
              </Link>

              <button
                type="button"
                onClick={() => {
                  document
                    .getElementById('happening-soon')
                    ?.scrollIntoView({ behavior: 'smooth' });
                }}
                className="rounded-xl border border-white/30 px-5 py-3 text-sm font-semibold transition hover:bg-white/10">
                  Browse all events
              </button>
            </div>
          </div>

          {/* Banner sự kiện nổi bật */}
          <div className="relative mx-auto w-full max-w-140">
            <div className="relative flex aspect-[1.3/1] items-center justify-center overflow-hidden rounded-[28px] bg-[#FF6845]">

              {/* Hình trang trí */}
              <div className="absolute left-[7%] top-[16%] flex flex-col gap-2">
                <span className="h-0.75 w-12 rounded-full bg-[#171717]" />
                <span className="h-0.75 w-9 rounded-full bg-[#171717]" />
                <span className="h-0.75 w-12 rounded-full bg-[#171717]" />
              </div>

              {/* Vòng tròn nghệ thuật */}
              <div className="relative flex aspect-square w-[58%] items-center justify-center rounded-full border border-white/70">
                <div className="absolute inset-[8%] rounded-full border border-dashed border-[#171717]" />

                <div className="flex size-[72%] items-center justify-center rounded-full bg-[#111111]" />

                <span className="absolute left-[12%] top-[30%] h-[18%] w-1.25 rotate-20 rounded-full bg-white" />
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

      {/* HAPPENING SOON */}
      <section
        id="happening-soon"
        className="bg-[#F7F5EF] px-6 py-10 text-[#171717] md:py-12"
      >
        <div className="mx-auto max-w-310">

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
              <EventCard
                key={event.id}
                event={event}
                type="default"
              />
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
         {/* 3. BOOKING STEPS */}

      <section className="bg-[#F7F5EF] px-6 pb-12 pt-2 text-[#171717] md:pb-16">
        <div className="mx-auto max-w-310">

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



  );
}


