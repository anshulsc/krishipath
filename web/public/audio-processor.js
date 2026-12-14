// AudioWorkletProcessor for 16kHz Int16 PCM capture -> Gemini Live API
class PcmCaptureProcessor extends AudioWorkletProcessor {
  constructor() {
    super();
    this._buffer = [];
    this._targetChunkSize = 2048; // ~128ms at 16kHz
  }

  process(inputs) {
    const input = inputs[0];
    if (!input || !input[0]) return true;
    const channel = input[0];

    // Calculate simple RMS energy for live waveform visualization
    let sumSq = 0;
    for (let i = 0; i < channel.length; i++) {
      const s = Math.max(-1, Math.min(1, channel[i]));
      sumSq += s * s;
      this._buffer.push(s);
    }
    const rms = Math.sqrt(sumSq / channel.length);

    if (this._buffer.length >= this._targetChunkSize) {
      // Downsample from AudioContext sampleRate to 16000 Hz
      const ratio = sampleRate / 16000;
      const outLen = Math.floor(this._buffer.length / ratio);
      const pcm16 = new Int16Array(outLen);
      for (let i = 0; i < outLen; i++) {
        const idx = Math.floor(i * ratio);
        const val = Math.max(-1, Math.min(1, this._buffer[idx] || 0));
        pcm16[i] = val < 0 ? val * 0x8000 : val * 0x7fff;
      }
      this._buffer = this._buffer.slice(Math.floor(outLen * ratio));
      this.port.postMessage({ pcm16: pcm16.buffer, rms }, [pcm16.buffer]);
    }
    return true;
  }
}

registerProcessor('pcm-capture-processor', PcmCaptureProcessor);
