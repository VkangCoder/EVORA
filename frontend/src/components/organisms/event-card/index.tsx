
import { Link } from 'react-router';

import {
  Card,
  CardContent,
} from '@/components/ui/card';

import { paths } from '@/routes/paths';

import type { EventCardProps } from './types';

export default function EventCard({
  event,
  type = 'default',
  className = '',
}: EventCardProps) {
  const isFeatured = type === 'featured';
  const isCompact = type === 'compact';

  const renderArtwork = () => {
    switch (event.artwork) {
      case 'circle':
        return (
          <div className="relative flex aspect-square w-[52%] items-center justify-center rounded-full border border-white">
            <div className="absolute inset-[10%] rounded-full border border-dotted border-[#171717]" />
            <div className="size-[70%] rounded-full bg-[#111111]" />
            <span className="absolute left-[10%] top-[28%] h-[20%] w-1 rotate-12 rounded-full bg-white" />
          </div>
        );

      case 'music':
        return (
          <div className="flex h-[55%] items-end gap-3">
            <span className="h-[55%] w-3 rounded-full bg-[#FFE8A3]" />
            <span className="h-[90%] w-3 rounded-full bg-[#FFE8A3]" />
            <span className="h-[75%] w-3 rounded-full bg-[#FFE8A3]" />
            <span className="h-full w-3 rounded-full bg-[#FFE8A3]" />
            <span className="h-[60%] w-3 rounded-full bg-[#FFE8A3]" />
          </div>
        );

      case 'pottery':
        return (
          <div className="relative flex flex-col items-center">
            <div className="mb-3 h-5 w-12 rounded-md bg-[#F9E6CA]" />
            <div className="flex h-20 w-20 items-center justify-center rounded-t-full border-[5px] border-b-0 border-[#FFF2DB]">
              <div className="h-10 w-10 rounded-t-full border-4 border-b-0 border-[#FFF2DB]" />
            </div>
          </div>
        );

      case 'chat':
        return (
          <div className="relative flex h-16 w-[70%] items-center justify-center gap-3 rounded-xl bg-[#FFE04E]">
            <span className="size-2 rounded-full bg-[#087C72]" />
            <span className="size-2 rounded-full bg-[#087C72]" />
            <span className="size-2 rounded-full bg-[#087C72]" />
            <div className="absolute -bottom-4 left-6 size-0 border-x-12 border-t-16 border-x-transparent border-t-[#FFE04E]" />
          </div>
        );

      default:
        return null;
    }
  };

  const artworkClass = isFeatured
    ? 'aspect-[1.35/1] md:w-1/2 md:aspect-auto'
    : isCompact
      ? 'aspect-[1.5/1]'
      : 'aspect-[1.35/1]';

  const cardClass = isFeatured
    ? 'md:flex-row'
    : 'flex-col';

  return (
    <Link
      to={paths.events.detail(String(event.id))}
      className={`group block ${className}`}
    >
      <Card
        className={`h-full overflow-hidden border border-[#E5E2D9] bg-white p-0 shadow-sm transition duration-300 hover:-translate-y-1 hover:shadow-lg ${cardClass}`}
      >
        {/* Artwork */}
        <div
          className={`relative flex shrink-0 items-center justify-center overflow-hidden ${event.color} ${artworkClass}`}
        >
          {renderArtwork()}

          {event.id === 2 && (
            <span className="absolute right-[10%] top-[12%] size-4 rounded-full bg-[#FF6845]" />
          )}
        </div>

        {/* Event information */}
        <CardContent className={`flex flex-1 flex-col p-4 ${isCompact ? 'gap-1' : ''}`}>
          <p className="text-[10px] font-bold text-[#E94325]">
            {event.type}
          </p>

          <h3
            className={`mt-1 font-bold leading-5 transition group-hover:text-[#E94325] ${
              isCompact ? 'text-xs' : 'min-h-10.5 text-sm'
            }`}
          >
            {event.title}
          </h3>

          <p className="mt-2 text-[11px] text-gray-500">
            {event.date} · {event.city}
          </p>

          <div className="mt-auto flex items-center justify-between gap-2 pt-3">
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
        </CardContent>
      </Card>
    </Link>
  );
}
