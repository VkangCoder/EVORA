
import type { Event } from '@/components/organisms/event-card/types';

export const events: Event[] = [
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

export const categories = ['All', 'Music', 'Live shows', 'Workshops'];
