# AgentLint demo — narration recording guide / 录音指南

## Why a human voice is required / 为什么必须本人录音
Devpost challenge page, "What to Submit" (https://cognizant-agenticweb.devpost.com/, checked 2026-12-14):

> Include a video of you demonstrating your Project in a browser. The video portion of the Submission:
> should be less than two (2) minutes … should include footage that shows the Project running in a web browser
> **must include the Entrant explaining the Project (not AI generated)**
> must be uploaded to and made publicly visible on YouTube …

Official rules (https://cognizant-agenticweb.devpost.com/rules): "should include the Entrant explaining the Project".
So TTS narration is not acceptable. On-camera face is **not** required (no rule asks for it); the voice must be yours.
所以 TTS 旁白不行；规则没要求露脸，只要本人声音讲解。

## 录音步骤（约 10 分钟）
1. 手机语音备忘录 / 电脑录音均可，安静房间，嘴离麦克风约 20 cm。
2. 按下面 1–8 段**一口气录完一条**，每段之间**停顿约 2 秒**（切分靠这个停顿）；读错了就停 2 秒从该段开头重读，事后删掉那段多余的即可（或整条重录）。
3. 语速自然即可：全部约 235 词，150 词/分钟约 1:42，130 词/分钟约 1:55；整片硬上限 1:58（超了脚本会报错，再读快一点）。
4. 把录音文件（m4a/mp3/wav 都行）放到 box 上，例如 `/workspace/earn/agenticweb/video/take.m4a`，然后：
   ```bash
   cd /workspace/earn/agenticweb/entry
   python3 docs/demo/recording/split_take.py /workspace/earn/agenticweb/video/take.m4a /workspace/earn/agenticweb/video/segs --render
   ```
   它会切成 seg01–seg08.wav、做响度标准化，再用 `make_video.py` 按你的语音时长重新对齐画面和字幕，输出 `docs/demo/agentlint_demo.mp4`（1920×1080）。
5. 也可以分 8 个文件录，命名 seg01.wav…seg08.wav 放一个目录，运行 `NARRATION_DIR=<目录> python3 docs/demo/make_video.py`。

## Teleprompter — read this / 照念稿
(Pronunciation: **CORS** = "cors" like "course"; **CI** = "C-I"; **Node** = "node"; **Apache** = "uh-PATCH-ee"; **origin** = "OR-ih-jin".)

**1.** Hi, I'm Shuai, and I built AgentLint. Can other agents actually call your agentic website?

*(pause 2 s)*

**2.** Most mistakes are invisible from your own origin. I ran AgentLint on all 120 networks in the challenge list: 12 fail a must-level check, and 88 have at least one failure or warning. A public board shows the results, refreshed daily.

*(pause 2 s)*

**3.** On November 30, even the challenge's own widget scored 0 from another origin: its manifest sent no CORS header. It has since been fixed and now scores 98.

*(pause 2 s)*

**4.** Here is the broken demo site: 64 out of 100. Each row names the check, the spec section, and the exact fix, like a leaked API key.

*(pause 2 s)*

**5.** The same checker runs in Node for CI. AgentLint checks itself: 100 out of 100. The broken demo gets 68 and exits with code 1. A GitHub Action posts the report on pull requests.

*(pause 2 s)*

**6.** One checker module, 28 checks, shared by the page and the CLI. It reuses the reference runtime's own parser and validator, so a pass means the runtime will accept your network. AgentLint is itself an agentic website.

*(pause 2 s)*

**7.** Ask AgentLint explains any failure with the spec text and can check another site, but only after you approve the destination. Your key stays in your browser.

*(pause 2 s)*

**8.** To use it, open the site and paste your network URL, or run it in CI. It is open source under Apache 2.0. Thanks for watching.

> Numbers (120 / 12 / 88 / 98 / 64 / 68 / 28) come from the live runs of 2026-12-13. If `make_video.py` is re-run
> later and the numbers change, read the regenerated `docs/demo/DEMO_SCRIPT.md` instead (it is the source of truth).
> 数字以重新渲染后生成的 DEMO_SCRIPT.md 为准。

## Storyboard / 分镜 (timings from the current scratch-voice draft; they stretch to your recording)
| # | ~Time | Arc | On screen |
|---|---|---|---|
| 1 | 0:00–0:06 | Problem hook | Title card: AgentLint — "Can other agents actually call your agentic website?" + live URL |
| 2 | 0:06–0:25 | Problem, evidence | Survey stats 120 / 12 / 88, MUST failures by check, live board screenshot |
| 3 | 0:25–0:38 | Problem, real case | Browser: the challenge widget checked from another origin (0/100 on Nov 30 → 98/100 now) |
| 4 | 0:38–0:51 | Demo (browser) | Browser: broken demo site 64/100, failing rows with spec section and fix |
| 5 | 0:51–1:09 | Demo (CLI/CI) | Terminal: `node cli/agentlint.mjs` self check 100/100, broken demo 68, `echo $?` → 1; GitHub Action |
| 6 | 1:09–1:26 | How it works | Architecture diagram: shared lint core, page + CLI, reference parser/validator, Ask AgentLint |
| 7 | 1:26–1:36 | Demo (agent) | Browser: Ask AgentLint two-agent network, BYOK, consent before contacting other origins |
| 8 | 1:36–1:47 | Value / CTA | "Use it": browser URL, CI command, peer network URL, Apache-2.0 |

Rule check: browser footage = segments 3, 4, 7 (real screenshots of the live site in Chrome). If time allows, a real
screen recording of the live site (https://whhhh1500.github.io/agentlint-demo/) can replace stills — optional,
since the rule says "should include footage".
