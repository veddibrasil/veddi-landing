import React from "react";
import { linearTiming, TransitionSeries } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { IntroScene } from "./scenes/IntroScene";
import { OutroScene, Chip } from "./scenes/OutroScene";
import { ShotScene, ShotSceneProps } from "./scenes/ShotScene";
import { TRANSITION } from "./theme";

export type ReelProps = {
  intro: { headline: string; subtitle: string };
  shots: ShotSceneProps[];
  outro: { headline: string; subtitle: string; chips: Chip[]; cta: string };
};

const INTRO = 90;
const SHOT = 135;
const OUTRO = 150;

export const reelDuration = (shots: number) =>
  INTRO + shots * SHOT + OUTRO - (shots + 1) * TRANSITION;

export const Reel: React.FC<ReelProps> = ({ intro, shots, outro }) => {
  const timing = linearTiming({ durationInFrames: TRANSITION });
  const items: React.ReactNode[] = [];

  items.push(
    <TransitionSeries.Sequence key="intro" name="Abertura" durationInFrames={INTRO}>
      <IntroScene {...intro} />
    </TransitionSeries.Sequence>,
  );

  shots.forEach((s, i) => {
    items.push(
      <TransitionSeries.Transition
        key={`t${i}`}
        presentation={i % 2 === 0 ? slide({ direction: "from-right" }) : fade()}
        timing={timing}
      />,
      <TransitionSeries.Sequence key={`s${i}`} name={s.tag} durationInFrames={SHOT}>
        <ShotScene {...s} />
      </TransitionSeries.Sequence>,
    );
  });

  items.push(
    <TransitionSeries.Transition key="tout" presentation={fade()} timing={timing} />,
    <TransitionSeries.Sequence key="outro" name="Chamada final" durationInFrames={OUTRO}>
      <OutroScene {...outro} />
    </TransitionSeries.Sequence>,
  );

  return <TransitionSeries>{items}</TransitionSeries>;
};
