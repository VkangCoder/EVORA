import { ChevronDown, Search } from 'lucide-react';
import { useLayoutEffect, useRef, useState } from 'react';
import { Link } from 'react-router';

import evoraLogo from '@/assets/evora-2-sunrise-icon.svg';
import { Button } from '@/components/ui/button';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuLabel,
  DropdownMenuRadioGroup,
  DropdownMenuRadioItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { Input } from '@/components/ui/input';
import { paths } from '@/routes/paths';

const categories = ['Concerts', 'Live shows', 'Workshops'];

const locations = ['TP. Hồ Chí Minh', 'Hà Nội', 'Đà Nẵng', 'Cần Thơ'];

export default function Header() {
  const [activeCategory, setActiveCategory] = useState('Concerts');

  const [indicator, setIndicator] = useState({
    left: 0,
    width: 0,
  });

  const [selectedLocation, setSelectedLocation] = useState('TP. Hồ Chí Minh');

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
      <div className="mx-auto flex min-h-19.5 max-w-360 items-center justify-between gap-6 px-6">
        {/* Logo EVORA */}
        <Link
          to={paths.home}
          className="flex shrink-0 items-center gap-3"
          aria-label="EVORA - Trang chủ"
        >
          <img src={evoraLogo} alt="EVORA logo" className="h-10 w-auto object-contain" />

          <span className="text-2xl font-semibold tracking-[0.3em]">EVORA</span>
        </Link>

        {/* Danh mục và gạch cam */}
        <nav
          ref={navRef}
          className="relative hidden h-19.5 items-center gap-8 lg:flex"
          onMouseLeave={() => moveIndicator(activeCategory)}
        >
          {categories.map((category) => (
            <Button
              key={category}
              ref={(element) => {
                buttonRefs.current[category] = element;
              }}
              variant="ghost"
              size="lg"
              onMouseEnter={() => moveIndicator(category)}
              onClick={() => {
                setActiveCategory(category);
                moveIndicator(category);
              }}
              className={`h-full rounded-none px-0 hover:bg-transparent ${
                activeCategory === category
                  ? 'text-white hover:text-white'
                  : 'text-gray-400 hover:text-white'
              }`}
            >
              {category}
            </Button>
          ))}

          {/* Gạch cam trượt theo chuột */}
          <span
            className="pointer-events-none absolute bottom-0 h-0.75 rounded-full bg-[#F04B2E] transition-all duration-300 ease-in-out"
            style={{
              left: `${indicator.left}px`,
              width: `${indicator.width}px`,
            }}
          />
        </nav>

        {/* Ô tìm kiếm */}
        <div className="relative hidden w-125 shrink-0 lg:block">
          <Search
            size={18}
            className="pointer-events-none absolute left-5 top-1/2 -translate-y-1/2 text-gray-400"
          />

          <Input
            type="search"
            placeholder="Search events, artists, venues"
            aria-label="Search events, artists, venues"
            className="h-11.5 rounded-full border-white/15 bg-[#202024] pl-13 text-white placeholder:text-gray-500 focus-visible:border-[#F04B2E]"
          />
        </div>

        {/* Dropdown địa điểm */}
        <DropdownMenu>
          <DropdownMenuTrigger asChild>
            <Button
              variant="outline"
              className="hidden h-11.5 w-41 shrink-0 justify-between rounded-full border-white/20 bg-transparent text-white hover:bg-white/10 hover:text-white md:flex"
            >
              <span className="truncate">{selectedLocation}</span>

              <ChevronDown size={14} className="shrink-0 transition-transform duration-200" />
            </Button>
          </DropdownMenuTrigger>

          <DropdownMenuContent align="end" className="w-41">
            <DropdownMenuLabel>Chọn địa điểm</DropdownMenuLabel>

            <DropdownMenuRadioGroup value={selectedLocation} onValueChange={setSelectedLocation}>
              {locations.map((location) => (
                <DropdownMenuRadioItem key={location} value={location}>
                  {location}
                </DropdownMenuRadioItem>
              ))}
            </DropdownMenuRadioGroup>
          </DropdownMenuContent>
        </DropdownMenu>

        {/* Tài khoản */}
        <div className="flex shrink-0 items-center gap-5">
          <Button
            asChild
            variant="link"
            className="hidden px-0 text-white hover:text-[#F04B2E] sm:inline-flex"
          >
            <Link to={paths.myTickets}>My tickets</Link>
          </Button>

          <Button
            asChild
            className="h-11.5 rounded-full bg-[#E94325] px-6 font-semibold text-white hover:bg-[#FF5A38]"
          >
            <Link to={paths.login}>Sign In</Link>
          </Button>
        </div>
      </div>
    </header>
  );
}
