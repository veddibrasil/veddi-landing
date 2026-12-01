import { Composition } from "remotion";
import { Reel, reelDuration } from "./Reel";
import { reel1, reel2, reel3, reel4 } from "./reels";
import { FPS, H, W } from "./theme";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="Reel1-Vendas"
        component={Reel}
        defaultProps={reel1}
        width={W}
        height={H}
        fps={FPS}
        durationInFrames={reelDuration(reel1.shots.length)}
      />
      <Composition
        id="Reel2-Operacao"
        component={Reel}
        defaultProps={reel2}
        width={W}
        height={H}
        fps={FPS}
        durationInFrames={reelDuration(reel2.shots.length)}
      />
      <Composition
        id="Reel3-Crescimento"
        component={Reel}
        defaultProps={reel3}
        width={W}
        height={H}
        fps={FPS}
        durationInFrames={reelDuration(reel3.shots.length)}
      />
      <Composition
        id="Reel4-Rotina"
        component={Reel}
        defaultProps={reel4}
        width={W}
        height={H}
        fps={FPS}
        durationInFrames={reelDuration(reel4.shots.length)}
      />
    </>
  );
};
