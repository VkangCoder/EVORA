
import { paths } from '@/routes/paths';
import {
  ArrowUpRight,
  Globe,
  Mail,

} from 'lucide-react';
import { Link } from 'react-router';
import evoraLogo from '@/assets/evora-2-sunrise-lockup-reversed.svg';

const footerLinks = {
  discover: [
    { label: 'Home', to: paths.home },
    { label: 'My tickets', to: paths.myTickets },
  ],
  support: [
    { label: 'Help centre', href: 'mailto:support@evora.vn' },
    { label: 'Contact us', href: 'mailto:hello@evora.vn' },
  ],
  legal: [
    { label: 'Terms of service', href: '#' },
    { label: 'Privacy policy', href: '#' },
  ],
};
export default function AppFooter() {
  return (
    <footer className="w-full bg-[#111111] px-6 pb-6 pt-12 text-white md:px-10 md:pt-16 xl:px-16">
      <div className="mx-auto w-full max-w-none">

        {/* Main footer content */}
        <div className="grid gap-10 border-b border-white/15 pb-10 md:grid-cols-2 lg:grid-cols-[1.5fr_1fr_1fr_1fr]">

          {/* Brand */}
          <div>
            <Link
              to={paths.home}
              className="inline-flex items-center gap-2"
              aria-label="EVORA home"
            >
              <img
              src={evoraLogo}
              alt="EVORA logo"
              className="h-15 w-auto object-contain"
            />
            </Link>

            <p className="mt-5 max-w-75 text-sm leading-6 text-white/55">
              Every event has a moment worth remembering.
              Discover events, choose your seat and make
              your next memory with EVORA.
            </p>

            {/* Social links */}
            <div className="mt-5 flex items-center gap-3">
              <a
                href="https://www.facebook.com/"
                target="_blank"
                rel="noreferrer"
                aria-label="Facebook"
                className="flex size-9 items-center justify-center rounded-full border border-white/20 text-white/65 transition hover:border-[#E94325] hover:bg-[#E94325] hover:text-white"
              >
                <span className="text-lg font-bold">f</span>
              </a>

              <a
                href="https://www.instagram.com/"
                target="_blank"
                rel="noreferrer"
                aria-label="Instagram"
                className="flex size-9 items-center justify-center rounded-full border border-white/20 text-white/65 transition hover:border-[#E94325] hover:bg-[#E94325] hover:text-white"
              >
                <Globe size={17} />
              </a>

              <a
                href="mailto:hello@evora.vn"
                aria-label="Email"
                className="flex size-9 items-center justify-center rounded-full border border-white/20 text-white/65 transition hover:border-[#E94325] hover:bg-[#E94325] hover:text-white"
              >
                <Mail size={17} />
              </a>
            </div>
          </div>

          {/* Discover */}
          <div>
            <h3 className="mb-5 text-xs font-bold uppercase tracking-[0.15em] text-white">
              Discover
            </h3>

            <ul className="space-y-3">
              {footerLinks.discover.map((item) => (
                <li key={item.label}>
                  <Link
                    to={item.to}
                    className="text-sm text-white/55 transition hover:text-[#FF6845]"
                  >
                    {item.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Support */}
          <div>
            <h3 className="mb-5 text-xs font-bold uppercase tracking-[0.15em] text-white">
              Support
            </h3>

            <ul className="space-y-3">
              {footerLinks.support.map((item) => (
                <li key={item.label}>
                  <a
                    href={item.href}
                    className="inline-flex items-center gap-1 text-sm text-white/55 transition hover:text-[#FF6845]"
                  >
                    {item.label}
                    <ArrowUpRight size={13} />
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Legal */}
          <div>
            <h3 className="mb-5 text-xs font-bold uppercase tracking-[0.15em] text-white">
              Legal
            </h3>

            <ul className="space-y-3">
              {footerLinks.legal.map((item) => (
                <li key={item.label}>
                  <a
                    href={item.href}
                    className="text-sm text-white/55 transition hover:text-[#FF6845]"
                  >
                    {item.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>

        </div>

        {/* Bottom footer */}
        <div className="flex flex-col justify-between gap-4 pt-6 text-xs text-white/40 sm:flex-row sm:items-center">
          <p>
            © {new Date().getFullYear()} EVORA. All rights reserved.
          </p>

          <p>
            Made for moments that matter.
          </p>
        </div>

      </div>
    </footer>
  );
}
