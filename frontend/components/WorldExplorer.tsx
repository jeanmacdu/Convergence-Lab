"use client";

import { useState } from "react";

const ROOMS = [
  {
    id: "hall",
    code: "01",
    name: "Hall d'entrée",
    schedule: "Point de départ · 09:00",
    humanImg: "/images/hall-humain.jpg",
    ghostImg: "/images/hall-fantome.jpg",
    humanDesc:
      "Dalles claires, plantes vertes et grande porte ouverte sur la cour d'automne.",
    ghostDesc:
      "Porte bloquée par les gravats. C'est ici que retentit la sonnerie de chaque boucle.",
  },
  {
    id: "couloir",
    code: "02",
    name: "Couloir",
    schedule: "Horloge arrêtée sur 16:00",
    humanImg: "/images/corridor-humain.jpg",
    ghostImg: "/images/corridor-fantome.jpg",
    humanDesc:
      "Casiers colorés, lumière de fin d'après-midi et portes vers la classe et les livres.",
    ghostDesc:
      "Suie au sol, chandelles et foyer d'incendie sous l'horloge du fond.",
  },
  {
    id: "classe",
    code: "03",
    name: "Salle de classe",
    schedule: "Défi de Sam",
    humanImg: "/images/classe-humain.jpg",
    ghostImg: "/images/classe-fantome.jpg",
    humanDesc:
      "Pupitres alignés, tableau noir intact et cahiers d'élèves au deuxième rang.",
    ghostDesc:
      "Pages brûlées dans les cendres : la piste menant au journal d'Inès.",
  },
  {
    id: "biblio",
    code: "04",
    name: "Bibliothèque",
    schedule: "Ouverte de 11:00 à 14:00",
    humanImg: "/images/biblio-humain.jpg",
    ghostImg: "/images/biblio-fantome.jpg",
    humanDesc:
      "Rayonnages de bois, tables de lecture et registres tenus par Mme Aubert.",
    ghostDesc:
      "Accessible trois heures seulement par boucle pour retrouver la fiche de prêt.",
  },
] as const;

export function WorldExplorer() {
  const [activeId, setActiveId] = useState<(typeof ROOMS)[number]["id"]>("hall");
  const [world, setWorld] = useState<"fantome" | "humain">("fantome");

  const room = ROOMS.find((r) => r.id === activeId) ?? ROOMS[0];
  const isGhost = world === "fantome";

  return (
    <section
      id="mondes"
      className="mx-auto w-full max-w-[1360px] px-4 py-24 sm:px-8 sm:py-28"
    >
      <div className="mb-10 flex flex-col justify-between gap-6 lg:flex-row lg:items-end">
        <div>
          <p className="mb-3 text-[10.5px] font-semibold tracking-[0.28em] text-braise uppercase">
            Le même lieu, deux fois
          </p>
          <h2 className="echo m-0 font-display text-3xl leading-tight font-extrabold tracking-[-0.01em] text-ivoire sm:text-5xl">
            Quatre pièces entre cendres et lumière
          </h2>
        </div>

        {/* Sélecteur Monde Fantôme / Monde Humain */}
        <div
          role="group"
          aria-label="Choisir le monde affiché"
          className="inline-flex self-start rounded-[2px] border border-[var(--filet-doux)] bg-encre/80 p-1"
        >
          <button
            type="button"
            onClick={() => setWorld("fantome")}
            className={`cursor-pointer rounded-[1px] px-4 py-2 text-[10.5px] font-semibold tracking-[0.2em] uppercase transition-colors ${
              isGhost
                ? "bg-spectre/20 text-spectre"
                : "text-[var(--ivoire-46)] hover:text-ivoire"
            }`}
          >
            Monde fantôme
          </button>
          <button
            type="button"
            onClick={() => setWorld("humain")}
            className={`cursor-pointer rounded-[1px] px-4 py-2 text-[10.5px] font-semibold tracking-[0.2em] uppercase transition-colors ${
              !isGhost
                ? "bg-braise/20 text-braise2"
                : "text-[var(--ivoire-46)] hover:text-ivoire"
            }`}
          >
            Monde humain
          </button>
        </div>
      </div>

      {/* Onglets des 4 pièces */}
      <div className="grid grid-cols-2 border-t border-b border-[var(--filet-doux)] md:grid-cols-4">
        {ROOMS.map((r) => {
          const active = r.id === activeId;
          return (
            <button
              key={r.id}
              type="button"
              onClick={() => setActiveId(r.id)}
              className={`group relative cursor-pointer px-4 py-4 text-left transition-colors ${
                active
                  ? "bg-encre/70 text-ivoire"
                  : "text-[var(--ivoire-46)] hover:bg-encre/35 hover:text-ivoire"
              }`}
            >
              {active && (
                <span
                  aria-hidden="true"
                  className={`absolute top-0 right-0 left-0 h-[2px] ${
                    isGhost ? "bg-spectre" : "bg-braise"
                  }`}
                />
              )}
              <span className="block text-[9.5px] font-semibold tracking-[0.24em] text-braise uppercase">
                {r.code}
              </span>
              <span className="mt-1 block font-display text-lg font-bold">
                {r.name}
              </span>
            </button>
          );
        })}
      </div>

      {/* Aperçu principal 16:9 */}
      <div className="relative mt-6 overflow-hidden rounded-[2px] border border-[var(--filet-doux)] bg-encre">
        <div className="relative aspect-video w-full overflow-hidden">
          <img
            src={isGhost ? room.ghostImg : room.humanImg}
            alt={`${room.name} — ${isGhost ? "monde fantôme" : "monde humain"}`}
            className="h-full w-full object-cover transition-opacity duration-500"
          />
          <div
            aria-hidden="true"
            className="vignette-nuit pointer-events-none absolute inset-0"
          />
        </div>

        <div className="flex flex-col justify-between gap-4 border-t border-[var(--filet-doux)] bg-nuit/90 px-6 py-5 sm:flex-row sm:items-center">
          <div>
            <span
              className={`text-[10px] font-semibold tracking-[0.26em] uppercase ${
                isGhost ? "text-spectre" : "text-braise2"
              }`}
            >
              {room.schedule}
            </span>
            <p className="mt-1.5 mb-0 text-[14.5px] leading-relaxed text-[var(--ivoire-74)]">
              {isGhost ? room.ghostDesc : room.humanDesc}
            </p>
          </div>
          <span className="shrink-0 text-[10px] font-semibold tracking-[0.24em] text-[var(--ivoire-46)] uppercase">
            Rendu Blender · Jeu 3D
          </span>
        </div>
      </div>
    </section>
  );
}
