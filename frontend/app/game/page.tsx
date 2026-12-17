"use client";

import { useState } from "react";

const GAME_URL =
  process.env.NEXT_PUBLIC_GAME_URL ??
  "https://hometown-tribes-gentleman-pete.trycloudflare.com/";

export default function GamePage() {
  const [reloadKey, setReloadKey] = useState(0);

  return (
    <main className="relative flex-1 overflow-hidden bg-nuit">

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
