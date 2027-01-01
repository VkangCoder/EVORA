import {
  BadgeCheck,
  CalendarPlus,
  LayoutDashboard,
  MapPin,
  Receipt,
  ScanLine,
} from 'lucide-react';
import { NavLink } from 'react-router';

import evoraLogo from '@/assets/evora-2-sunrise-icon.svg';
import { paths } from '@/routes/paths';

const navItems = [
  { label: 'Tổng quan', to: paths.cms.overview, icon: LayoutDashboard, end: true },
  { label: 'Tạo sự kiện', to: paths.cms.events.new, icon: CalendarPlus },
  { label: 'Tạo địa điểm', to: paths.cms.venues.new, icon: MapPin },
  { label: 'Đơn hàng', to: paths.cms.orders, icon: Receipt },
  { label: 'Duyệt sự kiện', to: paths.cms.approvals, icon: BadgeCheck },
  { label: 'Soát vé', to: paths.cms.checkin, icon: ScanLine },
];

export default function Sidebar() {
  return (
    <aside className="sticky top-0 hidden h-screen w-64 shrink-0 flex-col border-r border-white/10 bg-[#111111] text-white lg:flex">
      {/* Logo */}
      <NavLink
        to={paths.home}
        className="flex min-h-19.5 items-center gap-3 border-b border-white/10 px-6"
        aria-label="EVORA - Trang chủ"
      >
        <img src={evoraLogo} alt="EVORA logo" className="h-8 w-auto object-contain" />

        <span className="text-lg font-semibold tracking-[0.25em]">EVORA</span>
      </NavLink>

      {/* Điều hướng */}
      <nav className="flex flex-1 flex-col gap-1 overflow-y-auto p-4">
        <p className="px-3 pb-2 text-xs font-semibold uppercase tracking-[0.15em] text-white/40">
          Quản lý
        </p>

        {navItems.map(({ label, to, icon: Icon, end }) => (
          <NavLink
            key={to}
            to={to}
            end={end}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition ${
                isActive ? 'bg-[#E94325] text-white' : 'text-white/60 hover:bg-white/10 hover:text-white'
              }`
            }
          >
            <Icon size={18} className="shrink-0" />

            <span className="truncate">{label}</span>
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}
