import { Bell, UserRound } from 'lucide-react';
import { Link } from 'react-router';

import { Button } from '@/components/ui/button';
import { paths } from '@/routes/paths';

export default function Topbar() {
  return (
    <header className="sticky top-0 z-40 flex min-h-19.5 items-center justify-between gap-4 border-b border-white/10 bg-[#111111] px-6 text-white">
      <Button asChild variant="link" className="px-0 text-base font-semibold text-white lg:text-lg">
        <Link to={paths.cms.overview}>Trang quản lý doanh nghiệp</Link>
      </Button>

      <div className="flex shrink-0 items-center gap-3">
        <Button
          variant="outline"
          size="icon-lg"
          aria-label="Thông báo"
          className="rounded-full border-white/15 bg-transparent text-white/65 hover:border-[#E94325] hover:bg-transparent hover:text-white"
        >
          <Bell />
        </Button>

        <Button
          variant="outline"
          size="icon-lg"
          aria-label="Tài khoản"
          className="rounded-full border-white/15 bg-transparent text-white/65 hover:border-[#E94325] hover:bg-transparent hover:text-white"
        >
          <UserRound />
        </Button>
      </div>
    </header>
  );
}
