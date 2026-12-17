import Link from "next/link";
import { LoopClock } from "@/components/LoopClock";

export default function AnimationPage() {
  return (
    <main className="lueur-braise relative flex flex-1 items-center justify-center overflow-hidden bg-nuit px-4 py-20 text-ivoire">
      <img
        src="/images/facade-humain.jpg"
        alt=""
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 h-full w-full object-cover opacity-20"
      />
      <div
        aria-hidden="true"
        className="vignette-nuit pointer-events-none absolute inset-0"
      />

      <div className="verre relative z-10 w-full max-w-4xl px-6 py-10 text-center sm:px-10 sm:py-12">
        <div className="mb-5 flex justify-center">
          <LoopClock hour={16} className="h-12 w-12" />
        </div>

        <p className="filets mb-3">Série · Pilote</p>

        <h1 className="echo m-0 font-display text-3xl font-extrabold text-ivoire sm:text-4xl">
          Film d&apos;animation
        </h1>

        <div className="mt-8 overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-nuit/80 shadow-2xl">
          <video
            className="aspect-video w-full object-cover"
            controls
            playsInline
            preload="metadata"
            poster="/images/facade-humain.jpg"
          >
            {/* Remplace par le nom exact de ton fichier dans public/videos/ */}
            <source src="/videos/Avant_la_sonnerie_4K.mp4" type="video/mp4" />
            Votre navigateur ne prend pas en charge la lecture de vidéos.
          </video>
        </div>

        <div className="mt-8 flex flex-wrap justify-center gap-3">
          <Link
            href="/game"
            className="inline-flex h-11 items-center gap-2 rounded-[2px] bg-braise px-6 text-[11px] font-semibold tracking-[0.22em] text-nuit uppercase transition-colors hover:bg-braise2"
          >
            <span>Jouer au prototype</span>
            <span aria-hidden="true">→</span>
          </Link>
          <Link
            href="/"
            className="inline-flex h-11 items-center rounded-[2px] border border-[var(--filet-doux)] bg-nuit/60 px-6 text-[11px] font-semibold tracking-[0.22em] text-ivoire uppercase transition-colors hover:border-braise hover:text-braise2"
          >
            Accueil
          </Link>
        </div>
      </div>
    </main>
  );
}
