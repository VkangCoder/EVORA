
import { useLayoutEffect, useRef, useState } from 'react';
import { Link } from 'react-router';
import { ChevronDown, Search } from 'lucide-react';
import evoraLogo from '@/assets/evora-2-sunrise-icon.svg';
import { paths } from '@/routes/paths';

const categories = ['Concerts', 'Live shows', 'Workshops'];

const locations = [
  'TP. Hồ Chí Minh',
  'Hà Nội',
  'Đà Nẵng',
  'Cần Thơ',
];

export default function AppHeader() {
  const [activeCategory, setActiveCategory] = useState('Concerts');

  const [indicator, setIndicator] = useState({
    left: 0,
    width: 0,
  });

  const [selectedLocation, setSelectedLocation] =
    useState('TP. Hồ Chí Minh');

  const [isLocationOpen, setIsLocationOpen] = useState(false);

  const navRef = useRef<HTMLElement>(null);

  const buttonRefs = useRef<Record<string, HTMLButtonElement | null>>({});

  // Tính toán vị trí và chiều rộng của gạch cam
  const moveIndicator = (category: string) => {
    const button = buttonRefs.current[category];

    if (!button) return;

    setIndicator({
      left: button.offsetLeft,
      width: button.offsetWidth,
    });
  };

  // Đặt gạch cam dưới mục mặc định khi trang tải
  useLayoutEffect(() => {
    moveIndicator(activeCategory);

    const handleResize = () => {
      moveIndicator(activeCategory);
    };

    window.addEventListener('resize', handleResize);

    return () => {
      window.removeEventListener('resize', handleResize);
    };
  }, [activeCategory]);

  return (
    <header className="sticky top-0 z-50 border-b border-white/10 bg-[#111111] text-white">
      <div className="mx-auto flex min-h-[78px] max-w-[1440px] items-center justify-between gap-6 px-6">

       {/* Logo EVORA */}
        <Link
            to={paths.home}
            className="flex shrink-0 items-center gap-3"
            aria-label="EVORA - Trang chủ"
          >
            <img
              src={evoraLogo}
              alt="EVORA logo"
              className="h-10 w-auto object-contain"
            />

            <span className="text-2xl font-semibold tracking-[0.3em]">
              EVORA
            </span>
          </Link>

        {/* Danh mục và gạch cam */}
        <nav
          ref={navRef}
          className="relative hidden h-[78px] items-center gap-8 lg:flex"
          onMouseLeave={() => moveIndicator(activeCategory)}
        >
          {categories.map((category) => (
            <button
              key={category}
              ref={(element) => {
                buttonRefs.current[category] = element;
              }}
              type="button"
              onMouseEnter={() => moveIndicator(category)}
              onClick={() => {
                setActiveCategory(category);
                moveIndicator(category);
              }}
              className={`relative h-full whitespace-nowrap text-sm font-medium transition-colors duration-200 ${
                activeCategory === category
                  ? 'text-white'
                  : 'text-gray-400 hover:text-white'
              }`}
            >
              {category}
            </button>
          ))}

          {/* Gạch cam trượt theo chuột */}
          <span
            className="pointer-events-none absolute bottom-0 h-[3px] rounded-full bg-[#F04B2E] transition-all duration-300 ease-in-out"
            style={{
              left: `${indicator.left}px`,
              width: `${indicator.width}px`,
            }}
          />
        </nav>

        {/* Ô tìm kiếm */}
        <div className="hidden h-[46px] w-[500px] shrink-0 items-center gap-3 rounded-full border border-white/15 bg-[#202024] px-5 lg:flex">
          <Search size={18} className="shrink-0 text-gray-400" />

          <input
            type="search"
            placeholder="Search events, artists, venues"
            aria-label="Search events, artists, venues"
            className="min-w-0 flex-1 bg-transparent text-sm text-white outline-none placeholder:text-gray-500"
          />
        </div>

        {/* Dropdown địa điểm */}
        <div className="relative hidden h-[46px] w-[164px] shrink-0 md:block">
          <button
            type="button"
            onClick={() => setIsLocationOpen((prev) => !prev)}
            aria-expanded={isLocationOpen}
            className="flex h-full w-full items-center justify-between gap-2 overflow-hidden rounded-full border border-white/20 px-4 text-sm font-medium transition hover:bg-white/10"
          >
            <span className="truncate">{selectedLocation}</span>

            <ChevronDown
              size={14}
              className={`shrink-0 transition-transform duration-200 ${
                isLocationOpen ? 'rotate-180' : ''
              }`}
            />
          </button>

          {isLocationOpen && (
            <div className="absolute right-0 top-full z-50 mt-2 w-full overflow-hidden rounded-xl border border-white/10 bg-[#1c1c1c] p-2 shadow-xl">
              <p className="px-3 py-2 text-xs text-gray-400">
                CHỌN ĐỊA ĐIỂM
              </p>

              {locations.map((location) => (
                <button
                  key={location}
                  type="button"
                  onClick={() => {
                    setSelectedLocation(location);
                    setIsLocationOpen(false);
                  }}
                  className={`w-full truncate rounded-lg px-3 py-2.5 text-left text-sm transition hover:bg-white/10 ${
                    selectedLocation === location
                      ? 'bg-white/10 text-[#F04B2E]'
                      : 'text-white'
                  }`}
                >
                  {location}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Tài khoản */}
        <div className="flex shrink-0 items-center gap-5">
          <Link
            to={paths.myTickets}
            className="hidden text-sm font-medium transition hover:text-[#F04B2E] sm:block"
          >
            My tickets
          </Link>

          <Link
            to={paths.login}
            className="rounded-full bg-[#E94325] px-6 py-3 text-sm font-semibold transition hover:bg-[#FF5A38]"
          >
            Sign In
          </Link>
        </div>
      </div>
    </header>
  );
}
