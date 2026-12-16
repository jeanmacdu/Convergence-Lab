const TOTAL_PAGES = 17;

const WEBTOON_PANELS = Array.from({ length: TOTAL_PAGES }, (_, index) => {
  const pageNumber = String(index + 1).padStart(4, "0");
  return {
    id: pageNumber,
    src: `/webtoon-pages/Sam-et-Ines-Relief_page-${pageNumber}.jpg`,
    alt: `Sam et Inès Relief - Planche ${pageNumber}`,
  };
});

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
          {WEBTOON_PANELS.map((panel, index) => (
            <section
              key={panel.id}
              aria-label={`Planche ${index + 1}`}
              className="w-full"
            >
              <img
                src={panel.src}
                alt={panel.alt}
                loading={index < 2 ? "eager" : "lazy"}
                decoding="async"
                className="block h-auto w-full select-none"
              />
            </section>
          ))}
        </div>
      </div>
    </main>
  );
}