import type { Metadata } from "next";
import localFont from "next/font/local";
import { Suspense } from "react";
import { Navbar } from "@/components/Navbar";
import "./globals.css";

const shipporiMincho = localFont({
  src: [
    {
      path: "./fonts/ShipporiMincho-Regular.woff",
      weight: "400",
      style: "normal",
    },
    {
      path: "./fonts/ShipporiMincho-SemiBold.woff",
      weight: "600",
      style: "normal",
    },
    {
      path: "./fonts/ShipporiMincho-ExtraBold.woff",
      weight: "800",
      style: "normal",
    },
  ],
  variable: "--font-shippori-mincho",
  display: "swap",
});

const montserrat = localFont({
  src: "./fonts/Montserrat.woff",
  weight: "100 900",
  style: "normal",
  variable: "--font-montserrat",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Echoes of Love — Sam & Inès · La Boucle Temporelle",
  description:
    "Un incendie, deux mondes, une boucle de 09:00 à 16:00. Jeu d'enquête 3D, webtoon et série d'animation.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html
      lang="fr"
      className={`${shipporiMincho.variable} ${montserrat.variable} h-full antialiased`}
    >
      <body className="flex min-h-full flex-col bg-nuit font-sans text-ivoire selection:bg-braise selection:text-nuit">
        <Suspense
          fallback={<div className="h-[72px] bg-nuit" />}
        >
          <Navbar />
        </Suspense>
        <div className="flex flex-1 flex-col">{children}</div>
      </body>
    </html>
  );
}
