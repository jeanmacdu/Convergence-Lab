"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";

const NAV_LINKS = [
  { href: "/", label: "Accueil" },
  { href: "/webtoon", label: "Webtoon" },
  { href: "/animation", label: "Animation" },
] as const;

function pad2(n: number): string {
  return String(n).padStart(2, "0");
}

function getCountdownText(now: Date): string {
  const target = new Date(now);
  target.setHours(16, 0, 0, 0);
  if (now >= target) {
    target.setDate(target.getDate() + 1);
  }
  const seconds = Math.floor((target.getTime() - now.getTime()) / 1000);
  const h = Math.floor(seconds / 3600);
  const m = Math.floor(seconds / 60) % 60;
  const s = seconds % 60;
  return `${pad2(h)}:${pad2(m)}:${pad2(s)}`;
}

export function Navbar() {
  const pathname = usePathname();
  const isWebtoon = pathname.startsWith("/webtoon");

  const [menuOpen, setMenuOpen] = useState(false);
  const [hiddenOnMobile, setHiddenOnMobile] = useState(false);
  const [countdown, setCountdown] = useState("--:--:--");
  const lastScrollY = useRef(0);

  useEffect(() => {
    const update = () => setCountdown(getCountdownText(new Date()));
    update();
    const timer = setInterval(update, 1000);
    return () => clearInterval(timer);
  }, []);

  useEffect(() => {
    lastScrollY.current = window.scrollY;

    if (!isWebtoon) return;

    const handleScroll = () => {
      const currentY = window.scrollY;
      const delta = currentY - lastScrollY.current;

      if (currentY <= 24) {
        setHiddenOnMobile(false);
      } else if (delta > 6) {
        setHiddenOnMobile(true);
      } else if (delta < -6) {
        setHiddenOnMobile(false);
      }

      lastScrollY.current = currentY;
    };

    const handlePopState = () => {
      setHiddenOnMobile(false);
    };

    window.addEventListener("scroll", handleScroll, { passive: true });
    window.addEventListener("popstate", handlePopState);
    return () => {
      window.removeEventListener("scroll", handleScroll);
      window.removeEventListener("popstate", handlePopState);
    };
  }, [isWebtoon]);

  const shouldHideMobile = isWebtoon && hiddenOnMobile && !menuOpen;

  const handleNavClick = () => {
    setMenuOpen(false);
    setHiddenOnMobile(false);
  };

  return (
    <header
      className={`sticky top-0 z-50 border-b border-[var(--filet-doux)] bg-nuit/75 backdrop-blur-xl transition-transform duration-300 ease-out md:translate-y-0 ${
        shouldHideMobile ? "-translate-y-full" : "translate-y-0"
      }`}
    >
      <div className="mx-auto flex h-16 max-w-[1360px] items-center justify-between gap-6 px-4 sm:px-8">
        {/* Identité minimaliste */}
        <Link
          href="/"
          onClick={handleNavClick}
          className="flex items-center gap-3 transition-opacity hover:opacity-90"
        >
          <img
            src="/images/sceau.webp"
            alt=""
            width={28}
            height={28}
            className="h-7 w-7 shrink-0 object-contain"
          />
          <span className="font-display text-base font-extrabold tracking-[0.14em] text-ivoire uppercase sm:text-[17px]">
            Echoes of Love
          </span>
        </Link>

        {/* Horloge discrète de boucle (desktop large) */}
        <div className="hidden items-center gap-2.5 text-[10.5px] font-medium tracking-[0.22em] text-[var(--ivoire-46)] uppercase lg:flex">
          <span
            aria-hidden="true"
            className="animate-pouls h-1.5 w-1.5 rounded-full bg-braise"
          />
          <span>16:00 dans</span>
          <span className="font-serif text-[13px] tracking-[0.06em] text-braise2 tabular-nums">
            {countdown}
          </span>
        </div>

        {/* Navigation desktop */}
        <nav
          aria-label="Navigation principale"
          className="hidden items-center gap-7 text-[11px] font-semibold tracking-[0.2em] uppercase md:flex"
        >
          {NAV_LINKS.map((item) => {
            const isActive =
              item.href === "/"
                ? pathname === "/"
                : pathname.startsWith(item.href);

            return (
              <Link
                key={item.href}
                href={item.href}
                onClick={handleNavClick}
                aria-current={isActive ? "page" : undefined}
                className={`relative py-1 transition-colors ${
                  isActive
                    ? "text-ivoire after:absolute after:right-0 after:bottom-0 after:left-0 after:h-[1px] after:bg-braise"
                    : "text-[var(--ivoire-46)] hover:text-ivoire"
                }`}
              >
                {item.label}
              </Link>
            );
          })}

          <Link
            href="/game"
            onClick={handleNavClick}
            aria-current={pathname.startsWith("/game") ? "page" : undefined}
            className="inline-flex h-9 items-center gap-2 rounded-[2px] bg-braise px-4 text-[11px] font-semibold tracking-[0.2em] text-nuit uppercase transition-colors hover:bg-braise2"
          >
            <span>Jouer</span>
            <span aria-hidden="true">→</span>
          </Link>
        </nav>

        {/* Bouton menu mobile */}
        <button
          type="button"
          onClick={() => setMenuOpen((prev) => !prev)}
          aria-expanded={menuOpen}
          aria-label={menuOpen ? "Fermer le menu" : "Ouvrir le menu"}
          className="inline-flex h-9 w-9 items-center justify-center rounded-[2px] border border-[var(--filet-doux)] text-ivoire transition-colors hover:border-braise md:hidden"
        >
          <svg
            viewBox="0 0 24 24"
            className="h-4 w-4"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.8"
            strokeLinecap="square"
          >
            {menuOpen ? (
              <path d="M6 6L18 18M6 18L18 6" />
            ) : (
              <path d="M4 7H20M4 12H20M4 17H20" />
            )}
          </svg>
        </button>
      </div>

      {/* Menu mobile */}
      {menuOpen && (
        <nav
          aria-label="Navigation mobile"
          className="border-t border-[var(--filet-doux)] bg-nuit/95 px-4 py-4 backdrop-blur-xl md:hidden"
        >
          <ul className="flex flex-col gap-1 text-[11px] font-semibold tracking-[0.22em] uppercase">
            {NAV_LINKS.map((item) => {
              const isActive =
                item.href === "/"
                  ? pathname === "/"
                  : pathname.startsWith(item.href);

              return (
                <li key={item.href}>
                  <Link
                    href={item.href}
                    onClick={handleNavClick}
                    aria-current={isActive ? "page" : undefined}
                    className={`block px-3 py-2.5 transition-colors ${
                      isActive
                        ? "border-l-2 border-braise text-braise2"
                        : "text-[var(--ivoire-74)] hover:text-ivoire"
                    }`}
                  >
                    {item.label}
                  </Link>
                </li>
              );
            })}
            <li className="pt-2">
              <Link
                href="/game"
                onClick={handleNavClick}
                aria-current={pathname.startsWith("/game") ? "page" : undefined}
                className="flex h-10 w-full items-center justify-center rounded-[2px] bg-braise text-nuit transition-colors hover:bg-braise2"
              >
                Jouer →
              </Link>
            </li>
          </ul>
        </nav>
      )}
    </header>
  );
}
