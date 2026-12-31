import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "RailSeal Inspection",
  description: "Human-reviewed railway freight seal inspection prototype",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
