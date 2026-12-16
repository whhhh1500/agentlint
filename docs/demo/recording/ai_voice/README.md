# AI voiceover draft (edge-tts), for review only

The user asked on 2026-12-16 to use a free AI voice instead of recording. The challenge page says the video
"must include the Entrant explaining the Project (not AI generated)", so this draft is **not** submitted anywhere.

- Voice: edge-tts `en-US-AndrewNeural`, rate +0% (default pace), 8 segments from `narration_segments.txt`.
- Post-processing per segment: trim leading/trailing silence, high-pass 80 Hz, loudnorm I=-16 LUFS / TP=-1.5.
- `seg01.wav` ... `seg08.wav` are ignored by git (`recording/.gitignore`); regenerate with:
  ```bash
  /workspace/venvs/tts/bin/edge-tts --voice en-US-AndrewNeural --text "<segment text>" --write-media segNN.mp3
  ffmpeg -i segNN.mp3 -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,highpass=f=80,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -ac 1 segNN.wav
  ```
- Render: `NARRATION_DIR=docs/demo/recording/ai_voice python3 docs/demo/recording/ai_voice/render_cached_survey.py`
  from the repo root. `render_cached_survey.py` runs `make_video.py` but uses the committed 2026-12-13 survey snapshot
  (120 networks / 12 MUST failures / 88 with findings) and the committed issue #52 state, because a live re-survey on
  2026-12-16 gave 166 / 52 / 133 and would contradict the narration. It writes `docs/demo/agentlint_demo.mp4`;
  the AI-voice result was copied to `agentlint_demo_ai_voice.mp4` (1:29) and the old draft restored.
