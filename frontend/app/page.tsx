import Link from "next/link";
import { CorridorShowcase } from "@/components/CorridorShowcase";
import {
  CountdownTicker,
  LoopHoursTimeline,
} from "@/components/LoopCountdown";

const STATS = [
  {
    value: "3",
    label: "MÉDIAS, UNE HISTOIRE",
    borderColor: "border-amber",
  },
  {
    value: "2",
    label: "MONDES, UN SEUL LIEU",
    borderColor: "border-ice",
  },
  {
    value: "7 h",
    label: "DE 09:00 À 16:00",
    borderColor: "border-sage",
  },
  {
    value: "∞",
    label: "BOUCLES, SAUF LES TRACES",
    borderColor: "border-bone",
  },
] as const;

const CONTROLS = [
  { keys: ["Z", "Q", "S", "D"], label: "Se déplacer" },
  { keys: ["Maj"], label: "Courir" },
  { keys: ["Espace"], label: "Sauter" },
  { keys: ["E"], label: "Changer de monde" },
  { keys: ["C"], label: "Changer de personnage" },
  { keys: ["F"], label: "Forme fantôme" },
  { keys: ["T"], label: "Laisser une marque" },
] as const;

export default function HomePage() {
  return (
    <main className="flex flex-1 flex-col bg-obsidian text-bone">
      {/* BANDEAU COMPTE À REBOURS */}
      <CountdownTicker />

      {/* HERO INTERACTIF */}
      <CorridorShowcase />

      {/* CHIFFRES DE L'UNIVERS */}
      <section className="mx-auto grid w-full max-w-[1280px] grid-cols-1 px-4 pt-6 pb-16 sm:grid-cols-2 sm:px-8 lg:grid-cols-4">
        {STATS.map((item) => (
          <div
            key={item.label}
            className={`border-l-[3px] px-6 py-5 ${item.borderColor}`}
          >
            <span className="block font-display text-[64px] leading-none font-extrabold text-bone">
              {item.value}
            </span>
            <span className="mt-1 block font-mono text-[13px] text-steel">
              {item.label}
            </span>
          </div>
        ))}
      </section>

      {/* UNIVERS : TROIS PORTES */}
      <section id="univers" className="clip-diag-up bg-charcoal">
        <div className="mx-auto max-w-[1280px] px-4 pt-28 pb-24 sm:px-8 sm:pt-[120px]">
          <div className="mb-10 flex flex-wrap items-end justify-between gap-4">
            <div>
              <span className="font-mono text-[13px] tracking-[0.1em] text-amber uppercase">
                L&apos;UNIVERS
              </span>
              <h2 className="mt-2 font-display text-5xl leading-[0.95] font-extrabold text-bone uppercase sm:text-[64px]">
                Trois portes, une journée
              </h2>
            </div>
            <p className="m-0 max-w-[420px] text-[17px] leading-normal text-ash">
              Chaque média raconte ce que les deux autres ne racontent pas. Il
              faut les trois pour avoir toute l&apos;histoire.
            </p>
          </div>

          <div className="grid gap-5 md:grid-cols-3">
            {/* Porte Jeu */}
            <Link
              href="/game"
              className="group relative block h-[420px] overflow-hidden bg-obsidian text-bone no-underline sm:h-[460px]"
            >
              <div
                aria-hidden="true"
                className="absolute inset-0 bg-[radial-gradient(circle_at_30%_30%,#1F3A2C_0%,#0B0C10_72%)] transition-transform duration-500 group-hover:scale-105"
              />
              <svg
                viewBox="0 0 400 320"
                className="pointer-events-none absolute inset-x-0 top-10 h-64 w-full opacity-55 transition-transform duration-500 group-hover:scale-105"
                aria-hidden="true"
              >
                <path
                  d="M135,280 L135,120 Q200,35 265,120 L265,280"
                  fill="none"
                  stroke="#E2A72E"
                  strokeWidth="2"
                />
                <circle cx="200" cy="115" r="22" fill="none" stroke="#ECE6D8" strokeWidth="2" />
                <line x1="200" y1="115" x2="210" y2="122" stroke="#E2A72E" strokeWidth="2" />
              </svg>
              <span className="clip-badge absolute top-5 left-5 bg-amber px-4 py-1.5 font-display text-base font-bold tracking-[0.08em] text-obsidian uppercase">
                Jeu
              </span>
              <div className="absolute inset-x-0 bottom-0 flex flex-col gap-1.5 bg-obsidian px-6 py-5">
                <span className="font-display text-[34px] leading-none font-extrabold uppercase">
                  Vivre la boucle
                </span>
                <span className="text-[15px] text-ash">
                  Navigateur · 10 à 15 minutes
                </span>
              </div>
            </Link>

            {/* Porte Webtoon */}
            <Link
              href="/webtoon"
              className="group relative block h-[420px] overflow-hidden bg-obsidian text-bone no-underline sm:h-[460px]"
            >
              <div
                aria-hidden="true"
                className="absolute inset-0 bg-[radial-gradient(circle_at_60%_25%,#262935_0%,#0B0C10_75%)] transition-transform duration-500 group-hover:scale-105"
              />
              <svg
                viewBox="0 0 400 320"
                className="pointer-events-none absolute inset-x-0 top-8 h-64 w-full opacity-60 transition-transform duration-500 group-hover:scale-105"
                aria-hidden="true"
              >
                <rect x="120" y="25" width="160" height="72" fill="#ECE6D8" opacity="0.22" />
                <rect x="120" y="108" width="160" height="72" fill="#E2A72E" opacity="0.24" />
                <rect x="120" y="191" width="160" height="72" fill="#BFD3EA" opacity="0.22" />
              </svg>
              <span className="clip-badge absolute top-5 left-5 bg-bone px-4 py-1.5 font-display text-base font-bold tracking-[0.08em] text-obsidian uppercase">
                Webtoon
              </span>
              <div className="absolute inset-x-0 bottom-0 flex flex-col gap-1.5 bg-obsidian px-6 py-5">
                <span className="font-display text-[34px] leading-none font-extrabold uppercase">
                  Lire une scène
                </span>
                <span className="text-[15px] text-ash">
                  Lecture verticale · épisode 1
                </span>
              </div>
            </Link>

            {/* Porte Animation */}
            <Link
              href="/animation"
              className="group relative block h-[420px] overflow-hidden bg-obsidian text-bone no-underline sm:h-[460px]"
            >
              <div
                aria-hidden="true"
                className="absolute inset-0 bg-[radial-gradient(circle_at_50%_35%,#1d2c3f_0%,#0B0C10_75%)] transition-transform duration-500 group-hover:scale-105"
              />
              <svg
                viewBox="0 0 400 320"
                className="pointer-events-none absolute inset-x-0 top-10 h-64 w-full opacity-65 transition-transform duration-500 group-hover:scale-105"
                aria-hidden="true"
              >
                <rect x="75" y="70" width="250" height="140" fill="none" stroke="#BFD3EA" strokeWidth="2" />
                <polygon points="184,116 232,140 184,164" fill="#BFD3EA" />
              </svg>
              <span className="clip-badge absolute top-5 left-5 bg-ice px-4 py-1.5 font-display text-base font-bold tracking-[0.08em] text-obsidian uppercase">
                Série
              </span>
              <div className="absolute inset-x-0 bottom-0 flex flex-col gap-1.5 bg-obsidian px-6 py-5">
                <span className="font-display text-[34px] leading-none font-extrabold uppercase">
                  Voir le pilote
                </span>
                <span className="text-[15px] text-ash">
                  Animation · 2 à 4 minutes
                </span>
              </div>
            </Link>
          </div>
        </div>
      </section>

      {/* LES DEUX MONDES */}
      <section className="mx-auto w-full max-w-[1280px] px-4 py-24 sm:px-8">
        <span className="font-mono text-[13px] tracking-[0.1em] text-ice uppercase">
          LE MÊME LIEU, DEUX FOIS
        </span>
        <h2 className="mt-2 mb-12 max-w-[900px] font-display text-5xl leading-[0.95] font-extrabold text-bone uppercase sm:text-[64px]">
          Le monde fantôme, c&apos;est le lycée vidé de sa couleur
        </h2>

        <div className="grid gap-5 md:grid-cols-2">
          <figure className="m-0 bg-charcoal">
            <div className="relative aspect-video w-full overflow-hidden bg-[#c7a97b]">
              <svg
                viewBox="0 0 640 360"
                className="h-full w-full"
                role="img"
                aria-label="Couloir à casiers, monde humain"
              >
                <rect width="640" height="360" fill="#d9be94" />
                <polygon points="0,360 640,360 440,220 200,220" fill="#8b542b" />
                <polygon points="0,0 200,100 200,220 0,360" fill="#c7a97b" />
                <path d="M40,245 L40,120 Q75,65 110,120 L110,232 Z" fill="#ECE6D8" />
                <path d="M135,230 L135,142 Q158,100 182,142 L182,222 Z" fill="#ECE6D8" />
                <polygon points="440,100 640,0 640,360 440,220" fill="#b8976a" />
                <polygon points="465,165 515,150 515,260 465,235" fill="#1F3A2C" stroke="#0B0C10" strokeWidth="1.5" />
                <polygon points="517,149 575,132 575,295 517,261" fill="#E2A72E" stroke="#0B0C10" strokeWidth="1.5" />
                <polygon points="577,131 640,112 640,334 577,296" fill="#8f4a2e" stroke="#0B0C10" strokeWidth="1.5" />
                <circle cx="320" cy="118" r="14" fill="#ECE6D8" stroke="#0B0C10" strokeWidth="2" />
              </svg>
            </div>
            <figcaption className="flex flex-col gap-2 border-t-[3px] border-bone px-6 pt-5 pb-6">
              <span className="font-display text-[28px] font-bold uppercase">
                Le monde humain
              </span>
              <span className="text-base leading-normal text-ash">
                Un lycée d&apos;aujourd&apos;hui : casiers, couloirs, lumière
                de fin de matinée. Pull noir, chemise blanche, bas vert sapin ou
                jaune moutarde.
              </span>
            </figcaption>
          </figure>

          <figure className="m-0 bg-charcoal">
            <div className="relative aspect-video w-full overflow-hidden bg-obsidian">
              <svg
                viewBox="0 0 640 360"
                className="h-full w-full"
                role="img"
                aria-label="Couloir aux chandelles, monde fantôme"
              >
                <rect width="640" height="360" fill="#0B0C10" />
                <polygon points="0,360 640,360 440,220 200,220" fill="#14161D" />
                <polygon points="0,0 200,100 200,220 0,360" fill="#10131B" />
                <path d="M40,245 L40,120 Q75,65 110,120 L110,232 Z" fill="#BFD3EA" opacity="0.55" />
                <path d="M135,230 L135,142 Q158,100 182,142 L182,222 Z" fill="#BFD3EA" opacity="0.45" />
                <polygon points="440,100 640,0 640,360 440,220" fill="#12151E" />
                <circle cx="520" cy="126" r="22" fill="#E2A72E" opacity="0.25" />
                <ellipse cx="520" cy="126" rx="4" ry="8" fill="#E2A72E" />
                <circle cx="320" cy="118" r="14" fill="#ECE6D8" stroke="#262935" strokeWidth="2" />
                <ellipse cx="305" cy="300" rx="8" ry="4" fill="#E2A72E" />
                <ellipse cx="332" cy="278" rx="7" ry="3.5" fill="#5E8A6F" />
              </svg>
            </div>
            <figcaption className="flex flex-col gap-2 border-t-[3px] border-ice px-6 pt-5 pb-6">
              <span className="font-display text-[28px] font-bold uppercase">
                Le monde fantôme
              </span>
              <span className="text-base leading-normal text-ash">
                L&apos;école ancienne sous le lycée : chandelles, pupitres,
                livres empilés, brume. Seules les traces de pas des deux héros
                y gardent leur couleur.
              </span>
            </figcaption>
          </figure>
        </div>

        {/* Traces de Sam & Inès */}
        <div
          aria-hidden="true"
          className="mt-12 flex flex-wrap items-center gap-7"
        >
          <svg width="18" height="28" viewBox="0 0 18 28">
            <ellipse cx="9" cy="10" rx="7" ry="9" fill="#E2A72E" />
            <ellipse cx="9" cy="24" rx="5" ry="4" fill="#E2A72E" />
          </svg>
          <svg
            width="18"
            height="28"
            viewBox="0 0 18 28"
            className="mt-5"
          >
            <ellipse cx="9" cy="10" rx="7" ry="9" fill="#5E8A6F" />
            <ellipse cx="9" cy="24" rx="5" ry="4" fill="#5E8A6F" />
          </svg>
          <svg width="18" height="28" viewBox="0 0 18 28">
            <ellipse cx="9" cy="10" rx="7" ry="9" fill="#E2A72E" />
            <ellipse cx="9" cy="24" rx="5" ry="4" fill="#E2A72E" />
          </svg>
          <svg
            width="18"
            height="28"
            viewBox="0 0 18 28"
            className="mt-5"
          >
            <ellipse cx="9" cy="10" rx="7" ry="9" fill="#5E8A6F" />
            <ellipse cx="9" cy="24" rx="5" ry="4" fill="#5E8A6F" />
          </svg>
          <span className="font-mono text-[13px] text-steel">
            traces de Sam · traces d&apos;Inès
          </span>
        </div>
      </section>

      {/* PERSONNAGES */}
      <section id="persos" className="clip-diag-down bg-charcoal">
        <div className="mx-auto max-w-[1280px] px-4 pt-28 pb-24 sm:px-8 sm:pt-[120px]">
          <span className="font-mono text-[13px] tracking-[0.1em] text-amber uppercase">
            PERSONNAGES
          </span>
          <h2 className="mt-2 mb-10 font-display text-5xl leading-[0.95] font-extrabold text-bone uppercase sm:text-[64px]">
            Ceux qui se souviennent
          </h2>

          <div className="grid gap-5 md:grid-cols-3">
            {/* Sam */}
            <article className="border-b-4 border-amber bg-obsidian">
              <div className="flex aspect-[4/3] items-end justify-center bg-[#262935] pt-8">
                <svg viewBox="0 0 180 200" className="h-full w-44" aria-hidden="true">
                  <circle cx="90" cy="48" r="24" fill="#d9b496" />
                  <path d="M66,42 Q90,18 114,42 Q105,30 90,32 Q75,30 66,42 Z" fill="#4f3728" />
                  <rect x="54" y="76" width="72" height="72" fill="#0B0C10" />
                  <polygon points="78,76 102,76 90,94" fill="#ECE6D8" />
                  <rect x="62" y="148" width="24" height="52" fill="#E2A72E" />
                  <rect x="94" y="148" width="24" height="52" fill="#E2A72E" />
                </svg>
              </div>
              <div className="flex flex-col gap-1.5 p-6">
                <span className="font-mono text-xs text-amber uppercase">
                  BAS MOUTARDE
                </span>
                <h3 className="m-0 font-display text-[44px] leading-none font-extrabold uppercase">
                  Sam
                </h3>
                <p className="m-0 text-base text-ash">
                  Uniforme du lycée : pull sombre, chemise blanche et bas
                  moutarde.
                </p>
              </div>
            </article>

            {/* Inès */}
            <article className="border-b-4 border-sage bg-obsidian">
              <div className="flex aspect-[4/3] items-end justify-center bg-[#262935] pt-8">
                <svg viewBox="0 0 180 200" className="h-full w-44" aria-hidden="true">
                  <circle cx="90" cy="52" r="22" fill="#e0bca0" />
                  <path d="M64,50 Q90,20 116,52 L116,80 L64,76 Z" fill="#3a251b" />
                  <rect x="56" y="78" width="68" height="68" fill="#0B0C10" />
                  <polygon points="78,78 102,78 90,96" fill="#ECE6D8" />
                  <rect x="64" y="146" width="22" height="54" fill="#5E8A6F" />
                  <rect x="94" y="146" width="22" height="54" fill="#5E8A6F" />
                </svg>
              </div>
              <div className="flex flex-col gap-1.5 p-6">
                <span className="font-mono text-xs text-sage-light uppercase">
                  BAS SAPIN
                </span>
                <h3 className="m-0 font-display text-[44px] leading-none font-extrabold uppercase">
                  Inès
                </h3>
                <p className="m-0 text-base text-ash">
                  Uniforme du lycée : pull sombre, chemise blanche et bas vert
                  sapin.
                </p>
              </div>
            </article>

            {/* Jeune fille fantôme */}
            <article className="border-b-4 border-ice bg-obsidian">
              <div className="flex aspect-[4/3] items-end justify-center bg-[#1b2230] pt-8">
                <svg viewBox="0 0 180 200" className="h-full w-44" aria-hidden="true">
                  <ellipse cx="90" cy="115" rx="44" ry="70" fill="#BFD3EA" opacity="0.14" />
                  <circle cx="90" cy="56" r="21" fill="#ECE6D8" opacity="0.85" />
                  <path d="M56,198 Q62,88 90,82 Q118,88 124,198 Z" fill="#BFD3EA" opacity="0.72" />
                </svg>
              </div>
              <div className="flex flex-col gap-1.5 p-6">
                <span className="font-mono text-xs text-ice uppercase">
                  MONDE FANTÔME
                </span>
                <h3 className="m-0 font-display text-[44px] leading-none font-extrabold uppercase">
                  La jeune fille
                </h3>
                <p className="m-0 text-base text-ash">
                  Apparaît dans le couloir de 1891 et traverse la séparation des
                  deux mondes.
                </p>
              </div>
            </article>
          </div>
        </div>
      </section>

      {/* LA BOUCLE : SEPT HEURES EN BOUCLE */}
      <LoopHoursTimeline />

      {/* WEBTOON SECTION CONTRASTE CLAIRE */}
      <section className="clip-diag-up bg-bone text-obsidian">
        <div className="mx-auto flex max-w-[1280px] flex-wrap items-center gap-12 px-4 pt-28 pb-24 sm:px-8 sm:pt-[120px]">
          <div className="flex min-w-0 flex-[1_1_380px] flex-col gap-5">
            <span className="font-mono text-[13px] tracking-[0.1em] text-[#6B5A2E] uppercase">
              WEBTOON · ÉPISODE 1
            </span>
            <h2 className="m-0 font-display text-5xl leading-[0.95] font-extrabold uppercase sm:text-[64px]">
              Lecture verticale
            </h2>
            <p className="m-0 text-lg leading-normal text-[#3D3830]">
              Faites défiler les planches : le couloir passe de la lumière de
              midi à celle des chandelles de 1891.
            </p>
            <div className="flex flex-wrap items-center gap-4">
              <Link
                href="/webtoon"
                className="clip-btn inline-flex min-h-[48px] items-center bg-obsidian px-7 font-display text-[19px] font-bold tracking-[0.06em] text-bone uppercase transition-[filter] hover:brightness-125"
              >
                Ouvrir le Webtoon
              </Link>
              <span className="font-mono text-[13px] text-[#5B5446]">
                FORMAT 800 PX · LECTURE MOBILE PLEIN ÉCRAN
              </span>
            </div>
          </div>

          <div className="flex h-[420px] flex-[0_1_320px] flex-col overflow-hidden rounded-[24px] border-[10px] border-obsidian bg-obsidian">
            <div className="flex-1 bg-bone/90 p-4 font-mono text-[11px] text-obsidian/70">
              PLANCHE 01 · MONDE HUMAIN
            </div>
            <div className="flex-1 bg-amber p-4 font-mono text-[11px] text-obsidian">
              PLANCHE 02 · BASCULE 16:00
            </div>
            <div className="flex-1 bg-charcoal p-4 font-mono text-[11px] text-ice">
              PLANCHE 03 · 1891
            </div>
          </div>
        </div>
      </section>

      {/* SÉRIE D'ANIMATION */}
      <section className="mx-auto w-full max-w-[1280px] px-4 py-24 sm:px-8">
        <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
          <div>
            <span className="font-mono text-[13px] tracking-[0.1em] text-ice uppercase">
              SÉRIE · PILOTE
            </span>
            <h2 className="mt-2 font-display text-5xl leading-[0.95] font-extrabold text-bone uppercase sm:text-[64px]">
              Le pilote
            </h2>
          </div>
          <span className="font-mono text-[13px] text-steel">
            ANIMATION · 2 À 4 MIN
          </span>
        </div>

        <Link
          href="/animation"
          className="group relative block aspect-[21/9] w-full overflow-hidden bg-charcoal no-underline"
        >
          <div
            aria-hidden="true"
            className="absolute inset-0 bg-[linear-gradient(120deg,#0B0C10_0%,#14161D_55%,#1d2c3f_100%)] transition-transform duration-500 group-hover:scale-105"
          />
          <span className="clip-btn absolute top-1/2 left-1/2 flex h-20 w-24 -translate-x-1/2 -translate-y-1/2 items-center justify-center bg-amber transition-transform group-hover:scale-105 sm:h-24 sm:w-28">
            <svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true">
              <path d="M9 5 L25 15 L9 25 Z" fill="#0B0C10" />
            </svg>
          </span>
          <span className="absolute bottom-5 left-6 bg-obsidian px-4 py-2 font-display text-[22px] font-bold tracking-[0.06em] text-bone uppercase">
            Accéder à /animation
          </span>
        </Link>
      </section>

      {/* JEU SECTION VERTE */}
      <section id="jeu" className="clip-diag-down bg-forest text-bone">
        <div className="mx-auto flex max-w-[1280px] flex-wrap gap-14 px-4 pt-28 pb-24 sm:px-8 sm:pt-[120px]">
          <div className="flex min-w-0 flex-[1_1_380px] flex-col gap-5">
            <span className="font-mono text-[13px] tracking-[0.1em] text-amber uppercase">
              JEU · NAVIGATEUR · 10–15 MIN
            </span>
            <h2 className="m-0 font-display text-5xl leading-[0.95] font-extrabold uppercase sm:text-[64px]">
              Changez de monde d&apos;une touche
            </h2>
            <p className="m-0 text-lg leading-normal text-[#D6DDD3]">
              Jouez Sam ou Inès. Passez en forme fantôme, traversez l&apos;autre
              version du lycée et marquez votre passage : à 16 h, vos traces
              seront encore là.
            </p>
            <div>
              <Link
                href="/game"
                className="clip-btn inline-flex min-h-[56px] items-center bg-amber px-8 font-display text-[21px] font-bold tracking-[0.06em] text-obsidian uppercase transition-[filter] hover:brightness-110"
              >
                Lancer le prototype
              </Link>
            </div>
          </div>

          <dl className="m-0 grid min-w-0 flex-[1_1_380px] grid-cols-[auto_1fr] items-center gap-x-5 gap-y-3.5">
            {CONTROLS.map((ctrl) => (
              <div key={ctrl.label} className="contents">
                <dt className="flex gap-1.5">
                  {ctrl.keys.map((k) => (
                    <span key={k} className="keycap">
                      {k}
                    </span>
                  ))}
                </dt>
                <dd className="m-0 text-base text-bone">{ctrl.label}</dd>
              </div>
            ))}
          </dl>

          <div className="grid flex-[1_1_100%] gap-1 sm:grid-cols-2 lg:grid-cols-4">
            <div className="flex flex-col gap-3 bg-forest-deep px-6 py-7">
              <svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#E2A72E" strokeWidth="2" aria-hidden="true">
                <rect x="5" y="9" width="20" height="20" />
                <rect x="15" y="13" width="20" height="20" stroke="#BFD3EA" />
              </svg>
              <span className="font-display text-[26px] font-bold uppercase">
                Deux mondes
              </span>
              <span className="text-[15px] leading-normal text-[#C4CEC6]">
                Une touche fait basculer tout le lycée de l&apos;un à
                l&apos;autre.
              </span>
            </div>

            <div className="flex flex-col gap-3 bg-forest-deep px-6 py-7">
              <svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#BFD3EA" strokeWidth="2" aria-hidden="true">
                <path d="M8 36 V18 a12 12 0 0 1 24 0 V36 l-4-4 -4 4 -4-4 -4 4 -4-4 Z" />
                <circle cx="15" cy="18" r="1.5" fill="#BFD3EA" />
                <circle cx="25" cy="18" r="1.5" fill="#BFD3EA" />
              </svg>
              <span className="font-display text-[26px] font-bold uppercase">
                Forme fantôme
              </span>
              <span className="text-[15px] leading-normal text-[#C4CEC6]">
                Quittez votre corps et parcourez le monde d&apos;en dessous.
              </span>
            </div>

            <div className="flex flex-col gap-3 bg-forest-deep px-6 py-7">
              <svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#E2A72E" strokeWidth="2" aria-hidden="true">
                <ellipse cx="13" cy="14" rx="5" ry="7" />
                <ellipse cx="13" cy="27" rx="3.5" ry="3" />
                <ellipse cx="27" cy="20" rx="5" ry="7" />
                <ellipse cx="27" cy="33" rx="3.5" ry="3" />
              </svg>
              <span className="font-display text-[26px] font-bold uppercase">
                Laisser une trace
              </span>
              <span className="text-[15px] leading-normal text-[#C4CEC6]">
                À 16 h tout s&apos;efface. Vos marques, elles, restent.
              </span>
            </div>

            <div className="flex flex-col gap-3 bg-forest-deep px-6 py-7">
              <svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#E2A72E" strokeWidth="2" aria-hidden="true">
                <circle cx="14" cy="12" r="5" />
                <path d="M5 34 v-6 a9 9 0 0 1 18 0 v6" />
                <circle cx="27" cy="12" r="5" stroke="#8DBB9F" />
                <path d="M19 34 v-6 a9 9 0 0 1 17 0 v6" stroke="#8DBB9F" />
              </svg>
              <span className="font-display text-[26px] font-bold uppercase">
                Deux héros
              </span>
              <span className="text-[15px] leading-normal text-[#C4CEC6]">
                Jouez Sam ou Inès, et changez à tout moment.
              </span>
            </div>
          </div>
        </div>
      </section>

      {/* FOOTER */}
      <footer className="border-t-[3px] border-amber bg-charcoal">
        <div className="mx-auto flex max-w-[1280px] flex-wrap justify-between gap-10 px-4 py-12 sm:px-8">
          <div className="flex flex-col gap-2">
            <span className="font-display text-[28px] font-extrabold text-bone uppercase">
              Sam <span className="text-amber">&amp;</span> Inès et la Boucle
              Temporelle
            </span>
            <span className="text-[15px] text-ash">
              Une IP, trois médias. Convergence Lab · 14–18 décembre 2026.
            </span>
            <span className="mt-1 font-mono text-xs text-steel">
              Décors et personnages modélisés sous Blender · jeu en Phaser 4
            </span>
          </div>

          <div className="flex flex-wrap items-center gap-2 font-display text-base font-bold tracking-[0.08em] uppercase">
            <Link
              href="/game"
              className="clip-btn inline-flex min-h-[44px] items-center bg-amber px-5 text-obsidian transition-[filter] hover:brightness-110"
            >
              /game
            </Link>
            <Link
              href="/webtoon"
              className="clip-btn inline-flex min-h-[44px] items-center bg-slate px-5 text-bone transition-[filter] hover:brightness-120"
            >
              /webtoon
            </Link>
            <Link
              href="/animation"
              className="clip-btn inline-flex min-h-[44px] items-center bg-slate px-5 text-bone transition-[filter] hover:brightness-120"
            >
              /animation
            </Link>
          </div>
        </div>
      </footer>
    </main>
  );
}
