import Link from "next/link";
import { CorridorShowcase } from "@/components/CorridorShowcase";
import { LoopHoursTimeline } from "@/components/LoopCountdown";

const STATS = [
  { value: "03", label: "Médias, une histoire" },
  { value: "02", label: "Mondes superposés" },
  { value: "10 min", label: "De 09:00 à 16:00" },
  { value: "∞", label: "Boucles, sauf les savoirs" },
] as const;

const MEDIA_PILLARS = [
  {
    id: "jeu",
    index: "01",
    eyebrow: "Jeu 3D · Navigateur · 10 min",
    title: "Vivre la boucle",
    description:
      "Explorez le lycée en 3D temps réel, examinez les cendres et interrogez les fantômes selon leurs horaires.",
    cta: "Lancer le jeu",
    href: "/game",
    accent: "text-braise",
    ctaColor: "text-braise group-hover:text-braise2",
    borderHover: "hover:border-braise/60",
    glow: "radial-gradient(circle at 50% 0%, rgba(224, 102, 46, 0.14), transparent 65%)",
    image: "/images/hall-fantome.jpg",
    imageAlt: "Hall d'entrée du lycée dans le monde fantôme",
    tags: ["Babylon.js", "Temps réel", "2 personnages"],
    type: "image" as const,
  },
  {
    id: "webtoon",
    index: "02",
    eyebrow: "Webtoon · Épisode 1 · 27 planches",
    title: "Lecture verticale",
    description:
      "Parcourez 27 planches du couloir entre monde humain et chandelles pour saisir ce qui échappe à l'œil en jeu.",
    cta: "Lire l'épisode",
    href: "/webtoon",
    accent: "text-braise2",
    ctaColor: "text-braise2 group-hover:text-ivoire",
    borderHover: "hover:border-braise2/60",
    glow: "radial-gradient(circle at 50% 0%, rgba(255, 180, 106, 0.14), transparent 65%)",
    pages: ["01", "02", "03"],
    tags: ["Épisode 1", "Scroll vertical", "27 planches"],
    type: "webtoon" as const,
  },
  {
    id: "animation",
    index: "03",
    eyebrow: "Série · Pilote · 2–4 min",
    title: "Film d'animation",
    description:
      "Découvrez l'atmosphère gothique du lycée en mouvement, le rythme de la boucle et l'émotion des personnages.",
    cta: "Voir le pilote",
    href: "/animation",
    accent: "text-spectre",
    ctaColor: "text-spectre group-hover:text-ivoire",
    borderHover: "hover:border-spectre/60",
    glow: "radial-gradient(circle at 50% 0%, rgba(134, 168, 255, 0.18), transparent 65%)",
    image: "/images/miniature.png",
    imageAlt: "Façade gothique du lycée",
    tags: ["Pilote", "2–4 min", "Animation"],
    type: "cinema" as const,
  },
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

      {/* UNIVERS : TRIPTYQUE ÉGAL DES TROIS MÉDIAS */}
      <section
        id="univers"
        className="mx-auto w-full max-w-[1360px] px-4 py-24 sm:px-8 sm:py-28"
      >
        <div className="mb-12 flex flex-col justify-between gap-6 lg:flex-row lg:items-end">
          <div>
            <p className="mb-3 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
              Trois médias, une histoire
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

        <div className="grid gap-5 lg:grid-cols-3">
          {MEDIA_PILLARS.map((media) => (
            <Link
              key={media.id}
              href={media.href}
              className={`group relative flex min-h-[500px] flex-col overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-encre no-underline transition-colors ${media.borderHover}`}
              style={{ backgroundImage: media.glow }}
            >
              {/* ZONE VISUELLE EN HAUT (même hauteur pour les 3) */}
              <div className="relative h-[250px] w-full shrink-0 overflow-hidden bg-nuit">
                {media.type === "image" && (
                  <>
                    <img
                      src={media.image}
                      alt={media.imageAlt}
                      className="h-full w-full object-cover opacity-85 transition-transform duration-700 ease-out group-hover:scale-[1.04]"
                    />
                    <div
                      aria-hidden="true"
                      className="absolute inset-0 bg-gradient-to-t from-encre via-encre/20 to-transparent"
                    />
                  </>
                )}

                {media.type === "webtoon" && (
                  <>
                    <div className="grid h-full grid-cols-3 gap-1.5 p-3">
                      {media.pages.map((page, idx) => (
                        <div
                          key={page}
                          className={`overflow-hidden rounded-[1px] border border-[var(--filet-doux)] bg-nuit transition-transform duration-500 ${idx === 1
                              ? "translate-y-2 group-hover:translate-y-0"
                              : "group-hover:-translate-y-1"
                            }`}
                        >
                          <img
                            src={`/webtoon-sneak-peek/Sam-et-Ines-${page}.png`}
                            alt={`Extrait webtoon planche ${page}`}
                            className="h-full w-full object-cover opacity-90 transition-transform duration-700 group-hover:scale-105"
                          />
                        </div>
                      ))}
                    </div>
                    <div
                      aria-hidden="true"
                      className="pointer-events-none absolute inset-x-0 bottom-0 h-16 bg-gradient-to-t from-encre to-transparent"
                    />
                  </>
                )}

                {media.type === "cinema" && (
                  <>
                    <img
                      src={media.image}
                      alt={media.imageAlt}
                      className="h-full w-full object-cover opacity-75 transition-transform duration-700 ease-out group-hover:scale-[1.05]"
                    />
                    <div
                      aria-hidden="true"
                      className="absolute inset-0 bg-gradient-to-t from-encre via-encre/25 to-transparent"
                    />
                    {/* Repères de cadre cinéma */}
                    <span
                      aria-hidden="true"
                      className="pointer-events-none absolute top-3 left-3 h-4 w-4 border-t border-l border-spectre/80"
                    />
                    <span
                      aria-hidden="true"
                      className="pointer-events-none absolute top-3 right-3 h-4 w-4 border-t border-r border-spectre/80"
                    />
                    <span
                      aria-hidden="true"
                      className="pointer-events-none absolute bottom-3 left-3 h-4 w-4 border-b border-l border-spectre/80"
                    />
                    <span
                      aria-hidden="true"
                      className="pointer-events-none absolute right-3 bottom-3 h-4 w-4 border-r border-b border-spectre/80"
                    />
                    {/* Bouton lecture subtil */}
                    <span
                      aria-hidden="true"
                      className="pointer-events-none absolute inset-0 flex items-center justify-center"
                    >
                      <span className="flex h-12 w-12 items-center justify-center rounded-full border border-ivoire/40 bg-nuit/55 pl-0.5 text-sm text-ivoire backdrop-blur-sm transition-transform duration-300 group-hover:scale-110 group-hover:border-spectre">
                        ▶
                      </span>
                    </span>
                  </>
                )}

                {/* Numéro architectural en haut */}
                <span className="absolute top-3 right-3 rounded-[1px] bg-nuit/75 px-2 py-0.5 font-display text-[11px] font-bold tracking-[0.2em] text-[var(--ivoire-74)] backdrop-blur-sm">
                  {media.index}
                </span>
              </div>

              {/* CONTENU EN BAS (alignement strict entre les 3 colonnes) */}
              <div className="flex flex-1 flex-col justify-between p-6 sm:p-7">
                <div>
                  <span
                    className={`text-[10px] font-semibold tracking-[0.26em] uppercase ${media.accent}`}
                  >
                    {media.eyebrow}
                  </span>
                  <h3 className="mt-2 mb-2.5 font-display text-2xl font-extrabold text-ivoire sm:text-3xl">
                    {media.title}
                  </h3>
                  <p className="m-0 text-[14px] leading-relaxed text-[var(--ivoire-74)]">
                    {media.description}
                  </p>
                </div>

                <div className="mt-7">
                  <div className="mb-5 flex flex-wrap gap-2">
                    {media.tags.map((tag) => (
                      <span
                        key={tag}
                        className="rounded-[2px] border border-[var(--filet-doux)] bg-nuit/60 px-2.5 py-1 text-[10px] font-medium tracking-[0.14em] text-[var(--ivoire-46)] uppercase"
                      >
                        {tag}
                      </span>
                    ))}
                  </div>

                  <div className="flex items-center justify-between border-t border-[var(--filet-doux)] pt-4">
                    <span
                      className={`inline-flex items-center gap-2 text-[11px] font-semibold tracking-[0.22em] uppercase transition-colors ${media.ctaColor}`}
                    >
                      {media.cta}
                      <span
                        aria-hidden="true"
                        className="transition-transform group-hover:translate-x-1"
                      >
                        →
                      </span>
                    </span>
                  </div>
                </div>
              </div>
            </Link>
          ))}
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

      {/* FOCUS ÉQUILIBRÉ SUR LES 3 FORMATS */}
      <section
        id="jeu"
        className="lueur-braise relative mx-auto w-full max-w-[1360px] px-4 py-24 sm:px-8 sm:py-28"
      >
        <div className="mb-12 flex flex-col justify-between gap-6 lg:flex-row lg:items-end">
          <div>
            <p className="mb-3 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
              Entrer dans l&apos;expérience
            </p>
            <h2 className="echo m-0 font-display text-3xl leading-tight font-extrabold tracking-[-0.01em] text-ivoire sm:text-5xl">
              Trois formats, trois regards
            </h2>
          </div>
          <p className="m-0 max-w-[460px] text-[15px] leading-relaxed text-[var(--ivoire-74)]">
            Enquêter manette ou clavier en main, lire planche après planche ou
            se laisser porter par l&apos;animation : commencez par la porte qui
            vous appelle.
          </p>
        </div>

        <div className="grid gap-5 lg:grid-cols-3">
          {/* Colonne 1 : Jeu + commandes */}
          <div className="flex flex-col justify-between rounded-[2px] border border-[var(--filet-doux)] bg-encre/55 p-6 sm:p-7">
            <div>
              <span className="text-[10px] font-semibold tracking-[0.26em] text-braise uppercase">
                01 · Jeu · Babylon.js
              </span>
              <h3 className="mt-2 mb-2 font-display text-2xl font-extrabold text-ivoire">
                Observer, interroger, déduire
              </h3>
              <p className="m-0 text-[14px] leading-relaxed text-[var(--ivoire-74)]">
                Sam et Inès ne remarquent pas la même chose devant un même
                indice. Chaque défi réussi efface les cendres d&apos;une pièce
                jusqu&apos;à la sortie.
              </p>

              <dl className="mt-6 mb-0 divide-y divide-[var(--filet-doux)] border-t border-[var(--filet-doux)]">
                {CONTROLS.map((ctrl) => (
                  <div
                    key={ctrl.label}
                    className="flex items-center justify-between gap-3 py-2.5 last:pb-0"
                  >
                    <dd className="m-0 text-[12.5px] text-[var(--ivoire-74)]">
                      {ctrl.label}
                    </dd>
                    <dt className="flex shrink-0 gap-1">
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

            <Link
              href="/game"
              className="mt-7 inline-flex h-11 w-full items-center justify-center gap-2 rounded-[2px] bg-braise px-5 text-[11px] font-semibold tracking-[0.2em] text-nuit uppercase transition-colors hover:bg-braise2"
            >
              <span>Jouer dans le navigateur</span>
              <span aria-hidden="true">→</span>
            </Link>
          </div>

          {/* Colonne 2 : Webtoon */}
          <div className="flex flex-col justify-between rounded-[2px] border border-[var(--filet-doux)] bg-encre/55 p-6 sm:p-7">
            <div>
              <span className="text-[10px] font-semibold tracking-[0.26em] text-braise2 uppercase">
                02 · Webtoon · Épisode 1
              </span>
              <h3 className="mt-2 mb-2 font-display text-2xl font-extrabold text-ivoire">
                Remonter le couloir en 27 planches
              </h3>
              <p className="m-0 text-[14px] leading-relaxed text-[var(--ivoire-74)]">
                Un format pensé pour la lecture verticale, entre monde humain et
                chandelles, qui s&apos;attarde sur les détails et les silences
                de Sam et Inès.
              </p>

              <div className="mt-6 space-y-3 border-t border-[var(--filet-doux)] pt-5">
                <div className="flex items-center justify-between text-[13px]">
                  <span className="text-[var(--ivoire-46)]">Format</span>
                  <span className="font-medium text-ivoire">
                    Scroll vertical
                  </span>
                </div>
                <div className="flex items-center justify-between text-[13px]">
                  <span className="text-[var(--ivoire-46)]">Contenu</span>
                  <span className="font-medium text-ivoire">27 planches</span>
                </div>
                <div className="flex items-center justify-between text-[13px]">
                  <span className="text-[var(--ivoire-46)]">Rôle</span>
                  <span className="font-medium text-ivoire">
                    Récit &amp; indices cachés
                  </span>
                </div>
              </div>

              <div className="mt-6 overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-nuit">
                <img
                  src="/webtoon-sneak-peek/Sam-et-Ines-01.png"
                  alt="Première planche du webtoon Sam et Inès"
                  className="aspect-[16/10] w-full object-cover opacity-90"
                />
              </div>
            </div>

            <Link
              href="/webtoon"
              className="mt-7 inline-flex h-11 w-full items-center justify-center gap-2 rounded-[2px] border border-braise2/70 bg-braise2/10 px-5 text-[11px] font-semibold tracking-[0.2em] text-braise2 uppercase transition-colors hover:bg-braise2 hover:text-nuit"
            >
              <span>Lire le webtoon</span>
              <span aria-hidden="true">→</span>
            </Link>
          </div>

          {/* Colonne 3 : Animation */}
          <div className="flex flex-col justify-between rounded-[2px] border border-[var(--filet-doux)] bg-encre/55 p-6 sm:p-7">
            <div>
              <span className="text-[10px] font-semibold tracking-[0.26em] text-spectre uppercase">
                03 · Série · Pilote
              </span>
              <h3 className="mt-2 mb-2 font-display text-2xl font-extrabold text-ivoire">
                Ressentir le lycée en mouvement
              </h3>
              <p className="m-0 text-[14px] leading-relaxed text-[var(--ivoire-74)]">
                Le pilote donne vie à la façade gothique, à la lumière des
                bougies et à la tension de la boucle temporelle avant la
                sonnerie de 16 h.
              </p>

              <div className="mt-6 space-y-3 border-t border-[var(--filet-doux)] pt-5">
                <div className="flex items-center justify-between text-[13px]">
                  <span className="text-[var(--ivoire-46)]">Format</span>
                  <span className="font-medium text-ivoire">
                    Film d&apos;animation
                  </span>
                </div>
                <div className="flex items-center justify-between text-[13px]">
                  <span className="text-[var(--ivoire-46)]">Durée</span>
                  <span className="font-medium text-ivoire">2 à 4 min</span>
                </div>
                <div className="flex items-center justify-between text-[13px]">
                  <span className="text-[var(--ivoire-46)]">Rôle</span>
                  <span className="font-medium text-ivoire">
                    Atmosphère &amp; rythme
                  </span>
                </div>
              </div>

              <div className="relative mt-6 overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-nuit">
                <img
                  src="/images/miniature.png"
                  alt="Aperçu du pilote d'animation"
                  className="aspect-[16/10] w-full object-cover opacity-85"
                />
                <span
                  aria-hidden="true"
                  className="pointer-events-none absolute top-2 left-2 h-3 w-3 border-t border-l border-spectre/80"
                />
                <span
                  aria-hidden="true"
                  className="pointer-events-none absolute right-2 bottom-2 h-3 w-3 border-r border-b border-spectre/80"
                />
              </div>
            </div>

            <Link
              href="/animation"
              className="mt-7 inline-flex h-11 w-full items-center justify-center gap-2 rounded-[2px] border border-spectre/70 bg-spectre/10 px-5 text-[11px] font-semibold tracking-[0.2em] text-spectre uppercase transition-colors hover:bg-spectre hover:text-nuit"
            >
              <span>Regarder le pilote</span>
              <span aria-hidden="true">→</span>
            </Link>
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
