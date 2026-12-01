import { loadFont as loadMontserrat } from "@remotion/google-fonts/Montserrat";
import { loadFont as loadNunito } from "@remotion/google-fonts/NunitoSans";

export const heading = loadMontserrat("normal", {
  weights: ["600", "700", "800"],
  subsets: ["latin"],
}).fontFamily;

export const body = loadNunito("normal", {
  weights: ["400", "600", "700", "800"],
  subsets: ["latin"],
}).fontFamily;

// Paleta extraída de assets/css/style.css do site
export const C = {
  purple: "#7A00A3",
  purpleDark: "#5c0079",
  purpleDeep: "#3d0066",
  purpleLight: "#9B10C8",
  accent: "#f0abfc",
  orange: "#F97316",
  orangeDark: "#EA580C",
  white: "#ffffff",
};

export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const TRANSITION = 12;
