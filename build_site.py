#!/usr/bin/env python3
"""Build the MaAI-v2 TurnBench write-up pages (index.html = English, ja.html = Japanese).

Self-contained static HTML (no external CSS/JS/fonts), styled after the MaAI-Synth demo page
and the MaAI logo colours. Edit the placeholders in META, then:  python3 build_site.py
"""
from pathlib import Path

META = {
    "authors": "Kazushi Kato &amp; Koji Inoue",
    "org": "Kyoto University",
    "date": {"en": "December 10, 2026", "ja": "2026 年 12 月 10 日"},
    "noindex": True,  # keep search engines away until the page is announced
}

CSS = """
:root{--bg:#ffffff;--fg:#1f2328;--mut:#656d76;--card:#f6f8fa;--line:#d0d7de;--blue:#1f77b4;--gold:#d4a20b;
--gold-ink:#8a6a07;--hl:#eaf3fb;--figbg:#ffffff}
@media (prefers-color-scheme: dark){:root{--bg:#0d1117;--fg:#e6edf3;--mut:#9198a1;--card:#161b22;--line:#30363d;
--blue:#3f8fd0;--gold:#c4961a;--gold-ink:#d9ab3a;--hl:#13263a;--figbg:#ffffff}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);
font:16px/1.7 system-ui,-apple-system,"Segoe UI","Hiragino Sans","Noto Sans JP",sans-serif}
a{color:var(--blue);text-decoration:none} a:hover{text-decoration:underline}
main{max-width:1040px;margin:0 auto;padding:0 18px 72px}
header.hero{text-align:center;padding:40px 18px 28px;position:relative}
header.hero::before,header.hero::after{content:"";position:absolute;left:50%;transform:translateX(-50%);
width:min(560px,80%);height:5px;border-radius:3px}
header.hero::before{top:14px;background:var(--gold)} header.hero::after{bottom:0;background:var(--blue)}
.hero img.logo{width:96px;height:96px;border-radius:20px}
@media (prefers-color-scheme: dark){.hero img.logo{background:#ffffff;padding:6px;box-shadow:0 0 0 1px var(--line)}}
.hero h1{font-size:2.6rem;line-height:1.15;margin:.2em 0 .1em;letter-spacing:.01em}
.hero .tag{font-size:1.12rem;color:var(--mut);margin:.2em auto .8em;max-width:720px}
.hero p{margin-left:auto;margin-right:auto} .hero .who{font-size:.98rem;margin:.2em auto} .hero .who .org{color:var(--mut)}
.btns{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:18px 0 6px}
.btn{display:inline-block;padding:7px 16px;border:1px solid var(--line);border-radius:999px;background:var(--card);
color:var(--fg);font-size:.93rem;font-weight:600}
.btn:hover{border-color:var(--blue);color:var(--blue);text-decoration:none}
.btn.primary{background:var(--blue);border-color:var(--blue);color:#fff} .btn.primary:hover{color:#fff;opacity:.9}
.lang{font-size:.88rem;color:var(--mut);margin-top:6px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:28px 0 8px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;border-top:4px solid var(--blue)}
.stat.gold{border-top-color:var(--gold)}
.stat .v{font-size:1.9rem;font-weight:700;line-height:1.2;font-variant-numeric:tabular-nums}
.stat .k{color:var(--mut);font-size:.88rem}
h2{font-size:1.35rem;margin:2.2em 0 .5em;padding-left:12px;border-left:5px solid var(--gold);line-height:1.3}
h3{font-size:1.05rem;margin:1.4em 0 .3em}
p,li{max-width:900px} ul{padding-left:1.3em} li{margin:.25em 0}
code{font:.88em/1.4 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--card);
border:1px solid var(--line);border-radius:5px;padding:.08em .35em}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:14px 0;overflow-x:auto}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;font-size:.95rem}
th,td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
th:first-child,td:first-child{text-align:left;white-space:normal}
th{color:var(--mut);font-weight:600;font-size:.88rem}
tr.ours td{background:var(--hl);font-weight:700}
tr:last-child td{border-bottom:none}
figure{margin:16px 0} figure img{width:100%;height:auto;background:var(--figbg);border-radius:8px;border:1px solid var(--line)}
figcaption{color:var(--mut);font-size:.9rem;margin-top:6px}
.charts{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:14px}
.chart{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 12px 6px;position:relative}
.chart h4{margin:0 0 2px;font-size:.98rem} .chart .legend{font-size:.84rem;color:var(--mut);margin-bottom:2px}
.chart .legend i{display:inline-block;width:18px;height:3px;border-radius:2px;vertical-align:.25em;margin:0 5px 0 10px}
.chart .legend i.dash{height:0;border-top:2px dashed var(--mut);background:none}
.chart svg{width:100%;height:auto;display:block;overflow:visible}
.chart .grid line{stroke:var(--line);stroke-width:1} .chart .axis text{fill:var(--mut);font-size:11px}
.chart .lab{font-size:12px;font-weight:600} .chart .ref{stroke-width:1.5;stroke-dasharray:4 4;opacity:.8}
.chart .reflab{font-size:11px;fill:var(--mut)}
.chart .pt{stroke:var(--card);stroke-width:2;cursor:pointer} .chart .hit{fill:transparent;cursor:pointer}
.arch{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 8px;margin:14px 0}
.arch svg{width:100%;height:auto;display:block}
.arch .bx{fill:var(--bg);stroke:var(--blue);stroke-width:1.6}
.arch .bx.frz{stroke:var(--mut);stroke-dasharray:5 4}
.arch .bx.out{stroke:var(--gold);stroke-width:1.8}
.arch .bx.io{fill:none;stroke:var(--line)}
.arch text{fill:var(--fg);font-size:14px;font-family:inherit} .arch .s{fill:var(--mut);font-size:12px}
.arch .ar{stroke:var(--mut);stroke-width:1.5;fill:none;marker-end:url(#ah)} .arch #ah path{fill:var(--mut)}
.arch .lg{font-size:11px;fill:var(--mut)}
.tip{position:absolute;pointer-events:none;background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:8px;
padding:5px 9px;font-size:.82rem;box-shadow:0 4px 14px rgba(0,0,0,.12);white-space:nowrap;opacity:0;transition:opacity .1s}
.note{color:var(--mut);font-size:.92rem}
.refs li{margin:.6em 0} .refs .t{font-style:italic}
footer{border-top:1px solid var(--line);margin-top:56px;padding-top:16px;color:var(--mut);font-size:.88rem;text-align:center}
"""

LINKS = {
    "maai": "https://github.com/MaAI-Kyoto/MaAI",
    "turnbench": "https://github.com/SesameAILabs/turnbench",
    "leaderboard": "https://turnbench.sesame.com/",
    "paper_tb": "https://arxiv.org/abs/2608.25218",
    "paper_rt": "https://arxiv.org/abs/2401.04868",
    "paper_vap": "https://arxiv.org/abs/2205.09812",
    "mimi": "https://huggingface.co/kyutai/mimi",
    "maai_data": "https://github.com/MaAI-Kyoto/MaAI/blob/main/readme/vap.md#training-data",
    "oto104": "https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-turn-104h",
    "tb_dev": "https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev",
    "tb_test": "https://huggingface.co/datasets/mundo-ai/turn-benchmark-test",
}

REFS = f"""<ol class="refs">
<li>Freeman Jiang et al. <span class="t">TurnBench: A Multi-Domain Benchmark for Turn-Taking Dynamics in Spoken Dialogue.</span>
arXiv preprint, 2026. <a href="{LINKS['paper_tb']}">arXiv:2608.25218</a></li>
<li>Koji Inoue et al. <span class="t">Real-time and Continuous Turn-taking Prediction Using Voice Activity Projection.</span>
International Workshop on Spoken Dialogue Systems Technology (IWSDS), 2024. <a href="{LINKS['paper_rt']}">arXiv:2401.04868</a></li>
<li>Erik Ekstedt &amp; Gabriel Skantze. <span class="t">Voice Activity Projection: Self-supervised Learning of Turn-taking Events.</span>
Interspeech, 2022. <a href="{LINKS['paper_vap']}">arXiv:2205.09812</a></li>
<li>MaAI: <a href="{LINKS['maai']}">{LINKS['maai']}</a></li>
</ol>"""

DEV_TABLE = """<div class="card"><table>
<tr><th></th><th>+0 ms</th><th>+200 ms</th><th>+500 ms</th><th>bal. acc. @ +200 ms</th></tr>
<tr><td>EOT</td><td>0.851</td><td><b>0.871</b></td><td>0.872</td><td>0.800</td></tr>
<tr><td>INT</td><td>0.682</td><td><b>0.852</b></td><td>0.928</td><td>0.783</td></tr>
</table></div>"""

TEST_TABLE = """<div class="card"><table>
<tr><th></th><th>+0 ms</th><th>+200 ms</th><th>+500 ms</th><th>bal. acc. @ +200 ms</th></tr>
<tr><td>EOT</td><td>0.853</td><td><b>0.885</b></td><td>0.880</td><td>0.819</td></tr>
<tr><td>INT</td><td>0.710</td><td><b>0.871</b></td><td>0.932</td><td>0.795</td></tr>
</table></div>"""

T = {
"en": dict(
    lang="en", file="index.html", other="ja.html", other_label="日本語",
    title="MaAI-v2: a lightweight real-time VAP model on TurnBench v2",
    tag="A lightweight, strictly causal Voice Activity Projection model for real-time turn-taking, fine-tuned for TurnBench v2.",
    btn_code="Code (MaAI)", btn_tb="TurnBench", btn_lb="Leaderboard",
    stats=[("0.885", "test EOT AUC @ +200 ms", ""), ("0.871", "test INT AUC @ +200 ms", ""),
           ("4.5 M", "trainable parameters (Mimi frozen)", "gold"), ("29 ms", "per 80 ms step on one CPU (4 threads)", "gold")],
    body=f"""
<p>This page describes our TurnBench v2 submission, <b>MaAI-v2</b>: the English Voice Activity Projection (VAP) model of
<a href="{LINKS['maai']}">MaAI</a>, fine-tuned on the TurnBench training set (otoSpeech-full-duplex-turn-104h).
The model is small (4.5&nbsp;M trainable parameters on top of a frozen Mimi encoder), strictly causal, and runs as a
streaming model through the standard MaAI library (<code>Maai</code>, 80&nbsp;ms steps).</p>

<div class="card"><table>
<tr><th></th><th>test EOT</th><th>test INT</th><th>dev EOT</th><th>dev INT</th></tr>
<tr class="ours"><td>MaAI-v2 (this submission)</td><td>0.885</td><td>0.871</td><td>0.871</td><td>0.852</td></tr>
<tr><td>MaAI English VAP (public model, no fine-tuning)</td><td>–</td><td>–</td><td>0.855</td><td>0.849</td></tr>
<tr><td>VAP baseline (TurnBench paper)</td><td>0.822</td><td>0.801</td><td>0.804</td><td>0.760</td></tr>
</table></div>
<p class="note">AUC at +200&nbsp;ms. Test scores were computed by the TurnBench team at the hidden test decision points
(see the <a href="{LINKS['leaderboard']}">leaderboard</a>); all other numbers on this page are on the public TurnBench v2 dev set.</p>

<h2>1. Model</h2>
<p>The model is the MaAI VAP architecture with a Mimi audio encoder (<code>model_type="normal-ver2"</code> in MaAI),
running at 12.5&nbsp;Hz (one output every 80&nbsp;ms) with a 20&nbsp;s context. MaAI is the real-time, continuous
implementation of VAP (<a href="{LINKS['paper_rt']}">Inoue et al., 2024</a>).</p>
<ul>
<li><b>Audio encoder</b>: the encoder of <a href="{LINKS['mimi']}">Mimi</a> (continuous latents before quantization,
512-dim, 12.5&nbsp;Hz), frozen. Each speaker channel is encoded separately and streamed causally.</li>
<li><b>VAP transformer</b> (trainable, 4.5&nbsp;M parameters): a linear projection to 256 dims, one self-attention layer per
channel, then three cross-channel layers (4 heads), as in the original VAP
(<a href="{LINKS['paper_vap']}">Ekstedt &amp; Skantze, 2022</a>).</li>
<li><b>Outputs</b>: the VAP head (a 256-way distribution over the joint voice activity of both speakers in four future
bins: 0–0.2, 0.2–0.6, 0.6–1.2 and 1.2–2.0&nbsp;s) and a per-speaker VAD head.</li>
</ul>
@@ARCH@@
<p><b>Starting point.</b> We start from the public MaAI English model (<code>maai-kyoto/vap_en</code>,
<code>vap_mimi_state_dict_en_12.5hz_20000msec.pt</code>), trained by the MaAI team on the Switchboard corpus, Seamless
Interaction and the Online Conversation Dataset (see the <a href="{LINKS['maai_data']}">MaAI documentation</a>).
Without any fine-tuning it already reaches 0.855 (EOT) / 0.849 (INT) on dev.</p>

<h2>2. Fine-tuning</h2>
<ul>
<li><b>Data</b>: otoSpeech-full-duplex-turn-104h only (the TurnBench training set; 420 conversations). We hold out 21
conversations (5%) for validation and train on 399. No TurnBench dev or test audio or labels are used for training.</li>
<li><b>Targets</b>: the standard VAP objective (cross-entropy over the 256 states) plus the VAD loss. The voice activity of
each speaker is taken from the dataset's SRT annotations: every segment whose label is a vocal event (turns,
backchannels, interruptions, fillers, laughter, ...) is active; Channel Bleed, Non-Speech Noise and Awkward Silence are not.</li>
<li><b>Input</b>: 20&nbsp;s windows (hop 19&nbsp;s) of the two 16&nbsp;kHz channels, random gain and random speaker-order
flipping as augmentation.</li>
<li><b>Optimization</b>: AdamW, learning rate 3e-5, batch 16, Mimi frozen, ReduceLROnPlateau on the validation loss. We
trained for 5 epochs (about 20 min each on one GPU); the validation loss was lowest at epoch 3.</li>
<li><b>Final weights</b>: the average of the weights of epochs 0–3 of the same run (checkpoint averaging), i.e. up to
the epoch with the lowest otoSpeech validation loss. This is a single model with the same size and cost as any one
checkpoint. The TurnBench dev set was not used to choose the epochs or any training setting.</li>
</ul>
<p>The TurnBench dev score rises within the first epoch (0.855 → 0.870 EOT) and then stays flat, while the otoSpeech
validation loss keeps decreasing slightly:</p>
<div class="charts">
<div class="chart"><h4>otoSpeech-104h VAP loss</h4><div class="legend"><i style="background:var(--blue)"></i>train (epoch mean)<i style="background:var(--gold)"></i>validation (21 held-out conversations)</div><div id="chart-loss"></div></div>
<div class="chart"><h4>TurnBench v2 dev AUC @ +200 ms</h4><div class="legend"><i style="background:var(--blue)"></i>EOT<i style="background:var(--gold)"></i>INT<i class="dash"></i>before FT (0.855 / 0.849) · ◆ submitted</div><div id="chart-auc"></div></div>
</div>
<noscript><figure><img src="assets/learning_curve.png" alt="Learning curve"></figure></noscript>
<p class="note">Hover over a point to see its value.</p>
<script>window.CHART_LABELS={{epoch:"epoch",avg:"average of epochs 0–3 (submitted)",avgShort:"avg 0–3",train:"train",val:"val",zsEot:"EOT before FT",zsInt:"INT before FT",lossTitle:"otoSpeech VAP loss per epoch",aucTitle:"TurnBench dev AUC per epoch"}};</script>

<h2>3. From VAP outputs to TurnBench probabilities</h2>
<p>TurnBench asks, for each speaker <i>s</i>, for the probability that <i>s</i>'s turn is ending (EOT) and the
probability that <i>s</i> is taking the floor (INT). We read both directly from the VAP output (no extra classifier,
no calibration):</p>
<ul>
<li><b>EOT for speaker <i>s</i></b> = <code>p_future</code> of the <i>other</i> speaker: the probability, given by the VAP
head, that the other speaker is the one active in the 0.6–2.0&nbsp;s bins (MaAI's <code>p_future</code>).</li>
<li><b>INT for speaker <i>s</i></b> = the mean of <i>s</i>'s own projected activity in the two far bins
(0.6–2.0&nbsp;s), i.e. the marginal over the 256 states of <i>s</i> being active (MaAI's <code>p_bins</code>).</li>
</ul>
<p>Higher values mean "more likely a shift" (EOT) and "more likely an interruption" (INT). These mappings were chosen on
dev with the non-fine-tuned model among six candidates per task; the ranking of the candidates is the same after
fine-tuning. Using the near future (<code>p_now</code>, 0–0.6&nbsp;s) instead, as the TurnBench VAP baseline does, gives
0.838 (EOT) / 0.781 (INT) with the same model.</p>
<p><b>Frame alignment.</b> MaAI predicts every 80&nbsp;ms; the prediction made with audio up to time <i>t</i> is written
to the frame ending at <i>t</i> (frame <i>i</i> = [<i>i</i>/12.5, (<i>i</i>+1)/12.5)). Frame 0 has no prediction yet and
is set to 0.5; frames past the last prediction repeat it.</p>

<h2>4. Causality</h2>
<p>Every frame depends only on audio up to the end of that frame:</p>
<ul>
<li>The 48&nbsp;kHz audio is resampled to 16&nbsp;kHz with a causal FIR filter (the anti-aliasing filter of
<code>scipy.signal.resample_poly</code>, applied causally: no look-ahead, 0.625&nbsp;ms delay), then fed to MaAI, which
resamples causally to 24&nbsp;kHz for Mimi and runs Mimi and the VAP transformer as streams (KV caches, 20&nbsp;s context).</li>
<li>We use MaAI's offline batch API (<code>MaaiBatch</code>), which reproduces the real-time <code>Maai</code> outputs
frame by frame (maximum absolute difference ~5e-5); the same model runs live with <code>Maai(..., local_model=...)</code>.</li>
</ul>
<p><b>Prefix-truncation test.</b> We ran the exact submission pipeline on the first 120&nbsp;s of three dev conversations
and on the same audio cut at 47.37&nbsp;s and 93.21&nbsp;s (not on frame boundaries). For every output computed before the
cut (591 and 1,164 outputs per conversation), the largest difference between the full and the truncated runs over
<code>p_now</code>, <code>p_future</code> and <code>p_bins</code> was <b>1.0e-6</b>, i.e. floating-point rounding
(a leak of future audio would change the outputs by orders of magnitude more).</p>
<p><b>Speed.</b> With the real-time <code>Maai</code> class (ONNX Mimi) on a server CPU (Intel Xeon 6944P, no GPU),
one 80&nbsp;ms step takes 28.8&nbsp;ms on average with 4 threads (median 26.9&nbsp;ms, 95th percentile 38.1&nbsp;ms;
real-time factor 0.36) and 41.5&nbsp;ms with a single thread (real-time factor 0.52), measured over 60&nbsp;s of dev audio.</p>

<h2>5. Thresholds</h2>
<p>Declared thresholds (chosen on dev, best balanced accuracy at +200&nbsp;ms): <b>EOT 0.3492</b>, <b>INT 0.2934</b>
(dev balanced accuracy 0.800 and 0.783).</p>

<h2>6. Results</h2>
<p>TurnBench v2 test, scored by the TurnBench team at the hidden decision points with the declared thresholds
(953 shifts / 1,101 holds; 735 interruptions / 11,719 backchannels at +200&nbsp;ms). AUC and balanced accuracy:</p>
{TEST_TABLE}
<p>TurnBench v2 dev (official scorer):</p>
{DEV_TABLE}

<h2>7. Data and licences</h2>
<ul>
<li>Fine-tuning data: <a href="{LINKS['oto104']}">otoSpeech-full-duplex-turn-104h</a> (oto Speech License v1.0,
non-commercial research use). Because of this licence, the fine-tuned weights are not released.</li>
<li>Evaluation: TurnBench v2 dev/test (<a href="{LINKS['tb_dev']}">mundo-ai/turn-benchmark-dev</a>,
<a href="{LINKS['tb_test']}">mundo-ai/turn-benchmark-test</a>).</li>
<li>Pre-trained model and code: <a href="{LINKS['maai']}">MaAI</a>; Mimi by Kyutai.</li>
</ul>

<h2>References</h2>
{REFS}
"""),
"ja": dict(
    lang="ja", file="ja.html", other="index.html", other_label="English",
    title="MaAI-v2：TurnBench v2 に向けた軽量なリアルタイム VAP モデル",
    tag="TurnBench v2 に向けて finetune した、リアルタイムのターンテイキングのための軽量で完全に因果的な音声活動予測（VAP）モデル",
    btn_code="コード（MaAI）", btn_tb="TurnBench", btn_lb="リーダーボード",
    stats=[("0.885", "test EOT AUC @ +200 ms", ""), ("0.871", "test INT AUC @ +200 ms", ""),
           ("450 万", "学習するパラメータ（Mimi は凍結）", "gold"), ("29 ms", "80 ms ごとの処理時間（CPU・4 スレッド）", "gold")],
    body=f"""
<p>このページは、TurnBench v2 への提出モデル <b>MaAI-v2</b> の説明です。<a href="{LINKS['maai']}">MaAI</a> の英語の
音声活動予測（Voice Activity Projection、VAP）モデルを、TurnBench の学習用データ（otoSpeech-full-duplex-turn-104h）で
finetune しました。モデルは小さく（凍結した Mimi エンコーダーの上で、学習するパラメータは 450 万）、完全に因果的で、
MaAI ライブラリの <code>Maai</code> で、80&nbsp;ms ごとにストリーミングで動きます。</p>

<div class="card"><table>
<tr><th></th><th>test EOT</th><th>test INT</th><th>dev EOT</th><th>dev INT</th></tr>
<tr class="ours"><td>MaAI-v2（今回の提出）</td><td>0.885</td><td>0.871</td><td>0.871</td><td>0.852</td></tr>
<tr><td>MaAI の英語 VAP（公開版、finetune なし）</td><td>–</td><td>–</td><td>0.855</td><td>0.849</td></tr>
<tr><td>VAP ベースライン（TurnBench の論文）</td><td>0.822</td><td>0.801</td><td>0.804</td><td>0.760</td></tr>
</table></div>
<p class="note">+200&nbsp;ms での AUC です。test の点数は、TurnBench の運営が非公開の判定点で採点したものです
（<a href="{LINKS['leaderboard']}">リーダーボード</a>）。それ以外の数値は、すべて公開されている TurnBench v2 の dev セットでのものです。</p>

<h2>1. モデル</h2>
<p>MaAI の VAP の構造に Mimi の音声エンコーダーを組み合わせたモデルです（MaAI の <code>model_type="normal-ver2"</code>）。
12.5&nbsp;Hz（80&nbsp;ms ごとに 1 回出力）で動き、文脈の長さは 20 秒です。MaAI は、VAP をリアルタイムに連続して動かすための実装です
（<a href="{LINKS['paper_rt']}">Inoue et al., 2024</a>）。</p>
<ul>
<li><b>音声エンコーダー</b>：<a href="{LINKS['mimi']}">Mimi</a> のエンコーダー（量子化前の連続表現、512 次元、12.5&nbsp;Hz）を、
凍結したまま使います。話者ごとのチャネルは別々に、ストリーミングで因果的にエンコードします。</li>
<li><b>VAP の Transformer</b>（学習する部分、450 万パラメータ）：256 次元への線形射影のあとに、チャネル内の自己注意層が 1 層、
チャネル間の層が 3 層（4 ヘッド）続きます。元の VAP（<a href="{LINKS['paper_vap']}">Ekstedt &amp; Skantze, 2022</a>）と同じ構成です。</li>
<li><b>出力</b>：VAP ヘッド（両話者が今後話すかどうかを 0–0.2、0.2–0.6、0.6–1.2、1.2–2.0 秒の 4 区間で表した、256 通りの
状態の確率分布）と、話者ごとの VAD ヘッドです。</li>
</ul>
@@ARCH@@
<p><b>初期値</b>：公開されている MaAI の英語モデル（<code>maai-kyoto/vap_en</code> の
<code>vap_mimi_state_dict_en_12.5hz_20000msec.pt</code>）から始めます。このモデルは MaAI チームが Switchboard コーパス、
Seamless Interaction、Online Conversation Dataset で学習したものです（<a href="{LINKS['maai_data']}">MaAI のドキュメント</a>を参照）。
finetune 前の時点で、dev の AUC は EOT 0.855、INT 0.849 です。</p>

<h2>2. finetune</h2>
<ul>
<li><b>データ</b>：otoSpeech-full-duplex-turn-104h だけ（TurnBench の学習用データ、420 会話）。21 会話（5%）を検証用に
取り分け、399 会話で学習しました。TurnBench の dev・test の音声やラベルは、学習に一切使っていません。</li>
<li><b>損失</b>：VAP の通常の損失（256 状態の交差エントロピー）と VAD の損失です。各話者の発話区間は、データに付いている
SRT のアノテーションから作りました。発声のラベル（ターン、相槌、割り込み、フィラー、笑いなど）の区間を発話とし、
Channel Bleed、Non-Speech Noise、Awkward Silence は発話としていません。</li>
<li><b>入力</b>：2 チャネル・16&nbsp;kHz の音声から、20 秒の区間を 19 秒ずつずらして切り出しました。データ拡張として、音量をランダムに
変え、話者をランダムに入れ替えました。</li>
<li><b>最適化</b>：AdamW（学習率 3e-5、バッチ 16）で、検証損失を見て学習率を下げる ReduceLROnPlateau を使いました。Mimi は凍結です。
5 エポック学習し（GPU 1 枚で 1 エポック約 20 分）、検証損失は 3 エポック目が最小でした。</li>
<li><b>最終的な重み</b>：同じ学習の 0〜3 エポックの重みを平均しました（checkpoint averaging）。範囲は、otoSpeech の検証損失が
最小になったエポックまでです。平均しても 1 つのモデルで、大きさも計算量も単一のチェックポイントと同じです。エポックや学習の設定を
決めるのに、TurnBench の dev は使っていません。</li>
</ul>
<p>TurnBench の dev の AUC は最初の 1 エポックでほぼ上がりきり（EOT 0.855 → 0.870）、そのあとは横ばいです。一方、otoSpeech の
検証損失はわずかに下がり続けます。</p>
<div class="charts">
<div class="chart"><h4>otoSpeech-104h の VAP 損失</h4><div class="legend"><i style="background:var(--blue)"></i>学習（エポック平均）<i style="background:var(--gold)"></i>検証（取り分けた 21 会話）</div><div id="chart-loss"></div></div>
<div class="chart"><h4>TurnBench v2 dev の AUC（+200 ms）</h4><div class="legend"><i style="background:var(--blue)"></i>EOT<i style="background:var(--gold)"></i>INT<i class="dash"></i>finetune 前（EOT 0.855、INT 0.849） · ◆ 提出モデル</div><div id="chart-auc"></div></div>
</div>
<noscript><figure><img src="assets/learning_curve.png" alt="学習曲線"></figure></noscript>
<p class="note">点にマウスを乗せると値が表示されます。</p>
<script>window.CHART_LABELS={{epoch:"エポック",avg:"0〜3 エポックの重み平均（提出）",avgShort:"平均 0–3",train:"学習",val:"検証",zsEot:"EOT（FT 前）",zsInt:"INT（FT 前）",lossTitle:"エポックごとの otoSpeech の VAP 損失",aucTitle:"エポックごとの TurnBench dev の AUC"}};</script>

<h2>3. VAP の出力から TurnBench の確率へ</h2>
<p>TurnBench は、各話者 <i>s</i> について「<i>s</i> のターンが終わる確率」（EOT）と「<i>s</i> が発話権を取る確率」（INT）を
求めます。どちらも VAP の出力からそのまま読み取ります（識別器の追加や確率の校正はしていません）。</p>
<ul>
<li><b>話者 <i>s</i> の EOT</b> ＝ <i>相手</i>の <code>p_future</code>：0.6–2.0 秒先の区間で話しているのが相手である確率で、
VAP ヘッドの出力から求めます（MaAI の <code>p_future</code>）。</li>
<li><b>話者 <i>s</i> の INT</b> ＝ <i>s</i> 本人が遠い 2 区間（0.6–2.0 秒先）で話している確率の平均：256 状態のうち
<i>s</i> が話している状態の確率を足し合わせて求めます（MaAI の <code>p_bins</code>）。</li>
</ul>
<p>値が大きいほど、交代が起きやすい（EOT）、割り込みである（INT）ことを表します。この対応は、finetune 前のモデルを使って、
タスクごとに 6 つの候補から dev で選びました。finetune 後も候補の順位は変わりません。TurnBench の VAP ベースラインと同じく
近い未来（<code>p_now</code>、0–0.6 秒先）を使うと、同じモデルで 0.838（EOT）/ 0.781（INT）になります。</p>
<p><b>フレームとの対応</b>：MaAI は 80&nbsp;ms ごとに予測します。時刻 <i>t</i> までの音声による予測を、<i>t</i> で終わる
フレームの値にします（フレーム <i>i</i> ＝ [<i>i</i>/12.5, (<i>i</i>+1)/12.5)）。フレーム 0 にはまだ予測がないので 0.5 にし、
最後の予測より後ろのフレームには最後の値を入れます。</p>

<h2>4. 因果性</h2>
<p>どのフレームの値も、そのフレームの終わりまでの音声だけで決まります。</p>
<ul>
<li>48&nbsp;kHz の音声を、因果的な FIR フィルタ（<code>scipy.signal.resample_poly</code> と同じ折り返し防止フィルタを因果的に
かけたもの：先読みなし、遅れ 0.625&nbsp;ms）で 16&nbsp;kHz にしてから MaAI に入れます。MaAI は Mimi 用に 24&nbsp;kHz へ因果的に
変換し、Mimi と VAP の Transformer をストリーミング（KV キャッシュ、文脈 20 秒）で動かします。</li>
<li>推論には、MaAI の録音済み音声用の一括処理 API（<code>MaaiBatch</code>）を使いました。リアルタイムの <code>Maai</code> と同じ出力を
フレームごとに再現します（最大の差は約 5e-5）。同じモデルは <code>Maai(..., local_model=...)</code> でそのままリアルタイムに
動かせます。</li>
</ul>
<p><b>音声を途中で切る実験</b>：提出と同じ手順で、dev の 3 会話の冒頭 120 秒と、同じ音声を 47.37 秒・93.21 秒（フレームの境目ではない
位置）で切ったものを推論しました。切った位置より前に計算される出力（1 会話あたり 591 個と 1,164 個）について、<code>p_now</code>・
<code>p_future</code>・<code>p_bins</code> の最大の差は <b>1.0e-6</b> で、浮動小数点の丸め誤差の水準でした（未来の音声が漏れていれば、
差は桁違いに大きくなります）。</p>
<p><b>速さ</b>：リアルタイム用の <code>Maai</code>（ONNX 版の Mimi）を、サーバーの CPU（Intel Xeon 6944P、GPU なし）で動かしました。
dev の音声 60 秒で測ると、80&nbsp;ms 分の処理は 4 スレッドで平均 28.8&nbsp;ms（中央値 26.9&nbsp;ms、95 パーセンタイル 38.1&nbsp;ms、
実時間比 0.36）、1 スレッドで平均 41.5&nbsp;ms（実時間比 0.52）でした。</p>

<h2>5. しきい値</h2>
<p>宣言するしきい値は <b>EOT 0.3492</b>、<b>INT 0.2934</b> です。dev で、+200&nbsp;ms の balanced accuracy が最大になる値を選びました
（dev の balanced accuracy はそれぞれ 0.800 と 0.783）。</p>

<h2>6. 結果</h2>
<p>TurnBench v2 の test。TurnBench の運営が、非公開の判定点と宣言したしきい値で採点しました（+200&nbsp;ms で、話者の交代 953 件・継続 1,101 件、
割り込み 735 件・相づち 11,719 件）。AUC と balanced accuracy：</p>
{TEST_TABLE}
<p>TurnBench v2 の dev（公式の採点器）：</p>
{DEV_TABLE}

<h2>7. データとライセンス</h2>
<ul>
<li>finetune のデータ：<a href="{LINKS['oto104']}">otoSpeech-full-duplex-turn-104h</a>（oto Speech License v1.0、
非商用の研究利用に限る）。このライセンスのため、finetune した重みは公開しません。</li>
<li>評価：TurnBench v2 の dev・test（<a href="{LINKS['tb_dev']}">mundo-ai/turn-benchmark-dev</a>、
<a href="{LINKS['tb_test']}">mundo-ai/turn-benchmark-test</a>）。</li>
<li>事前学習済みモデルとコード：<a href="{LINKS['maai']}">MaAI</a>。Mimi は Kyutai が公開しているモデルです。</li>
</ul>

<h2>参考文献</h2>
{REFS}
"""),
}


def page(t: dict) -> str:
    stats = "\n".join(
        f'<div class="stat {cls}"><div class="v">{v}</div><div class="k">{k}</div></div>' for v, k, cls in t["stats"]
    )
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{'<meta name="robots" content="noindex,nofollow">' if META['noindex'] else ''}
<title>{t['title']}</title>
<meta name="description" content="{t['tag']}">
<link rel="icon" href="assets/maai_logo.png">
<style>{CSS}</style>
</head>
<body>
<header class="hero">
<img class="logo" src="assets/maai_logo.png" alt="MaAI logo">
<h1>MaAI-v2</h1>
<p class="tag">{t['tag']}</p>
<p class="who">{META['authors']}</p>
<p class="who"><span class="org">{META['org']}</span> · {META['date'][t['lang']]}</p>
<div class="btns">
<a class="btn primary" href="{LINKS['maai']}">{t['btn_code']}</a>
<a class="btn" href="{LINKS['turnbench']}">{t['btn_tb']}</a>
<a class="btn" href="{LINKS['leaderboard']}">{t['btn_lb']}</a>
</div>
<div class="lang"><a href="{t['other']}">{t['other_label']}</a></div>
</header>
<main>
<section class="stats">
{stats}
</section>
{t['body'].replace('@@ARCH@@', arch(t['lang']))}
<footer>MaAI-v2 · {"TurnBench v2 への提出" if t["lang"] == "ja" else "TurnBench v2 submission"} · <a href="{LINKS['maai']}">MaAI</a></footer>
</main>
{CHART_JS}
</body>
</html>
"""


def arch(lang):
    L = {
      "en": dict(a1="Speaker 1 audio", a2="Speaker 2 audio", hz="16 kHz, causal", mimi="Mimi encoder", mimis="frozen · 12.5 Hz · 512-d",
                 proj="Linear 512→256", ch="Channel Transformer ×1", chs="self-attention, causal", chs2="(shared)", sh="(shared)",
                 cross="Cross-channel ×3", crs="Transformer · 4 heads · 20 s", vap="VAP head", vaps="256 states × 4 future bins",
                 vad="VAD head", vads="per speaker", eot="EOT(s) = p_future[other]", int_="INT(s) = own 0.6–2 s activity",
                 lgf="frozen", lgt="trained (4.5 M)", lgo="TurnBench outputs"),
      "ja": dict(a1="話者 1 の音声", a2="話者 2 の音声", hz="16 kHz・因果的", mimi="Mimi エンコーダー", mimis="凍結・12.5 Hz・512 次元",
                 proj="線形 512→256", ch="チャネル内 ×1", chs="Transformer・因果的", chs2="Transformer（共有）", sh="（共有）",
                 cross="チャネル間 ×3", crs="Transformer・4 ヘッド・20 秒", vap="VAP ヘッド", vaps="256 状態 × 未来 4 区間",
                 vad="VAD ヘッド", vads="話者ごと", eot="EOT(s) ＝ 相手の p_future", int_="INT(s) ＝ 本人の 0.6–2 秒の発話",
                 lgf="凍結", lgt="学習（450 万）", lgo="TurnBench の出力"),
    }[lang]
    def box(x, y, w, h, t, sub="", cls=""):
        st = f'<text x="{x + w/2}" y="{y + (h/2 - 4 if sub else h/2 + 5)}" text-anchor="middle">{t}</text>'
        if sub:
            st += f'<text class="s" x="{x + w/2}" y="{y + h/2 + 13}" text-anchor="middle">{sub}</text>'
        return f'<rect class="bx {cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/>' + st
    def ar(x1, y1, x2, y2):
        return f'<path class="ar" d="M{x1},{y1} L{x2},{y2}"/>'
    def arc(x1, y1, x2, y2):
        mx = (x1 + x2) / 2
        return f'<path class="ar" d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}"/>'
    g = ['<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>']
    for i, (a, yy) in enumerate(((L["a1"], 30), (L["a2"], 150))):
        shs = "" if i == 0 else L["sh"]
        g += [box(10, yy, 124, 50, a, L["hz"], "io"), ar(134, yy + 25, 150, yy + 25),
              box(152, yy, 156, 50, L["mimi"], (L["mimis"] if i == 0 else shs + " " + L["lgf"]), "frz"),
              ar(308, yy + 25, 324, yy + 25),
              box(326, yy, 128, 50, L["proj"], shs, ""), ar(454, yy + 25, 470, yy + 25),
              box(472, yy, 184, 50, L["ch"], L["chs"] if i == 0 else L["chs2"], "")]
    g += [arc(656, 55, 680, 100), arc(656, 175, 680, 130),
          box(682, 90, 196, 50, L["cross"], L["crs"], ""),
          arc(878, 105, 900, 55), arc(878, 125, 900, 175),
          box(902, 30, 150, 50, L["vap"], L["vaps"], ""), box(902, 150, 150, 50, L["vad"], L["vads"], ""),
          ar(1052, 55, 1066, 55),
          box(1068, 10, 216, 38, L["eot"], "", "out"), box(1068, 58, 216, 38, L["int_"], "", "out")]
    g += [f'<rect class="bx frz" x="682" y="176" width="22" height="14" rx="4"/><text class="lg" x="710" y="187">{L["lgf"]}</text>',
          f'<rect class="bx" x="760" y="176" width="22" height="14" rx="4"/><text class="lg" x="788" y="187">{L["lgt"]}</text>',
          f'<rect class="bx out" x="682" y="200" width="22" height="14" rx="4"/><text class="lg" x="710" y="211">{L["lgo"]}</text>']
    return '<div class="arch"><svg viewBox="0 0 1290 222" role="img" aria-label="architecture">' + "".join(g) + '</svg></div>'


CHART_JS = r"""
<script>
(function(){
const L = window.CHART_LABELS;
const E = [0,1,2,3,4];
const D = {
  loss:{train:[1.939,1.9157,1.905,1.8962,1.891], val:[1.8395,1.8307,1.8275,1.8264,1.8283]},
  auc:{eot:[0.870,0.867,0.870,0.869,0.869], int:[0.852,0.849,0.847,0.854,0.846], avg:{eot:0.871,int:0.852}, zs:{eot:0.855,int:0.849}}
};
const W=460,H=270,m={l:48,r:70,t:14,b:34};
const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
function chart(id, o){
  const el=document.getElementById(id); if(!el) return;
  const nx=o.xs.length, x=i=>m.l+(W-m.l-m.r)*i/(nx-1), y=v=>m.t+(H-m.t-m.b)*(o.ymax-v)/(o.ymax-o.ymin);
  let g='';
  for(let k=0;k<=o.ticks;k++){const v=o.ymin+(o.ymax-o.ymin)*k/o.ticks;
    g+=`<g class="grid"><line x1="${m.l}" x2="${W-m.r}" y1="${y(v)}" y2="${y(v)}"/></g><g class="axis"><text x="${m.l-8}" y="${y(v)+4}" text-anchor="end">${v.toFixed(o.dec)}</text></g>`;}
  o.xs.forEach((t,i)=>{g+=`<g class="axis"><text x="${x(i)}" y="${H-m.b+18}" text-anchor="middle">${t}</text></g>`;});
  g+=`<g class="axis"><text x="${(m.l+W-m.r)/2}" y="${H-2}" text-anchor="middle">${L.epoch}</text></g>`;
  (o.refs||[]).forEach(r=>{g+=`<line class="ref" x1="${m.l}" x2="${W-m.r}" y1="${y(r.v)}" y2="${y(r.v)}" style="stroke:var(${r.c})"/>
`;});
  let pts=[];
  o.series.forEach(s=>{
    const n=s.v.length; let d=s.v.map((v,i)=>`${i?'L':'M'}${x(i)},${y(v)}`).join('');
    g+=`<path d="${d}" fill="none" style="stroke:var(${s.c})" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`;
    s.v.forEach((v,i)=>{pts.push({x:x(i),y:y(v),c:s.c,t:`${s.name} · ${L.epoch} ${E[i]}: <b>${v.toFixed(o.tipdec)}</b>`,sh:'c'});});
    if(s.avg!==undefined){pts.push({x:x(nx-1),y:y(s.avg),c:s.c,t:`${s.name} · ${L.avg}: <b>${s.avg.toFixed(o.tipdec)}</b>`,sh:'d'});}
    const lx = s.avg!==undefined ? x(nx-1) : x(n-1), ly = s.avg!==undefined ? y(s.avg) : y(s.v[n-1]);
    g+=`<text class="lab" x="${lx+10}" y="${ly+4+(s.dy||0)}" style="fill:var(${s.c})">${s.name}</text>`;
  });
  pts.forEach((p,i)=>{
    g+= p.sh==='d' ? `<rect class="pt" x="${p.x-5.5}" y="${p.y-5.5}" width="11" height="11" transform="rotate(45 ${p.x} ${p.y})" style="fill:var(${p.c})"/>`
                   : `<circle class="pt" cx="${p.x}" cy="${p.y}" r="4.5" style="fill:var(${p.c})"/>`;
    g+=`<circle class="hit" data-i="${i}" cx="${p.x}" cy="${p.y}" r="12"/>`;
  });
  el.innerHTML=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${o.aria}">${g}</svg><div class="tip"></div>`;
  const tip=el.querySelector('.tip'), svg=el.querySelector('svg');
  svg.querySelectorAll('.hit').forEach(h=>{
    h.addEventListener('mouseenter',()=>{const p=pts[+h.dataset.i]; tip.innerHTML=p.t;
      const r=svg.getBoundingClientRect(), k=r.width/W, er=el.getBoundingClientRect();
      tip.style.left=(r.left-er.left+p.x*k+10)+'px'; tip.style.top=(r.top-er.top+p.y*k-34)+'px'; tip.style.opacity=1;});
    h.addEventListener('mouseleave',()=>{tip.style.opacity=0;});
  });
}
chart('chart-loss',{xs:E.map(String),ymin:1.82,ymax:1.94,ticks:6,dec:2,tipdec:4,aria:L.lossTitle,
  series:[{name:L.train,v:D.loss.train,c:'--blue'},{name:L.val,v:D.loss.val,c:'--gold'}]});
chart('chart-auc',{xs:E.map(String).concat([L.avgShort]),ymin:0.840,ymax:0.875,ticks:7,dec:3,tipdec:3,aria:L.aucTitle,
  refs:[{v:D.auc.zs.eot,c:'--blue',label:L.zsEot},{v:D.auc.zs.int,c:'--gold',label:L.zsInt}],
  series:[{name:'EOT',v:D.auc.eot,c:'--blue',avg:D.auc.avg.eot},{name:'INT',v:D.auc.int,c:'--gold',avg:D.auc.avg.int}]});
})();
</script>"""

if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for t in T.values():
        (here / t["file"]).write_text(page(t), encoding="utf-8")
        print("wrote", here / t["file"])
    (here / ".nojekyll").write_text("")
