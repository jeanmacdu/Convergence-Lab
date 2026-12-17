"use client";

import { useEffect, useState } from "react";
import { LoopClock } from "@/components/LoopClock";

const HOURS = [
  { h: 9, note: "Sonnerie" },
  { h: 10, note: "" },
  { h: 11, note: "Biblio ouvre" },
  { h: 12, note: "" },
  { h: 13, note: "" },
  { h: 14, note: "Biblio ferme" },
  { h: 15, note: "15h30 horloge" },
  { h: 16, note: "Répétition" },
] as const;

function pad2(n: number): string {
  return String(n).padStart(2, "0");
}

export function LoopHoursTimeline() {
  const [now, setNow] = useState<Date | null>(null);

  useEffect(() => {
    const update = () => setNow(new Date());
    update();
    const timer = setInterval(update, 15000);
    return () => clearInterval(timer);
  }, []);

  const rawHour = now ? now.getHours() + now.getMinutes() / 60 : 16;
  const inWindow = now ? now.getHours() >= 9 && now.getHours() < 16 : false;
  const displayHour = inWindow ? rawHour : 16;
  const progress = Math.max(0, Math.min(1, (displayHour - 9) / 7));
  const nowLabel = now
    ? `${pad2(now.getHours())}:${pad2(now.getMinutes())}`
    : "16:00";

  return (
    <section className="mx-auto w-full max-w-[1360px] px-4 py-24 sm:px-8 sm:py-28">
      <div className="mb-14 flex flex-wrap items-center justify-between gap-6">
        <div className="flex items-center gap-5">
          <LoopClock
            hour={displayHour}
            progress={progress}
            className="h-16 w-16 shrink-0 sm:h-20 sm:w-20"
          />
          <div>
            <p className="mb-2 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
              La boucle temporelle
            </p>
            <h2 className="echo m-0 font-display text-3xl leading-tight font-extrabold tracking-[-0.01em] text-ivoire sm:text-5xl">
              Sept heures, en boucle
            </h2>
          </div>
        </div>

        <div className="text-left sm:text-right">
          <span className="block text-[10px] font-semibold tracking-[0.28em] text-[var(--ivoire-46)] uppercase">
            Heure actuelle
          </span>
          <span className="mt-1 block font-display text-3xl font-semibold tracking-[0.04em] text-braise2 tabular-nums">
            {nowLabel}
          </span>
        </div>
      </div>

      {/* Frise fidèle à frise-boucle-9h-16h.svg */}
      <div className="relative pt-2 pb-4">
        <div className="relative h-px w-full bg-[var(--filet-doux)]">
          <div
            className="absolute top-1/2 left-0 h-[3px] -translate-y-1/2 bg-braise transition-[width] duration-700"
            style={{ width: `${Math.round(progress * 100)}%` }}
          />
        </div>

        <div className="grid grid-cols-4 gap-y-6 sm:grid-cols-8">
          {HOURS.map((item) => {
            const passed = displayHour >= item.h;
            return (
              <div key={item.h} className="relative pt-5">
                <span
                  aria-hidden="true"
                  className={`absolute top-[-6px] left-0 h-3 w-px ${
                    passed ? "bg-braise2" : "bg-[var(--filet)]"
                  }`}
                />
                <span
                  className={`block font-display text-lg font-semibold tabular-nums sm:text-xl ${
                    passed ? "text-ivoire" : "text-[var(--ivoire-46)]"
                  }`}
                >
                  {pad2(item.h)} h
                </span>
                {item.note && (
                  <span className="mt-1 block text-[10px] font-medium tracking-[0.14em] text-braise uppercase">
                    {item.note}
                  </span>
                )}
              </div>
            );
          })}
        </div>
      </div>

      {/* Trois temps de la boucle */}
      <div className="mt-12 grid divide-y divide-[var(--filet-doux)] border-t border-b border-[var(--filet-doux)] md:grid-cols-3 md:divide-x md:divide-y-0">
        <div className="py-6 md:pr-8">
          <span className="text-[10px] font-semibold tracking-[0.28em] text-braise uppercase">
            09:00 · La sonnerie
          </span>
          <p className="mt-2.5 mb-0 text-[14.5px] leading-relaxed text-[var(--ivoire-74)]">
            Sam et Inès se réveillent dans le hall d&apos;entrée. La journée
            recommence, encore.
          </p>
        </div>

        <div className="py-6 md:px-8">
          <span className="text-[10px] font-semibold tracking-[0.28em] text-spectre uppercase">
            11:00 → 14:00 · Les horaires
          </span>
          <p className="mt-2.5 mb-0 text-[14.5px] leading-relaxed text-[var(--ivoire-74)]">
            Les fantômes rejouent leur journée à heure fixe. Chaque pièce et
            chaque témoin a son créneau.
          </p>
        </div>

        <div className="py-6 md:pl-8">
          <span className="text-[10px] font-semibold tracking-[0.28em] text-braise2 uppercase">
            16:00 · La bascule
          </span>
          <p className="mt-2.5 mb-0 text-[14.5px] leading-relaxed text-[var(--ivoire-74)]">
            Tout s&apos;efface et reprend au départ — sauf ce que Sam et Inès
            ont compris.
          </p>
        </div>
      </div>
    </section>
  );
}
