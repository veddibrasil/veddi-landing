import React from "react";
import { AbsoluteFill } from "remotion";
import { Background, Headline, Highlight, Screenshot, Sub, Tag } from "../components";

export type ShotSceneProps = {
  tag: string;
  title: string;
  subtitle: string;
  file: string;
  imgW: number;
  imgH: number;
  width: number;
  windowH?: number;
  highlight?: Highlight;
};

export const ShotScene: React.FC<ShotSceneProps> = ({
  tag,
  title,
  subtitle,
  file,
  imgW,
  imgH,
  width,
  windowH,
  highlight,
}) => {
  return (
    <AbsoluteFill>
      <Background />
      {/* Zona segura de Reels: texto a partir de y=230; imagem termina antes de y≈1540 */}
      <div style={{ position: "absolute", left: 80, right: 80, top: 230, display: "flex", flexDirection: "column", gap: 28 }}>
        <div>
          <Tag text={tag} />
        </div>
        <Headline text={title} size={84} delay={4} />
        <Sub text={subtitle} size={42} delay={14} />
      </div>
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 720,
          bottom: 380,
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        <Screenshot
          file={file}
          imgW={imgW}
          imgH={imgH}
          width={width}
          windowH={windowH}
          highlight={highlight}
        />
      </div>
    </AbsoluteFill>
  );
};
