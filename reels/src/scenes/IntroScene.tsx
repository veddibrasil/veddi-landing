import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";
import { Background, BrandMark, Headline, Sub } from "../components";
import { C, heading } from "../theme";

export const IntroScene: React.FC<{ headline: string; subtitle: string }> = ({ headline, subtitle }) => {
  const frame = useCurrentFrame();
  const pop = interpolate(frame, [0, 24], [0, 1], {
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.34, 1.56, 0.64, 1),
  });
  return (
    <AbsoluteFill>
      <Background />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: "0 80px", gap: 40 }}>
        <div style={{ scale: pop, opacity: interpolate(frame, [0, 10], [0, 1], { extrapolateRight: "clamp" }) }}>
          <BrandMark size={260} />
        </div>
        <div
          style={{
            fontFamily: heading,
            fontWeight: 800,
            fontSize: 150,
            color: C.white,
            letterSpacing: -4,
            lineHeight: 1,
            opacity: interpolate(frame, [8, 22], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
            translate: interpolate(frame, [8, 30], ["0px 40px", "0px 0px"], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
              easing: Easing.bezier(0.16, 1, 0.3, 1),
            }),
          }}
        >
          veddi
        </div>
        <div style={{ height: 24 }} />
        <Headline text={headline} size={88} delay={22} align="center" />
        <Sub text={subtitle} size={44} delay={34} align="center" />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
