import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";
import { Background, BrandMark, Headline, Sub } from "../components";
import { body, C, heading } from "../theme";

export type Chip = { name: string; price: string; note: string };

export const OutroScene: React.FC<{
  headline: string;
  subtitle: string;
  chips: Chip[];
  cta: string;
}> = ({ headline, subtitle, chips, cta }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Background />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: "0 70px", gap: 36 }}>
        <div
          style={{
            scale: interpolate(frame, [0, 20], [0.6, 1], {
              extrapolateRight: "clamp",
              easing: Easing.bezier(0.34, 1.56, 0.64, 1),
            }),
          }}
        >
          <BrandMark size={190} />
        </div>
        <Headline text={headline} size={84} delay={6} align="center" />
        <Sub text={subtitle} size={42} delay={14} align="center" />
        <div style={{ display: "flex", gap: 22, marginTop: 10 }}>
          {chips.map((c, i) => {
            const d = 22 + i * 7;
            return (
              <div
                key={c.name}
                style={{
                  width: 300,
                  borderRadius: 32,
                  background: C.white,
                  padding: "28px 12px",
                  textAlign: "center",
                  boxShadow: "0 24px 60px rgba(20,0,40,.4)",
                  opacity: interpolate(frame, [d, d + 14], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
                  translate: interpolate(frame, [d, d + 22], ["0px 70px", "0px 0px"], {
                    extrapolateLeft: "clamp",
                    extrapolateRight: "clamp",
                    easing: Easing.bezier(0.16, 1, 0.3, 1),
                  }),
                }}
              >
                <div style={{ fontFamily: heading, fontWeight: 700, fontSize: 34, color: C.purple }}>{c.name}</div>
                <div style={{ fontFamily: heading, fontWeight: 800, fontSize: 62, color: C.purpleDeep, lineHeight: 1.15 }}>
                  {c.price}
                </div>
                <div style={{ fontFamily: body, fontWeight: 600, fontSize: 28, color: "#555" }}>{c.note}</div>
              </div>
            );
          })}
        </div>
        <div
          style={{
            marginTop: 20,
            padding: "28px 64px",
            borderRadius: 999,
            background: C.orange,
            color: C.white,
            fontFamily: heading,
            fontWeight: 800,
            fontSize: 54,
            opacity: interpolate(frame, [48, 62], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
            scale: interpolate(Math.sin(frame / 7), [-1, 1], [1, 1.05]),
          }}
        >
          {cta}
        </div>
        <Sub text="veddi.com.br · link na bio" size={42} delay={58} align="center" />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
