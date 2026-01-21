import Link from "next/link";
import { Button } from "~/components/ui/button";
import { ArrowRight, Video, Zap, Scissors, BarChart3 } from "lucide-react";

export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col bg-background selection:bg-primary/10">
      {/* Navigation Preview / Header */}
      <header className="container mx-auto flex h-20 items-center justify-between px-4">
        <div className="font-sans text-xl font-medium tracking-tight">
          <span className="text-foreground">podcast</span>
          <span className="font-light text-gray-500">/</span>
          <span className="text-foreground font-light">clipper</span>
        </div>
        <div className="flex items-center gap-4">
          <Link href="/login">
            <Button variant="ghost">Login</Button>
          </Link>
          <Link href="/signup">
            <Button>Get Started</Button>
          </Link>
        </div>
      </header>

      {/* Hero Section */}
      <section className="container mx-auto flex flex-col items-center justify-center space-y-8 px-4 py-24 text-center sm:py-32">
        <div className="inline-flex items-center rounded-full border border-primary/20 bg-primary/5 px-3 py-1 text-sm font-medium text-primary animate-in fade-in slide-in-from-bottom-4 duration-500">
          <Zap className="mr-2 h-4 w-4" />
          <span>AI-Powered Viral Clips in Seconds</span>
        </div>

        <h1 className="max-w-4xl text-5xl font-extrabold tracking-tight sm:text-7xl">
          Turn Your Podcasts into <span className="text-primary bg-clip-text text-transparent bg-gradient-to-r from-primary to-primary/60">Viral Shorts</span>
        </h1>

        <p className="max-w-2xl text-xl text-muted-foreground sm:text-2xl">
          Automatically detect the best moments, crop the active speaker, and add subtitles. Ready for TikTok, YouTube Shorts, and Reels.
        </p>

        <div className="flex flex-col gap-4 sm:flex-row">
          <Link href="/signup">
            <Button size="lg" className="h-12 px-8 text-lg font-semibold">
              Start Clipping Free
              <ArrowRight className="ml-2 h-5 w-5" />
            </Button>
          </Link>
          <Link href="https://youtu.be/PeFZcvWucoU" target="_blank">
            <Button size="lg" variant="outline" className="h-12 px-8 text-lg font-semibold">
              Watch Demo
            </Button>
          </Link>
        </div>

        {/* Preview Image / Placeholder */}
        <div className="mt-16 w-full max-w-5xl rounded-2xl border border-border bg-card/50 p-4 shadow-2xl backdrop-blur-sm animate-in fade-in zoom-in duration-700">
          <div className="aspect-video rounded-xl bg-muted/50 flex items-center justify-center overflow-hidden">
            <div className="flex flex-col items-center text-muted-foreground">
              <Video className="h-12 w-12 mb-4 opacity-50" />
              <p>Viral Clip Generator Preview</p>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="container mx-auto px-4 py-24">
        <div className="grid grid-cols-1 gap-12 sm:grid-cols-3">
          <div className="space-y-4">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary/10 text-primary">
              <Zap className="h-6 w-6" />
            </div>
            <h3 className="text-xl font-bold">Smart Moment Detection</h3>
            <p className="text-muted-foreground">
              Our AI analyzes transcripts to find the most engaging stories and questions that lead to viral content.
            </p>
          </div>
          <div className="space-y-4">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary/10 text-primary">
              <Scissors className="h-6 w-6" />
            </div>
            <h3 className="text-xl font-bold">Auto speaker Crop</h3>
            <p className="text-muted-foreground">
              Automatically identifies the active speaker and crops the video to vertical format, keeping them in center frame.
            </p>
          </div>
          <div className="space-y-4">
            <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary/10 text-primary">
              <BarChart3 className="h-6 w-6" />
            </div>
            <h3 className="text-xl font-bold">Engagement Optimized</h3>
            <p className="text-muted-foreground">
              Every clip is processed to maximize retention with automatic subtitles and high-resolution rendering.
            </p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="mt-auto border-t py-12">
        <div className="container mx-auto px-4 text-center text-muted-foreground">
          <p>© {new Date().getFullYear()} Podcast Clipper. All rights reserved.</p>
        </div>
      </footer>
    </main>
  );
}
