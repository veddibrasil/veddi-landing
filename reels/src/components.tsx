import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { body, C, heading } from "./theme";

const EASE = Easing.bezier(0.16, 1, 0.3, 1);

export const Background: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(165deg, ${C.purpleDeep} 0%, ${C.purple} 62%, ${C.purpleLight} 100%)`,
      }}
    >
      <div
        style={{
          position: "absolute",
          width: 900,
          height: 900,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${C.orange}55 0%, transparent 68%)`,
          left: -300,
          top: interpolate(frame, [0, 300], [1250, 1100], { extrapolateRight: "clamp" }),
        }}
      />
      <div
        style={{
          position: "absolute",
          width: 800,
          height: 800,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${C.accent}40 0%, transparent 68%)`,
          right: -300,
          top: interpolate(frame, [0, 300], [-200, -80], { extrapolateRight: "clamp" }),
        }}
      />
    </AbsoluteFill>
  );
};

export const BrandMark: React.FC<{ size: number }> = ({ size }) => (
  <div
    style={{
      width: size,
      height: size,
      borderRadius: size * 0.26,
      background: C.white,
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      boxShadow: "0 24px 60px rgba(0,0,0,.35)",
    }}
  >
    <Img
      src={staticFile("img/veddi_logo_sem_fundo.png")}
      style={{ width: size * 0.9, height: size * 0.9, objectFit: "contain" }}
    />
  </div>
);

export const Tag: React.FC<{ text: string; delay?: number }> = ({ text, delay = 0 }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        display: "inline-block",
        padding: "16px 34px",
        borderRadius: 999,
        background: C.orange,
        color: C.white,
        fontFamily: heading,
        fontWeight: 700,
        fontSize: 36,
        letterSpacing: 0.5,
        opacity: interpolate(frame, [delay, delay + 14], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        }),
        translate: interpolate(frame, [delay, delay + 20], ["0px 40px", "0px 0px"], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: EASE,
        }),
      }}
    >
      {text}
    </div>
  );
};

export const Headline: React.FC<{
  text: string;
  size?: number;
  delay?: number;
  align?: "left" | "center";
}> = ({ text, size = 84, delay = 0, align = "left" }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        fontFamily: heading,
        fontWeight: 800,
        fontSize: size,
        lineHeight: 1.08,
        color: C.white,
        textAlign: align,
        opacity: interpolate(frame, [delay, delay + 16], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        }),
        translate: interpolate(frame, [delay, delay + 24], ["0px 60px", "0px 0px"], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: EASE,
        }),
      }}
    >
      {text}
    </div>
  );
};

export const Sub: React.FC<{
  text: string;
  size?: number;
  delay?: number;
  align?: "left" | "center";
}> = ({ text, size = 42, delay = 0, align = "left" }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        fontFamily: body,
        fontWeight: 600,
        fontSize: size,
        lineHeight: 1.3,
        color: "rgba(255,255,255,.88)",
        textAlign: align,
        opacity: interpolate(frame, [delay, delay + 16], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        }),
        translate: interpolate(frame, [delay, delay + 24], ["0px 40px", "0px 0px"], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: EASE,
        }),
      }}
    >
      {text}
    </div>
  );
};

export type Highlight = { x: number; y: number; w: number; h: number };

/** Print do sistema dentro de um cartão, com entrada animada, pan opcional e destaque laranja. */
export const Screenshot: React.FC<{
  file: string;
  imgW: number;
  imgH: number;
  width: number;
  windowH?: number; // se definido, mostra só uma janela e rola a imagem
  highlight?: Highlight;
  delay?: number;
}> = ({ file, imgW, imgH, width, windowH, highlight, delay = 10 }) => {
  const frame = useCurrentFrame();
  const height = (width * imgH) / imgW;
  const boxH = windowH ?? height;
  const maxScroll = Math.max(0, height - boxH);

  const enter = interpolate(frame, [delay, delay + 28], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE,
  });
  const scrollY = interpolate(frame, [delay + 30, delay + 110], [0, maxScroll], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.inOut(Easing.quad),
  });
  const pulse = interpolate(Math.sin((frame - delay) / 6), [-1, 1], [0.6, 1]);
  const hlIn = interpolate(frame, [delay + 38, delay + 52], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE,
  });

  return (
    <div
      style={{
        width,
        height: boxH,
        borderRadius: 36,
        overflow: "hidden",
        background: C.white,
        position: "relative",
        boxShadow: "0 40px 90px rgba(20,0,40,.55), 0 0 0 6px rgba(255,255,255,.18)",
        opacity: enter,
        translate: interpolate(enter, [0, 1], ["0px 140px", "0px 0px"]),
        scale: interpolate(enter, [0, 1], [0.92, 1]),
      }}
    >
      <Img
        src={staticFile(`img/${file}.webp`)}
        style={{
          width,
          height,
          position: "absolute",
          left: 0,
          top: -scrollY,
        }}
      />
      {highlight ? (
        <div
          style={{
            position: "absolute",
            left: highlight.x * width - 10,
            top: highlight.y * height - 10 - scrollY,
            width: highlight.w * width + 20,
            height: highlight.h * height + 20,
            borderRadius: 22,
            border: `8px solid ${C.orange}`,
            boxShadow: `0 0 ${50 * pulse}px ${C.orange}`,
            opacity: hlIn,
            scale: interpolate(hlIn, [0, 1], [1.12, 1]),
          }}
        />
      ) : null}
    </div>
  );
};
