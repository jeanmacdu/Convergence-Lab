"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";

const NAV_LINKS = [
  { href: "/", label: "Accueil" },
  { href: "/webtoon", label: "Webtoon" },
  { href: "/animation", label: "Animation" },
] as const;

export function Navbar() {
  const pathname = usePathname();
  const isWebtoon = pathname.startsWith("/webtoon");

  const [menuOpen, setMenuOpen] = useState(false);
  const [hiddenOnMobile, setHiddenOnMobile] = useState(false);
  const lastScrollY = useRef(0);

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
      className={`sticky top-0 z-50 border-b border-slate bg-obsidian/95 backdrop-blur-md transition-transform duration-300 ease-out md:translate-y-0 ${
        shouldHideMobile ? "-translate-y-full" : "translate-y-0"
      }`}
    >
      <div className="mx-auto flex max-w-[1280px] items-center justify-between gap-4 px-4 py-3.5 sm:px-8">
        {/* Identité */}
        <Link
          href="/"
          onClick={handleNavClick}
          className="flex flex-col leading-none transition-opacity hover:opacity-90"
        >
          <span className="font-display text-[26px] font-extrabold tracking-[0.02em] text-bone uppercase sm:text-[30px]">
            Sam <span className="text-amber">&amp;</span> Inès
          </span>
          <span className="mt-1 font-mono text-[11px] tracking-[0.12em] text-steel uppercase">
            La boucle temporelle
          </span>
        </Link>

        {/* Navigation desktop */}
        <nav
          aria-label="Navigation principale"
          className="hidden items-center gap-7 font-display text-[18px] font-bold tracking-[0.06em] uppercase md:flex"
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
                className={`transition-colors ${
                  isActive ? "text-amber" : "text-bone hover:text-amber"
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
            className="clip-btn inline-flex min-h-[44px] items-center bg-amber px-7 font-display text-[18px] font-bold tracking-[0.06em] text-obsidian uppercase transition-[filter] hover:brightness-110"
          >
            Jouer
          </Link>
        </nav>

        {/* Bouton menu mobile */}
        <button
          type="button"
          onClick={() => setMenuOpen((prev) => !prev)}
          aria-expanded={menuOpen}
          aria-label={menuOpen ? "Fermer le menu" : "Ouvrir le menu"}
          className="inline-flex h-10 w-10 items-center justify-center rounded border border-border-key bg-charcoal text-bone transition-colors hover:border-amber md:hidden"
        >
          <svg
            viewBox="0 0 24 24"
            className="h-5 w-5"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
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
          className="border-t border-slate bg-charcoal px-4 py-3 md:hidden"
        >
          <ul className="flex flex-col gap-2 font-display text-lg font-bold tracking-[0.06em] uppercase">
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
                    className={`block px-3 py-2 transition-colors ${
                      isActive
                        ? "border-l-[3px] border-amber bg-obsidian text-amber"
                        : "text-bone hover:text-amber"
                    }`}
                  >
                    {item.label}
                  </Link>
                </li>
              );
            })}
            <li className="pt-1">
              <Link
                href="/game"
                onClick={handleNavClick}
                aria-current={pathname.startsWith("/game") ? "page" : undefined}
                className="clip-btn flex min-h-[44px] w-full items-center justify-center bg-amber text-obsidian transition-[filter] hover:brightness-110"
              >
                Jouer (/game)
              </Link>
            </li>
          </ul>
        </nav>
      )}
    </header>
  );
}
