// Audio capture: a browser tab (getDisplayMedia) or the microphone
// (getUserMedia), turned into 16 kHz PCM chunks by public/pcm-worklet.js.

import { inCard, meterOrigin } from "./host.ts";

export const SAMPLE_RATE = 16000;

export class CaptureError extends Error {}

export interface Capture {
  stop(): void;
}

// Chrome only offers tab audio alongside video; the video track is never used.
export async function getTabStream(): Promise<MediaStream> {
  if (!navigator.mediaDevices?.getDisplayMedia) {
    throw new CaptureError("This browser cannot share a tab. Use desktop Chrome, or use the microphone.");
  }
  let stream: MediaStream;
  try {
    stream = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: true });
  } catch {
    throw new CaptureError("Tab sharing was cancelled.");
  }
  if (stream.getAudioTracks().length === 0) {
    stream.getTracks().forEach((t) => t.stop());
    throw new CaptureError("Tab audio wasn't shared. Pick the tab again and tick “Share tab audio”.");
  }
  return stream;
}

export async function getMicStream(deviceId = ""): Promise<MediaStream> {
  if (!navigator.mediaDevices?.getUserMedia) {
    throw new CaptureError("This browser cannot use the microphone here. The page must be served over https.");
  }
  try {
    // Voice-call filters treat a TV across the room as noise to remove
    // (Max's live test, 2026-10-07); keep the gain control, drop the filters.
    return await navigator.mediaDevices.getUserMedia({
      audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: true, ...(deviceId ? { deviceId: { exact: deviceId } } : {}) },
    });
  } catch (err) {
    if ((err as Error).name === "NotFoundError" || (err as Error).name === "OverconstrainedError") {
      throw new CaptureError("That microphone was not found.");
    }
    throw new CaptureError(
      inCard
        ? "The microphone is not available in this card. Allow it if you were asked, or open the full meter."
        : "Microphone access was refused.",
    );
  }
}

// Browsers hide the names of input devices until the microphone is allowed.
export async function listMics(): Promise<MediaDeviceInfo[]> {
  const all = (await navigator.mediaDevices?.enumerateDevices?.()) ?? [];
  return all.filter((d) => d.kind === "audioinput" && d.label !== "");
}

// The same averaging as public/pcm-worklet.js, for browsers or frames that
// cannot load it. Position carries over between buffers.
export function downsampler(inputRate: number): (input: Float32Array) => ArrayBuffer {
  const ratio = inputRate / SAMPLE_RATE;
  let acc = 0;
  let sum = 0;
  let count = 0;
  return (input) => {
    const out: number[] = [];
    for (const s of input) {
      sum += s;
      count++;
      acc += 1;
      if (acc >= ratio) {
        acc -= ratio;
        const v = Math.max(-1, Math.min(1, sum / count));
        out.push(v < 0 ? v * 0x8000 : v * 0x7fff);
        sum = 0;
        count = 0;
      }
    }
    return Int16Array.from(out).buffer;
  };
}

// `ctx` must be created inside the click handler so mobile Safari lets it run.
export async function startPcm(
  ctx: AudioContext,
  stream: MediaStream,
  onChunk: (pcm: ArrayBuffer) => void,
  onEnded: () => void,
): Promise<Capture> {
  let node: AudioNode;
  let silence: () => void;
  try {
    await ctx.audioWorklet.addModule(`${meterOrigin}/pcm-worklet.js`);
    const worklet = new AudioWorkletNode(ctx, "pcm-downsampler");
    worklet.port.onmessage = (e: MessageEvent<ArrayBuffer>) => onChunk(e.data);
    silence = () => (worklet.port.onmessage = null);
    node = worklet;
  } catch (err) {
    // A chat host may refuse to load a worklet file into a card. The older
    // node needs no file; it runs on the page's own thread instead.
    console.warn("audio worklet unavailable; using the script processor", err);
    const script = ctx.createScriptProcessor(4096, 1, 1);
    const toPcm = downsampler(ctx.sampleRate);
    script.onaudioprocess = (e) => onChunk(toPcm(e.inputBuffer.getChannelData(0)));
    silence = () => (script.onaudioprocess = null);
    node = script;
  }
  if (ctx.state === "suspended") await ctx.resume();
  const source = ctx.createMediaStreamSource(new MediaStream(stream.getAudioTracks()));
  source.connect(node);
  // The node only runs while connected to the graph; a muted gain keeps the
  // captured audio from playing twice.
  const mute = ctx.createGain();
  mute.gain.value = 0;
  node.connect(mute).connect(ctx.destination);

  // "Stop sharing" in Chrome's bar, or a mic unplugged, ends the session.
  stream.getTracks().forEach((t) => t.addEventListener("ended", onEnded, { once: true }));

  return {
    stop() {
      silence();
      source.disconnect();
      node.disconnect();
      stream.getTracks().forEach((t) => t.stop());
      void ctx.close();
    },
  };
}
