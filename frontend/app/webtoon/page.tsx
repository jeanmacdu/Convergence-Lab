const WEBTOON_PANELS = [
  {
    id: "01",
    bg: "bg-bone",
    text: "text-obsidian/70",
    height: "h-[72vh] min-h-[520px]",
  },
  {
    id: "02",
    bg: "bg-amber",
    text: "text-obsidian/80",
    height: "h-[82vh] min-h-[580px]",
  },
  {
    id: "03",
    bg: "bg-forest",
    text: "text-bone/75",
    height: "h-[76vh] min-h-[540px]",
  },
  {
    id: "04",
    bg: "bg-slate",
    text: "text-ice/80",
    height: "h-[85vh] min-h-[600px]",
  },
  {
    id: "05",
    bg: "bg-charcoal",
    text: "text-bone/70",
    height: "h-[90vh] min-h-[640px]",
  },
  {
    id: "06",
    bg: "bg-ice",
    text: "text-obsidian/75",
    height: "h-[72vh] min-h-[520px]",
  },
];

export default function WebtoonPage() {
  return (
    <main className="flex flex-1 flex-col bg-obsidian md:py-12">
      <div className="w-full md:mx-auto md:max-w-[800px] md:px-4">
        <header className="border-b border-slate px-4 py-6 md:px-0">
          <p className="font-mono text-xs tracking-[0.14em] text-amber uppercase">
            /webtoon · Lecture verticale
          </p>
          <h1 className="mt-1 font-display text-4xl font-extrabold text-bone uppercase sm:text-5xl">
            Webtoon
          </h1>
          <p className="mt-2 text-sm text-ash">
            Contenu à venir — espace réservé pour les planches du webtoon.
          </p>
        </header>

        <div className="flex flex-col md:mt-6 md:border md:border-slate">
          {WEBTOON_PANELS.map((panel) => (
            <section
              key={panel.id}
              aria-label={`Planche ${panel.id}`}
              className={`relative flex w-full items-end justify-between p-5 ${panel.bg} ${panel.height}`}
            >
              <span
                className={`font-mono text-xs tracking-[0.12em] uppercase ${panel.text}`}
              >
                Planche {panel.id} · Placeholder
              </span>
            </section>
          ))}
        </div>
      </div>
    </main>
  );
}
