"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

export function CorridorShowcase() {
  const [seam, setSeam] = useState(50);

  const cycleMode = () => {
    setSeam((prev) => (prev >= 100 ? 0 : prev <= 0 ? 50 : 100));
  };

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (
        e.key.toLowerCase() === "e" &&
        !e.metaKey &&
        !e.ctrlKey &&
        !e.altKey &&
        !(e.target instanceof HTMLInputElement) &&
        !(e.target instanceof HTMLTextAreaElement)
      ) {
        cycleMode();
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  const toggleLabel =
    seam >= 100
      ? "Passer côté fantôme"
      : seam <= 0
        ? "Voir les deux mondes"
        : "Passer côté humain";

  return (
    <section
      id="top"
      className="clip-hero-bottom relative min-h-[640px] overflow-hidden bg-obsidian lg:h-[720px]"
    >
      {/* COUCHE 1 : MONDE HUMAIN (fond) */}
      <svg
        viewBox="0 0 1440 720"
        preserveAspectRatio="xMidYMid slice"
        className="pointer-events-none absolute inset-0 h-full w-full"
        role="img"
        aria-label="Le couloir du lycée, monde humain"
      >
        <defs>
          <linearGradient id="hWall" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#d9be94" />
            <stop offset="65%" stopColor="#b89463" />
            <stop offset="100%" stopColor="#8e6b43" />
          </linearGradient>
          <linearGradient id="hFloor" x1="0.5" y1="0" x2="0.5" y2="1">
            <stop offset="0%" stopColor="#945b2f" />
            <stop offset="100%" stopColor="#5e3416" />
          </linearGradient>
          <linearGradient id="hSun" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#f3c96b" stopOpacity="0.55" />
            <stop offset="100%" stopColor="#e2a72e" stopOpacity="0" />
          </linearGradient>
        </defs>

        <rect width="1440" height="720" fill="url(#hWall)" />
        <polygon points="510,160 930,160 930,446 510,446" fill="#d9be94" />
        <polygon points="0,0 1440,0 930,160 510,160" fill="#a88b64" />
        <g stroke="#6b4e30" strokeWidth="8">
          <line x1="105" y1="32" x2="1335" y2="32" />
          <line x1="250" y1="78" x2="1190" y2="78" />
          <line x1="368" y1="115" x2="1072" y2="115" />
          <line x1="458" y1="144" x2="982" y2="144" />
        </g>

        {/* Globes suspendus */}
        {[
          { y: 88, r: 22 },
          { y: 132, r: 16 },
          { y: 168, r: 11 },
        ].map((g, i) => (
          <g key={i}>
            <line
              x1="720"
              y1={g.y - 54}
              x2="720"
              y2={g.y - g.r}
              stroke="#0B0C10"
              strokeWidth="2.5"
            />
            <circle cx="720" cy={g.y} r={g.r} fill="#ECE6D8" />
          </g>
        ))}

        {/* Parquet */}
        <polygon points="0,720 1440,720 930,446 510,446" fill="url(#hFloor)" />
        <polygon points="90,625 495,586 630,654 180,706" fill="#E2A72E" opacity="0.34" />
        <polygon points="270,526 540,510 652,550 368,570" fill="#E2A72E" opacity="0.28" />

        {/* Mur gauche + fenêtres ogives */}
        <polygon points="0,0 510,160 510,446 0,720" fill="#c7a97b" />
        <path d="M68,472 L68,232 Q123,126 180,232 L180,446 Z" fill="#ECE6D8" />
        <path d="M252,456 L252,266 Q297,180 342,266 L342,442 Z" fill="#ECE6D8" />
        <path d="M392,445 L392,290 Q425,226 458,290 L458,440 Z" fill="#ECE6D8" />

        {/* Porte sapin + horloge */}
        <path
          d="M645,446 L645,316 Q720,256 795,316 L795,446 Z"
          fill="#1F3A2C"
          stroke="#5E8A6F"
          strokeWidth="3"
        />
        <circle cx="720" cy="235" r="24" fill="#ECE6D8" stroke="#0B0C10" strokeWidth="3" />
        <line x1="720" y1="235" x2="732" y2="241" stroke="#0B0C10" strokeWidth="3" strokeLinecap="round" />
        <line x1="720" y1="235" x2="718" y2="217" stroke="#0B0C10" strokeWidth="2.2" strokeLinecap="round" />

        {/* Casiers côté droit */}
        <polygon points="930,160 1440,0 1440,720 930,446" fill="#b8976a" />
        {[
          { x1: 956, x2: 1012, yTop: 292, yBot: 464, color: "#1F3A2C" },
          { x1: 1014, x2: 1080, yTop: 272, yBot: 496, color: "#E2A72E" },
          { x1: 1082, x2: 1155, yTop: 250, yBot: 534, color: "#8f4a2e" },
          { x1: 1157, x2: 1242, yTop: 224, yBot: 576, color: "#5E8A6F" },
          { x1: 1244, x2: 1338, yTop: 192, yBot: 624, color: "#E2A72E" },
          { x1: 1340, x2: 1440, yTop: 160, yBot: 678, color: "#8f4a2e" },
        ].map((l, idx) => (
          <polygon
            key={idx}
            points={`${l.x1},${l.yTop} ${l.x2},${l.yTop - 22} ${l.x2},${l.yBot} ${l.x1},${l.yBot - 30}`}
            fill={l.color}
            stroke="#0B0C10"
            strokeWidth="2"
          />
        ))}

        {/* Sam & Inès */}
        <g>
          <circle cx="655" cy="452" r="13" fill="#d9b496" />
          <rect x="637" y="468" width="36" height="46" fill="#0B0C10" />
          <rect x="640" y="514" width="13" height="48" fill="#E2A72E" />
          <rect x="657" y="514" width="13" height="48" fill="#E2A72E" />
        </g>
        <g>
          <circle cx="728" cy="458" r="12" fill="#e0bca0" />
          <rect x="711" y="472" width="34" height="42" fill="#0B0C10" />
          <rect x="714" y="514" width="12" height="45" fill="#5E8A6F" />
          <rect x="730" y="514" width="12" height="45" fill="#5E8A6F" />
        </g>

        <polygon points="120,200 700,625 450,695 68,370" fill="url(#hSun)" />
      </svg>

      {/* COUCHE 2 : MONDE FANTÔME (découpé selon seam) */}
      <div
        className="pointer-events-none absolute inset-0 transition-[clip-path] duration-700 ease-[cubic-bezier(.7,0,.2,1)]"
        style={{ clipPath: `inset(0 0 0 ${seam}%)` }}
      >
        <svg
          viewBox="0 0 1440 720"
          preserveAspectRatio="xMidYMid slice"
          className="h-full w-full"
          role="img"
          aria-label="Le même couloir, monde fantôme"
        >
          <defs>
            <linearGradient id="gWall" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#14161D" />
              <stop offset="65%" stopColor="#0B0C10" />
              <stop offset="100%" stopColor="#07080B" />
            </linearGradient>
            <radialGradient id="gCandle" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#F3C96B" stopOpacity="0.85" />
              <stop offset="40%" stopColor="#E2A72E" stopOpacity="0.32" />
              <stop offset="100%" stopColor="#E2A72E" stopOpacity="0" />
            </radialGradient>
            <pattern
              id="gChecker"
              width="64"
              height="42"
              patternUnits="userSpaceOnUse"
            >
              <rect width="64" height="42" fill="#0B0C10" />
              <rect width="32" height="21" fill="#1E2330" />
              <rect x="32" y="21" width="32" height="21" fill="#1E2330" />
            </pattern>
          </defs>

          <rect width="1440" height="720" fill="url(#gWall)" />
          <polygon points="510,160 930,160 930,446 510,446" fill="#14161D" />
          <polygon points="0,0 1440,0 930,160 510,160" fill="#0B0C10" />
          <g stroke="#262935" strokeWidth="7">
            <line x1="105" y1="32" x2="1335" y2="32" />
            <line x1="250" y1="78" x2="1190" y2="78" />
            <line x1="368" y1="115" x2="1072" y2="115" />
            <line x1="458" y1="144" x2="982" y2="144" />
          </g>

          {/* Sol damier */}
          <polygon points="0,720 1440,720 930,446 510,446" fill="url(#gChecker)" />
          <polygon points="90,625 495,586 630,654 180,706" fill="#BFD3EA" opacity="0.16" />
          <polygon points="270,526 540,510 652,550 368,570" fill="#BFD3EA" opacity="0.14" />

          {/* Mur gauche + fenêtres lune froide */}
          <polygon points="0,0 510,160 510,446 0,720" fill="#10131B" />
          <path d="M68,472 L68,232 Q123,126 180,232 L180,446 Z" fill="#BFD3EA" opacity="0.65" />
          <path d="M252,456 L252,266 Q297,180 342,266 L342,442 Z" fill="#BFD3EA" opacity="0.55" />
          <path d="M392,445 L392,290 Q425,226 458,290 L458,440 Z" fill="#BFD3EA" opacity="0.45" />

          {/* Porte & horloge */}
          <path
            d="M645,446 L645,316 Q720,256 795,316 L795,446 Z"
            fill="#0B0C10"
            stroke="#3A3D4A"
            strokeWidth="2.5"
          />
          <circle cx="720" cy="235" r="24" fill="#ECE6D8" stroke="#262935" strokeWidth="3" />
          <line x1="720" y1="235" x2="732" y2="241" stroke="#0B0C10" strokeWidth="3" strokeLinecap="round" />
          <line x1="720" y1="235" x2="718" y2="217" stroke="#0B0C10" strokeWidth="2.2" strokeLinecap="round" />

          {/* Boiseries & appliques à bougie */}
          <polygon points="930,160 1440,0 1440,720 930,446" fill="#12151E" />
          <polygon
            points="930,340 1440,440 1440,720 930,446"
            fill="#0B0C10"
            stroke="#262935"
            strokeWidth="2"
          />
          {[
            { x: 1268, y: 252, s: 1.25 },
            { x: 1132, y: 274, s: 0.95 },
            { x: 1028, y: 292, s: 0.72 },
          ].map((c, idx) => (
            <g key={idx}>
              <circle cx={c.x} cy={c.y - 12 * c.s} r={54 * c.s} fill="url(#gCandle)" />
              <rect x={c.x - 2.5 * c.s} y={c.y} width={5 * c.s} height={22 * c.s} fill="#ECE6D8" />
              <ellipse cx={c.x} cy={c.y - 6 * c.s} rx={4 * c.s} ry={8 * c.s} fill="#E2A72E" />
              <ellipse cx={c.x} cy={c.y - 5 * c.s} rx={2 * c.s} ry={4 * c.s} fill="#F3C96B" />
            </g>
          ))}

          {/* Traces de pas colorées (seules couleurs qui restent) */}
          <g opacity="0.88">
            <ellipse cx="680" cy="635" rx="9" ry="4.5" fill="#E2A72E" transform="rotate(-10 680 635)" />
            <ellipse cx="715" cy="610" rx="8.5" ry="4" fill="#5E8A6F" transform="rotate(-8 715 610)" />
            <ellipse cx="695" cy="576" rx="7.5" ry="3.5" fill="#E2A72E" transform="rotate(-10 695 576)" />
            <ellipse cx="725" cy="552" rx="7" ry="3.2" fill="#5E8A6F" transform="rotate(-6 725 552)" />
          </g>

          {/* Jeune fille fantôme */}
          <g opacity="0.85">
            <ellipse cx="788" cy="415" rx="28" ry="54" fill="#BFD3EA" opacity="0.18" />
            <path d="M770,452 Q774,394 788,388 Q802,394 806,452 Z" fill="#BFD3EA" opacity="0.72" />
            <circle cx="788" cy="375" r="10" fill="#ECE6D8" opacity="0.85" />
          </g>
        </svg>
      </div>

      {/* Couture verticale dorée 3px */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-y-0 z-10 w-[3px] bg-amber transition-[left] duration-700 ease-[cubic-bezier(.7,0,.2,1)]"
        style={{ left: `${seam}%` }}
      />

      {/* Badges coins supérieurs */}
      <div className="pointer-events-none absolute top-6 left-4 z-10 bg-bone px-2.5 py-1.5 font-mono text-xs tracking-[0.1em] text-obsidian sm:left-8">
        MONDE HUMAIN
      </div>
      <div className="pointer-events-none absolute top-6 right-4 z-10 bg-ice px-2.5 py-1.5 font-mono text-xs tracking-[0.1em] text-obsidian sm:right-8">
        MONDE FANTÔME
      </div>

      {/* Bloc titre éditorial en bas à gauche */}
      <div className="clip-hero-box relative z-10 mt-36 mb-14 max-w-[760px] bg-obsidian px-6 py-9 pr-14 sm:mt-44 sm:px-8 sm:py-10 sm:pr-[72px] lg:absolute lg:bottom-16 lg:left-0 lg:mt-0 lg:mb-0">
        <div className="flex flex-col gap-4">
          <span className="font-mono text-[13px] tracking-[0.1em] text-amber uppercase">
            UN LYCÉE · DEUX MONDES · 09:00 → 16:00
          </span>
          <h1 className="m-0 font-display text-[56px] leading-[0.86] font-extrabold tracking-[0.005em] text-bone uppercase sm:text-[88px] lg:text-[116px]">
            Sam &amp; Inès
            <span className="mt-2.5 block text-[0.36em] font-medium tracking-[0.04em] text-ice">
              et la Boucle Temporelle
            </span>
          </h1>
          <p className="m-0 max-w-[520px] text-base leading-normal text-sand-muted sm:text-lg">
            À 16 h, la journée recommence. Deux élèves sont seuls à s&apos;en
            souvenir — et leurs traces de pas, elles, ne s&apos;effacent pas.
          </p>
          <div className="flex flex-wrap gap-3 pt-1">
            <Link
              href="/game"
              className="clip-btn inline-flex min-h-[48px] items-center bg-amber px-7 font-display text-[19px] font-bold tracking-[0.06em] text-obsidian uppercase transition-[filter] hover:brightness-110"
            >
              Jouer au prototype
            </Link>
            <a
              href="#univers"
              className="clip-btn inline-flex min-h-[48px] items-center bg-slate px-7 font-display text-[19px] font-bold tracking-[0.06em] text-bone uppercase transition-[filter] hover:brightness-115"
            >
              Découvrir l&apos;univers
            </a>
          </div>
        </div>
      </div>

      {/* Bouton touche [E] pour basculer */}
      <button
        type="button"
        onClick={cycleMode}
        className="relative z-10 mx-4 mb-16 inline-flex min-h-[52px] cursor-pointer items-center gap-3 rounded border border-border-key bg-obsidian px-4 py-2 pl-2 font-mono text-[13px] text-bone transition-colors hover:border-amber lg:absolute lg:right-8 lg:bottom-24 lg:mx-0 lg:mb-0"
      >
        <span className="keycap !h-9 !min-w-[36px] !px-2">E</span>
        <span>{toggleLabel}</span>
      </button>
    </section>
  );
}
