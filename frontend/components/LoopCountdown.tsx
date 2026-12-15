"use client";

import { useEffect, useState } from "react";

const HOURS = [9, 10, 11, 12, 13, 14, 15, 16] as const;

function pad2(n: number): string {
  return String(n).padStart(2, "0");
}

function getCountdownText(now: Date): string {
  const target = new Date(now);
  target.setHours(16, 0, 0, 0);
  if (now >= target) {
    target.setDate(target.getDate() + 1);
  }
  const seconds = Math.floor((target.getTime() - now.getTime()) / 1000);
  const h = Math.floor(seconds / 3600);
  const m = Math.floor(seconds / 60) % 60;
  const s = seconds % 60;
  return `${pad2(h)}:${pad2(m)}:${pad2(s)}`;
}

export function CountdownTicker() {
  const [countdown, setCountdown] = useState("--:--:--");

  useEffect(() => {
    const update = () => setCountdown(getCountdownText(new Date()));
    update();
    const timer = setInterval(update, 1000);
    return () => clearInterval(timer);
  }, []);

  return (
    <div className="flex flex-wrap justify-center gap-x-6 gap-y-1 bg-amber px-6 py-2.5 font-mono text-[13px] tracking-[0.04em] text-obsidian">
      <span>
        LA BOUCLE RECOMMENCE DANS{" "}
        <strong className="font-medium tabular-nums">{countdown}</strong>
      </span>
      <span>PROTOTYPE JOUABLE DANS LE NAVIGATEUR</span>
    </div>
  );
}

export function LoopHoursTimeline() {
  const [now, setNow] = useState<Date | null>(null);

  useEffect(() => {
    const update = () => setNow(new Date());
    update();
    const timer = setInterval(update, 15000);
    return () => clearInterval(timer);
  }, []);

  const currentHour = now ? now.getHours() : -1;
  const nowLabel = now
    ? `${pad2(now.getHours())}:${pad2(now.getMinutes())}`
    : "15:59";

  return (
    <section className="mx-auto max-w-[1280px] px-4 py-20 sm:px-8 sm:py-24">
      <div className="mb-9 flex flex-wrap items-end justify-between gap-4">
        <h2 className="font-display text-5xl leading-[0.95] font-extrabold text-bone uppercase sm:text-[64px]">
          Sept heures, en boucle
        </h2>
        <span className="font-mono text-[13px] text-steel uppercase">
          IL EST {nowLabel}
        </span>
      </div>

      <div className="grid grid-cols-2 gap-1 sm:grid-cols-4 lg:grid-cols-8">
        {HOURS.map((hour) => {
          const isCurrent = hour === currentHour;
          return (
            <div
              key={hour}
              className={`clip-badge box-border h-16 p-2.5 transition-colors ${
                isCurrent
                  ? "bg-amber text-obsidian"
                  : "bg-charcoal text-bone"
              }`}
            >
              <span className="font-display text-[22px] font-bold">
                {pad2(hour)}:00
              </span>
            </div>
          );
        })}
      </div>

      <div className="mt-7 grid gap-8 md:grid-cols-3">
        <p className="m-0 text-[17px] leading-[1.45] text-sand-muted">
          <span className="mb-1.5 block font-mono text-[13px] text-amber">
            09:00
          </span>
          La sonnerie. La journée commence, encore.
        </p>
        <p className="m-0 text-[17px] leading-[1.45] text-sand-muted">
          <span className="mb-1.5 block font-mono text-[13px] text-amber">
            ??:??
          </span>
          La bascule entre le lycée d&apos;aujourd&apos;hui et celui de 1891.
        </p>
        <p className="m-0 text-[17px] leading-[1.45] text-sand-muted">
          <span className="mb-1.5 block font-mono text-[13px] text-amber">
            16:00
          </span>
          Tout recommence. Sauf les traces.
        </p>
      </div>
    </section>
  );
}
