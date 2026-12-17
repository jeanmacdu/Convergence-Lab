import Link from "next/link";
import { CorridorShowcase } from "@/components/CorridorShowcase";
import { LoopHoursTimeline } from "@/components/LoopCountdown";
import { WorldExplorer } from "@/components/WorldExplorer";

const STATS = [
  { value: "03", label: "Médias, une histoire" },
  { value: "02", label: "Mondes superposés" },
  { value: "10 min", label: "De 09:00 à 16:00" },
  { value: "∞", label: "Boucles, sauf les savoirs" },
] as const;

const CONTROLS = [
  { keys: ["Z", "Q", "S", "D"], label: "Marcher (ou flèches)", active: false },
  { keys: ["Maj"], label: "Courir", active: false },
  { keys: ["Espace"], label: "Sauter", active: false },
  { keys: ["R"], label: "Examiner, ouvrir, agir, parler", active: true },
  { keys: ["J"], label: "Ouvrir le carnet d'enquête", active: true },
  { keys: ["C"], label: "Jouer l'autre élève", active: false },
  { keys: ["G"], label: "Coup de pouce (après 3 min)", active: false },
  { keys: ["Échap"], label: "Menu pause", active: false },
] as const;

const CHARACTERS = [
  {
    name: "Sam",
    role: "Élève · Jouable",
    image: "/images/sam.png",
    description:
      "Observe ce qu'Inès ne voit pas. Dans les cendres de la salle de classe, il cherche une page brûlée.",
    accent: "text-braise",
    glow: "radial-gradient(circle at 50% 35%, rgba(224, 102, 46, 0.16), transparent 68%)",
  },
  {
    name: "Inès",
    role: "Élève · Jouable",
    image: "/images/ines.png",
    description:
      "Porte son propre regard sur les indices. À la bibliothèque, le registre des prêts garde la trace de Sam.",
    accent: "text-braise2",
    glow: "radial-gradient(circle at 50% 35%, rgba(255, 180, 106, 0.16), transparent 68%)",
  },
  {
    name: "La jeune fille",
    role: "Monde fantôme",
    image: "/images/fantome.png",
    description:
      "Flotte dans le couloir en ruines et revient toujours sous l'horloge arrêtée sur 16 h.",
    accent: "text-spectre",
    glow: "radial-gradient(circle at 50% 35%, rgba(134, 168, 255, 0.25), transparent 68%)",
  },
] as const;

export default function HomePage() {
  return (
    <main className="flex flex-1 flex-col bg-nuit text-ivoire">
      {/* HERO PLEINE LARGEUR INTERACTIF */}
      <CorridorShowcase />

      {/* CHIFFRES EN GRILLE ARCHITECTURALE */}
      <section className="mx-auto w-full max-w-[1360px] px-4 py-12 sm:px-8">
        <div className="grid grid-cols-2 divide-y divide-[var(--filet-doux)] border-b border-[var(--filet-doux)] lg:grid-cols-4 lg:divide-x lg:divide-y-0">
          {STATS.map((item) => (
            <div key={item.label} className="px-4 py-6 lg:px-8">
              <span className="block font-display text-4xl leading-none font-extrabold text-ivoire tabular-nums sm:text-5xl">
                {item.value}
              </span>
              <span className="mt-2.5 block text-[10.5px] font-medium tracking-[0.22em] text-[var(--ivoire-46)] uppercase">
                {item.label}
              </span>
            </div>
          ))}
        </div>
      </section>

      {/* EXPLORATEUR DES 4 PIÈCES ET 2 MONDES */}
      <WorldExplorer />

      <div className="filet-h" aria-hidden="true" />

      {/* UNIVERS : BENTO DES TROIS MÉDIAS */}
      <section
        id="univers"
        className="mx-auto w-full max-w-[1360px] px-4 py-24 sm:px-8 sm:py-28"
      >
        <div className="mb-12 flex flex-col justify-between gap-6 lg:flex-row lg:items-end">
          <div>
            <p className="mb-3 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
              Trois médias, une histoire TOTOTOTEST
            </p>
            <h2 className="echo m-0 font-display text-3xl leading-tight font-extrabold tracking-[-0.01em] text-ivoire sm:text-5xl">
              Trois portes sur une journée
            </h2>
          </div>
          <p className="m-0 max-w-[440px] text-[15px] leading-relaxed text-[var(--ivoire-74)]">
            Chaque média raconte ce que les deux autres ne montrent pas. Il faut
            les trois pour recomposer toute l&apos;histoire.
          </p>
        </div>

        <div className="grid gap-5 lg:grid-cols-12">
          {/* Jeu 3D (vedette 7 colonnes) */}
          <Link
            href="/game"
            className="group relative flex min-h-[420px] flex-col justify-end overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-encre no-underline lg:col-span-7 lg:min-h-[520px]"
          >
            <img
              src="/images/hall-fantome.jpg"
              alt="Hall d'entrée du lycée dans le monde fantôme"
              className="absolute inset-0 h-full w-full object-cover opacity-80 transition-transform duration-700 ease-out group-hover:scale-[1.03]"
            />
            <div
              aria-hidden="true"
              className="absolute inset-0 bg-gradient-to-t from-nuit via-nuit/40 to-transparent"
            />
            <div className="relative z-10 p-7 sm:p-9">
              <span className="text-[10px] font-semibold tracking-[0.28em] text-braise uppercase">
                Jeu 3D · Navigateur · 10 min
              </span>
              <h3 className="mt-2 mb-2 font-display text-3xl font-extrabold text-ivoire sm:text-4xl">
                Vivre la boucle
              </h3>
              <p className="m-0 max-w-[440px] text-[14.5px] leading-relaxed text-[var(--ivoire-74)]">
                Explorez le lycée en 3D temps réel, examinez les cendres et
                interrogez les fantômes selon leurs horaires.
              </p>
              <span className="mt-5 inline-flex items-center gap-2 text-[11px] font-semibold tracking-[0.22em] text-braise2 uppercase transition-transform group-hover:translate-x-1">
                Lancer le jeu <span aria-hidden="true">→</span>
              </span>
            </div>
          </Link>

          {/* Colonne droite 5 colonnes : Webtoon + Série */}
          <div className="grid gap-5 lg:col-span-5">
            {/* Webtoon */}
            <Link
              href="/webtoon"
              className="group relative flex flex-col justify-between overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-encre/65 p-6 no-underline transition-colors hover:border-[var(--filet)]"
            >
              <div className="flex items-start justify-between gap-4">
                <div>
                  <span className="text-[10px] font-semibold tracking-[0.28em] text-braise2 uppercase">
                    Webtoon · Épisode 1
                  </span>
                  <h3 className="mt-1.5 mb-1 font-display text-2xl font-extrabold text-ivoire">
                    Lecture verticale
                  </h3>
                  <p className="m-0 text-[13.5px] leading-relaxed text-[var(--ivoire-74)]">
                    17 planches du couloir entre monde humain et chandelles.
                  </p>
                </div>
                <span className="text-sm text-[var(--ivoire-46)] transition-transform group-hover:translate-x-1 group-hover:text-braise2">
                  →
                </span>
              </div>

              <div className="mt-5 grid grid-cols-3 gap-2">
                {["0001", "0002", "0003"].map((page) => (
                  <div
                    key={page}
                    className="aspect-[16/10] overflow-hidden rounded-[1px] bg-nuit"
                  >
                    <img
                      src={`/webtoon-pages/Sam-et-Ines-Relief_page-${page}.jpg`}
                      alt={`Extrait webtoon planche ${page}`}
                      className="h-full w-full object-cover opacity-85 transition-transform duration-500 group-hover:scale-105"
                    />
                  </div>
                ))}
              </div>
            </Link>

            {/* Série d'animation */}
            <Link
              href="/animation"
              className="group relative flex min-h-[220px] flex-col justify-end overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-encre p-6 no-underline"
            >
              <img
                src="/images/facade-humain.jpg"
                alt="Façade gothique du lycée"
                className="absolute inset-0 h-full w-full object-cover opacity-55 transition-transform duration-700 ease-out group-hover:scale-[1.04]"
              />
              <div
                aria-hidden="true"
                className="absolute inset-0 bg-gradient-to-t from-nuit via-nuit/50 to-transparent"
              />
              {/* Repères de cadre subtils */}
              <span
                aria-hidden="true"
                className="pointer-events-none absolute top-3 left-3 h-4 w-4 border-t border-l border-braise/80"
              />
              <span
                aria-hidden="true"
                className="pointer-events-none absolute right-3 bottom-3 h-4 w-4 border-r border-b border-braise/80"
              />

              <div className="relative z-10 flex items-end justify-between gap-4">
                <div>
                  <span className="text-[10px] font-semibold tracking-[0.28em] text-spectre uppercase">
                    Série · Pilote · 2–4 min
                  </span>
                  <h3 className="mt-1.5 mb-0 font-display text-2xl font-extrabold text-ivoire">
                    Film d&apos;animation
                  </h3>
                </div>
                <span className="text-[11px] font-semibold tracking-[0.2em] text-ivoire/80 uppercase transition-colors group-hover:text-braise2">
                  Voir →
                </span>
              </div>
            </Link>
          </div>
        </div>
      </section>

      <div className="filet-h" aria-hidden="true" />

      {/* LA BOUCLE : FRISE 09:00 -> 16:00 */}
      <LoopHoursTimeline />

      <div className="filet-h" aria-hidden="true" />

      {/* PERSONNAGES */}
      <section
        id="persos"
        className="mx-auto w-full max-w-[1360px] px-4 py-24 sm:px-8 sm:py-28"
      >
        <div className="mb-12">
          <p className="mb-3 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
            Personnages
          </p>
          <h2 className="echo m-0 font-display text-3xl leading-tight font-extrabold tracking-[-0.01em] text-ivoire sm:text-5xl">
            Ceux qui se souviennent
          </h2>
        </div>

        <div className="grid gap-8 md:grid-cols-3">
          {CHARACTERS.map((char) => (
            <article key={char.name} className="group flex flex-col">
              <div
                className="relative aspect-[4/5] overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-encre/50"
                style={{ backgroundImage: char.glow }}
              >
                <img
                  src={char.image}
                  alt={char.name}
                  className="h-full w-full object-cover object-[50%_6%] transition-transform duration-700 ease-out group-hover:scale-[1.03]"
                />
                <div
                  aria-hidden="true"
                  className="pointer-events-none absolute inset-x-0 bottom-0 h-28 bg-gradient-to-t from-nuit via-nuit/60 to-transparent"
                />
              </div>

              <div className="pt-5">
                <span
                  className={`text-[10px] font-semibold tracking-[0.28em] uppercase ${char.accent}`}
                >
                  {char.role}
                </span>
                <h3 className="mt-1.5 mb-2 font-display text-2xl font-extrabold text-ivoire">
                  {char.name}
                </h3>
                <p className="m-0 text-[14px] leading-relaxed text-[var(--ivoire-74)]">
                  {char.description}
                </p>
              </div>
            </article>
          ))}
        </div>
      </section>

      <div className="filet-h" aria-hidden="true" />

      {/* ENQUÊTE & COMMANDES */}
      <section
        id="jeu"
        className="lueur-braise relative mx-auto w-full max-w-[1360px] px-4 py-24 sm:px-8 sm:py-28"
      >
        <div className="grid gap-14 lg:grid-cols-12">
          <div className="flex flex-col justify-between gap-8 lg:col-span-6">
            <div>
              <p className="mb-3 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
                Jeu · Babylon.js
              </p>
              <h2 className="echo m-0 font-display text-3xl leading-tight font-extrabold tracking-[-0.01em] text-ivoire sm:text-5xl">
                Observer, interroger, déduire
              </h2>
              <p className="mt-4 max-w-[500px] text-[15px] leading-relaxed text-[var(--ivoire-74)]">
                Rien ne montre le chemin : examinez les lieux avec Sam puis avec
                Inès, questionnez les témoins et reliez les preuves dans le
                carnet avant la sonnerie de 16 h.
              </p>
            </div>

            <div className="grid divide-y divide-[var(--filet-doux)] border-t border-b border-[var(--filet-doux)] sm:grid-cols-2 sm:divide-x sm:divide-y-0">
              <div className="py-4 sm:pr-6">
                <span className="text-[10px] font-semibold tracking-[0.24em] text-braise uppercase">
                  01 · Deux regards
                </span>
                <p className="mt-1.5 mb-0 text-[13.5px] leading-relaxed text-[var(--ivoire-74)]">
                  Sam et Inès ne remarquent pas la même chose devant un même
                  indice.
                </p>
              </div>
              <div className="py-4 sm:pl-6">
                <span className="text-[10px] font-semibold tracking-[0.24em] text-spectre uppercase">
                  02 · Lycée réparé
                </span>
                <p className="mt-1.5 mb-0 text-[13.5px] leading-relaxed text-[var(--ivoire-74)]">
                  Chaque défi réussi efface les cendres d&apos;une pièce jusqu&apos;à
                  la sortie.
                </p>
              </div>
            </div>

            <div>
              <Link
                href="/game"
                className="inline-flex h-12 items-center gap-3 rounded-[2px] bg-braise px-7 text-[11px] font-semibold tracking-[0.22em] text-nuit uppercase transition-colors hover:bg-braise2"
              >
                <span>Jouer dans le navigateur</span>
                <span aria-hidden="true">→</span>
              </Link>
            </div>
          </div>

          <div className="lg:col-span-6">
            <div className="rounded-[2px] border border-[var(--filet-doux)] bg-encre/50 p-6 sm:p-8">
              <span className="mb-6 block text-[10px] font-semibold tracking-[0.28em] text-[var(--ivoire-46)] uppercase">
                Commandes clavier
              </span>
              <dl className="m-0 divide-y divide-[var(--filet-doux)]">
                {CONTROLS.map((ctrl) => (
                  <div
                    key={ctrl.label}
                    className="flex items-center justify-between gap-4 py-3 first:pt-0 last:pb-0"
                  >
                    <dd className="m-0 text-[14px] text-[var(--ivoire-74)]">
                      {ctrl.label}
                    </dd>
                    <dt className="flex shrink-0 gap-1.5">
                      {ctrl.keys.map((k) => (
                        <span
                          key={k}
                          className={`keycap ${ctrl.active ? "keycap-active" : ""}`}
                        >
                          {k}
                        </span>
                      ))}
                    </dt>
                  </div>
                ))}
              </dl>
            </div>
          </div>
        </div>
      </section>

      <div className="filet-h" aria-hidden="true" />

      {/* FOOTER ÉPURÉ */}
      <footer className="mx-auto flex w-full max-w-[1360px] flex-col justify-between gap-6 px-4 py-10 sm:flex-row sm:items-center sm:px-8">
        <div className="flex flex-wrap items-center gap-5">
          <img
            src="/images/logo-mot.webp"
            alt="Echoes of Love"
            width={1000}
            height={247}
            className="h-5 w-auto object-contain opacity-90"
          />
          <span className="text-xs text-[var(--ivoire-46)]">
            Sam &amp; Inès et la Boucle Temporelle · Convergence Lab 2026
          </span>
        </div>

        <nav
          aria-label="Liens rapides"
          className="flex items-center gap-6 text-[11px] font-semibold tracking-[0.2em] text-[var(--ivoire-46)] uppercase"
        >
          <Link href="/game" className="transition-colors hover:text-braise2">
            Jeu
          </Link>
          <Link href="/webtoon" className="transition-colors hover:text-ivoire">
            Webtoon
          </Link>
          <Link
            href="/animation"
            className="transition-colors hover:text-ivoire"
          >
            Animation
          </Link>
        </nav>
      </footer>
    </main>
  );
}
