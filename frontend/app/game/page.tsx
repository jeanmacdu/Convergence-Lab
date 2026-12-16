"use client";

import { useState } from "react";

const GAME_URL = process.env.NEXT_PUBLIC_GAME_URL ?? "https://hometown-tribes-gentleman-pete.trycloudflare.com/";

export default function GamePage() {
  const [reloadKey, setReloadKey] = useState(0);

  return (
    <main className="relative flex-1 overflow-hidden bg-obsidian">
      <button
        type="button"
        onClick={() => setReloadKey((k) => k + 1)}
        title="Recharger le jeu"
        className="absolute top-4 right-4 z-10 border-l-4 border-amber bg-charcoal/90 px-3.5 py-2 font-mono text-xs tracking-[0.14em] text-bone uppercase backdrop-blur-sm transition hover:bg-amber hover:text-obsidian"
      >
        ↻ Recharger
      </button>

      <iframe
        key={reloadKey}
        src={GAME_URL}
        title="Jeu vidéo"
        className="absolute inset-0 h-full w-full border-0"
        allow="fullscreen; autoplay; gamepad"
      />
    </main>
  );
}