"use client";

import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { EmbersCanvas } from "@/components/EmbersCanvas";

export function CorridorShowcase() {
  const [seam, setSeam] = useState(50);
  const [dragging, setDragging] = useState(false);
  const sectionRef = useRef<HTMLElement | null>(null);

  const cycleMode = useCallback(() => {
    setSeam((prev) => (prev > 75 ? 0 : prev < 25 ? 50 : 100));
  }, []);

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
  }, [cycleMode]);

  const updateFromPointer = (clientX: number) => {
    const el = sectionRef.current;
    if (!el) return;
    const rect = el.getBoundingClientRect();
    const pct = ((clientX - rect.left) / rect.width) * 100;
    setSeam(Math.max(4, Math.min(96, pct)));
  };

  return (
    <section
      ref={sectionRef}
      id="top"
      onPointerMove={(e) => {
        if (dragging) updateFromPointer(e.clientX);
      }}
      onPointerUp={() => setDragging(false)}
      onPointerCancel={() => setDragging(false)}
      className="relative flex min-h-[calc(100svh-64px)] flex-col justify-end overflow-hidden bg-nuit select-none"
    >
      {/* COUCHE 1 : MONDE HUMAIN */}
      <img
        src="/images/corridor-humain.jpg"
        alt="Le couloir du lycée dans le monde humain"
        draggable={false}
        className="pointer-events-none absolute inset-0 h-full w-full object-cover object-center"
      />

      {/* COUCHE 2 : MONDE FANTÔME (découpé par seam) */}
      <div
        className={`pointer-events-none absolute inset-0 ${
          dragging
            ? ""
            : "transition-[clip-path] duration-700 ease-[cubic-bezier(.7,0,.2,1)]"
        }`}
        style={{ clipPath: `inset(0 0 0 ${seam}%)` }}
      >
        <img
          src="/images/corridor-fantome.jpg"
          alt="Le même couloir dans le monde fantôme"
          draggable={false}
          className="h-full w-full object-cover object-center"
        />
      </div>

      {/* Dégradé cinématique pleine largeur pour une lisibilité sans boîte */}
      <div
        aria-hidden="true"
        className="vignette-nuit pointer-events-none absolute inset-0 z-[1]"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 z-[1] bg-gradient-to-t from-nuit via-nuit/55 to-nuit/15"
      />

      {/* Braises subtiles */}
      <EmbersCanvas className="absolute inset-0 z-[2] h-full w-full" />

      {/* Couture verticale interactive */}
      <div
        aria-hidden="true"
        className={`pointer-events-none absolute inset-y-0 z-10 w-px bg-braise/90 shadow-[0_0_18px_rgba(224,102,46,0.9)] ${
          dragging
            ? ""
            : "transition-[left] duration-700 ease-[cubic-bezier(.7,0,.2,1)]"
        }`}
        style={{ left: `${seam}%` }}
      />

      {/* Poignée de glissement centrale */}
      <button
        type="button"
        aria-label="Glisser pour comparer monde humain et monde fantôme"
        onPointerDown={(e) => {
          e.stopPropagation();
          e.currentTarget.setPointerCapture(e.pointerId);
          setDragging(true);
          updateFromPointer(e.clientX);
        }}
        style={{ left: `${seam}%` }}
        className={`verre absolute top-[38%] z-20 flex h-9 w-9 -translate-x-1/2 -translate-y-1/2 cursor-ew-resize items-center justify-center text-[10px] font-semibold text-braise2 hover:border-braise ${
          dragging
            ? ""
            : "transition-[left] duration-700 ease-[cubic-bezier(.7,0,.2,1)]"
        }`}
      >
        ⇄
      </button>

      {/* Indicateurs discrets des deux mondes en haut */}
      <div className="pointer-events-none absolute inset-x-0 top-6 z-10 mx-auto flex max-w-[1360px] items-center justify-between px-4 sm:px-8">
        <span className="inline-flex items-center gap-2 text-[10px] font-semibold tracking-[0.26em] text-ivoire/85 uppercase drop-shadow">
          <span className="h-1.5 w-1.5 rounded-full bg-braise2" />
          Monde humain
        </span>
        <span className="inline-flex items-center gap-2 text-[10px] font-semibold tracking-[0.26em] text-spectre uppercase drop-shadow">
          Monde fantôme
          <span className="h-1.5 w-1.5 rounded-full bg-spectre" />
        </span>
      </div>

      {/* Contenu éditorial ouvert en bas du cadre */}
      <div className="relative z-10 mx-auto w-full max-w-[1360px] px-4 pt-40 pb-12 sm:px-8 sm:pb-16">
        <div className="flex flex-col justify-between gap-8 lg:flex-row lg:items-end">
          <div className="max-w-[660px]">
            <p className="mb-4 inline-flex items-center gap-3 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
              <span>Un lycée</span>
              <span className="h-px w-6 bg-[var(--filet)]" aria-hidden="true" />
              <span>Deux mondes</span>
              <span className="h-px w-6 bg-[var(--filet)]" aria-hidden="true" />
              <span>09:00 → 16:00</span>
            </p>

            <img
              src="/images/logo-compact.webp"
              alt="Echoes of Love"
              width={1100}
              height={324}
              className="-ml-2 mb-3 h-auto w-full max-w-[290px] object-contain sm:max-w-[350px]"
            />

            <h1 className="echo m-0 font-display text-[clamp(2.2rem,4.6vw,4rem)] leading-[1.02] font-extrabold tracking-[-0.01em] text-ivoire">
              Sam &amp; Inès{" "}
              <span className="font-semibold text-spectre/90">
                et la Boucle Temporelle
              </span>
            </h1>

            <p className="mt-4 max-w-[540px] text-[15px] leading-relaxed text-[var(--ivoire-74)] sm:text-base">
              Un incendie a arrêté l&apos;horloge du lycée sur 16 h. Prisonniers
              d&apos;une boucle de dix minutes parmi les fantômes, ils n&apos;ont que
              ce qu&apos;ils comprennent pour retrouver le monde humain.
            </p>

            <div className="mt-7 flex flex-wrap items-center gap-4">
              <Link
                href="/game"
                className="inline-flex h-12 items-center gap-3 rounded-[2px] bg-braise px-7 text-[11px] font-semibold tracking-[0.22em] text-nuit uppercase transition-colors hover:bg-braise2"
              >
                <span>Lancer le jeu</span>
                <span aria-hidden="true">→</span>
              </Link>
              <a
                href="#mondes"
                className="inline-flex h-12 items-center rounded-[2px] border border-[var(--filet)] bg-nuit/55 px-6 text-[11px] font-semibold tracking-[0.22em] text-ivoire uppercase backdrop-blur-md transition-colors hover:border-braise hover:text-braise2"
              >
                Explorer le lycée
              </a>
            </div>
          </div>

          {/* Contrôle de bascule rapide */}
          <div className="flex items-center gap-2 self-start lg:self-end">
            <button
              type="button"
              onClick={cycleMode}
              className="verre inline-flex h-11 cursor-pointer items-center gap-3 px-4 text-[10.5px] font-semibold tracking-[0.2em] text-ivoire uppercase transition-colors hover:text-braise2"
            >
              <span className="keycap keycap-active !h-6 !min-w-[26px]">E</span>
              <span>
                {seam > 75
                  ? "Révéler les fantômes"
                  : seam < 25
                    ? "Partager l'écran"
                    : "Tout en humain"}
              </span>
            </button>
          </div>
        </div>
      </div>

      <div className="filet-h relative z-10" aria-hidden="true" />
    </section>
  );
}
