"use client";

import { useEffect, useRef } from "react";

interface EmberParticle {
  x: number;
  y: number;
  v: number;
  d: number;
  r: number;
  life: number;
  duration: number;
  bright: boolean;
}

export function EmbersCanvas({ className = "" }: { className?: string }) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let particles: EmberParticle[] = [];
    let prevTime = performance.now();
    let rafId = 0;

    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      const dpr = Math.min(2, window.devicePixelRatio || 1);
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    resize();
    window.addEventListener("resize", resize);

    const tick = (now: number) => {
      rafId = requestAnimationFrame(tick);
      const dt = Math.min(0.05, (now - prevTime) / 1000 || 0);
      prevTime = now;

      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      if (!w || !h) return;

      ctx.clearRect(0, 0, w, h);

      if (particles.length < 55 && Math.random() < 0.45) {
        particles.push({
          x: w * (0.12 + 0.76 * Math.random()),
          y: h * (0.68 + 0.35 * Math.random()),
          v: 14 + 34 * Math.random(),
          d: Math.random() * Math.PI * 2,
          r: 0.7 + 1.5 * Math.random(),
          life: 0,
          duration: 3 + 4 * Math.random(),
          bright: Math.random() < 0.28,
        });
      }

      ctx.globalCompositeOperation = "lighter";
      particles = particles.filter((p) => {
        p.life += dt;
        return p.life < p.duration;
      });

      for (const p of particles) {
        p.y -= p.v * dt;
        p.d += dt * 1.3;
        p.x += Math.sin(p.d) * 9 * dt;
        const progress = p.life / p.duration;
        const alpha = Math.sin(Math.PI * progress) * (p.bright ? 0.85 : 0.6);
        ctx.fillStyle = p.bright
          ? `rgba(255, 196, 130, ${alpha})`
          : `rgba(232, 116, 52, ${alpha})`;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r * (1 - 0.5 * progress), 0, Math.PI * 2);
        ctx.fill();
      }
    };

    rafId = requestAnimationFrame(tick);

    return () => {
      cancelAnimationFrame(rafId);
      window.removeEventListener("resize", resize);
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      aria-hidden="true"
      className={`pointer-events-none ${className}`}
    />
  );
}
