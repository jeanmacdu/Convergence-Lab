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
    <main className="flex flex-1 flex-col bg-nuit text-ivoire md:py-12">
      <div className="w-full md:mx-auto md:max-w-[800px] md:px-4">
        <header className="px-4 py-6 md:px-0">
          <p className="mb-2 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
            Webtoon · Épisode 1
          </p>
          <h1 className="echo m-0 font-display text-3xl font-extrabold text-ivoire sm:text-5xl">
            Sam &amp; Inès
          </h1>
          <p className="mt-2.5 text-[14.5px] text-[var(--ivoire-74)]">
            Lecture verticale · 17 planches entre le monde humain et le monde
            fantôme.
          </p>
          <div className="filet-h mt-6" aria-hidden="true" />
        </header>

        <div className="flex flex-col overflow-hidden rounded-[2px] md:mt-6 md:border md:border-[var(--filet-doux)]">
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
