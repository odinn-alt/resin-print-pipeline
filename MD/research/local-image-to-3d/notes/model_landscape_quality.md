# Open-Weight Image-to-3D / Text-to-3D Model Landscape — Geometry Quality (as of 28 Oct 2026)

**Scope note on sourcing:** the 2026 image-to-3D space is heavily polluted by SEO listicles and vendor blogs (3daistudio.com, meshy.ai/blog, tripo3d.ai, trify3d.com, triposr.org, trellis2.app, vset3d.com, rapiddirect, cmarix, aukimi, orefly). Where a claim rests only on one of those, it is explicitly flagged below as **[AGGREGATOR/PROMO]**. Primary sources used: GitHub repos, Hugging Face model cards, arXiv papers, ComfyUI official docs/blog.

---

## Q1. What open-weight image-to-3D models exist as of Oct 2026?

### Takeaway
As of late Oct 2026 the open-weight geometry frontier is a three-model cluster — **Microsoft TRELLIS.2-4B** (Dec 2025, MIT), **TencentARC Pixal3D** (May 2026, MIT, built *on* the TRELLIS.2 backbone), and **Hi3D v1.0** (formerly Sparc3D; 23 Oct 2026, custom license, a mesh *refiner* not a generator) — with Tencent's **Hunyuan3D 2.1** (Jun 2025) as the last open Hunyuan and everything from 2.5 / 3.0 / 3.1 onward **hosted/API-only, no weights**.

### Cited Findings

**The current leaders (open weights, downloadable)**

- **TRELLIS.2-4B (Microsoft)** — 4B parameters, MIT license for both model and code; repo states resolution range **512³–1536³**, Sparse Compression VAE with **16× spatial downsampling**, "O-Voxel" field-free sparse voxel representation; output is a textured GLB mesh with PBR materials (base color, roughness, metallic, opacity). Repo stats at time of fetch: **12.5k stars, 1.5k forks, 131 open issues, 30 open PRs**. Roadmap items done: paper, image-to-3D inference code, 4B checkpoints, HF Space. Still **unchecked**: shape-conditioned texture inference code. No Releases entries published. — [github.com/microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2)
- TRELLIS.2 release date: sources conflict. The HF weights are dated **Dec 27, 2025** (last updated) on the HF listing — [HF image-to-3d trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending). ComfyUI-Wiki news item is dated **2025-12-18** and says "first released in December 2025" — [comfyui-wiki](https://comfyui-wiki.com/en/news/2026-08-22-trellis2-pixal3d-native-comfyui). The paper (arXiv **2512.14692**, "Native and Compact Structured Latents for 3D Generation") is a December 2025 submission — [arXiv:2512.14692](https://arxiv.org/abs/2512.14692). One aggregator claims weights appeared on HF on **Nov 30, 2025**, two weeks before the paper **[AGGREGATOR]** — [trellis2.app timeline](https://trellis2.app/blog/when-did-trellis-2-come-out). Treat "December 2025" as the safe date.
- **TRELLIS.2 downloads: 2.64M on HF**, 1.42k likes — by far the most-adopted open image-to-3D model. — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **Pixal3D (TencentARC + Tsinghua)** — MIT license. Timeline from its own model card: **Apr 2026** accepted to SIGGRAPH 2026; **May 2026** inference code + online demo; **May 2026** improved version built on the **Trellis.2 backbone**; **May 2026** training code + data prep toolkit. arXiv **2605.10922**, listed as published May 11. Inference defaults to **1536** standard / **1024** low-VRAM mode. Training progression: 32→64 sparse structure, then 256→512→1024 for shape and texture. Output: GLB mesh with PBR textures. Training configs reference a **1.3B-parameter DiT**; total model size not stated. Has a **low-VRAM mode** that loads models on demand. — [huggingface.co/TencentARC/Pixal3D](https://huggingface.co/TencentARC/Pixal3D)
- Pixal3D HF adoption is still tiny (386 downloads-or-likes, last updated Aug 31) vs TRELLIS.2's 2.64M — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending). An aggregator timeline lists a separate **Sep 2026 Pixal3D multi-view inference** release **[AGGREGATOR]** — [cinevva timeline](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026).
- **Hi3D v1.0 (hi3d-official) — formerly Sparc3D.** Released **23 Oct 2026**. Weights + inference code on GitHub and HF. Repo at fetch: **603 stars, 54 forks, 9 commits on main, 1 open issue**. The Python package/API still uses the names `sparc3d` / `Sparc3DPipeline` for compatibility. — [github.com/hi3d-official/Hi3Dv1.0](https://github.com/hi3d-official/Hi3Dv1.0); [HF README](https://huggingface.co/hi3d-official/Hi3Dv1.0/blob/main/README.md)
- Hi3D v1.0 is **inference-only**: training code and the paper's evaluation harness are **not** included, so the paper's comparative tables cannot be reproduced from the repo. License is the **Hi3D Open License Agreement v1.0** — *not* OSI-approved; commercial use permitted but >200k MAU or >$1M monthly revenue requires a separate license, and commercial integrations must display "Powered by Hi3D 1.0". — [github.com/hi3d-official/Hi3Dv1.0](https://github.com/hi3d-official/Hi3Dv1.0)
- An `mlx-community/Hi3Dv1.0-mlx` port already exists (177 downloads, ~6 days old) and a `t8star/Hi3d-Comfy` wrapper — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **Hunyuan3D 2.1 (Tencent)** — the newest *open* Hunyuan. Tencent's own launch post calls it "the first fully open-source, production-ready PBR 3D generative model" with model weights, training/inference code, data pipelines and architecture released. Repo: Tencent-Hunyuan/Hunyuan3D-2.1. — [github.com/tencent-hunyuan/hunyuan3d-2.1](https://github.com/tencent-hunyuan/hunyuan3d-2.1); [Tencent Hunyuan on X](https://x.com/TencentHunyuan/status/1933563360320385527)
- Hunyuan3D 2.1 parameter split reported as **3.3B shape + 2B paint**; release 13 Jun 2025 **[AGGREGATOR]** — [cinevva timeline](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026). HF adoption: Hunyuan3D-2 180k downloads / 1.86k likes; Hunyuan3D-2.1 84.1k / 1.33k; Hunyuan3D-2mini 53.6k / 148. All last updated **Oct 17, 2025** — i.e. **the open Hunyuan line has not been touched in ~12 months**. — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **Meta SAM 3D Objects** — checkpoints + inference code on GitHub (facebookresearch/sam-3d-objects) and HF; output can be a **textured mesh** *or* Gaussian splats as .ply. Paper arXiv **2511.16624** (Nov 2025). License is Meta's custom **SAM License**, not a standard OSI identifier; carries an Acceptable Use Policy, trade-control/export restrictions, and you cannot relicense. — [Roboflow model page](https://playground.roboflow.com/models/meta/sam-3d-objects); [arXiv:2511.16624](https://arxiv.org/pdf/2511.16624); [SAM 3 license summary](https://sam3ai.com/license/) **[AGGREGATOR for license interpretation]**

**API-only / closed (verify before planning around them)**

- **Hunyuan3D 2.5** — technical report (arXiv **2506.16504**) + hosted engine only; **no weights**. Reported ~**10B** params. — [arXiv:2506.16504](https://arxiv.org/pdf/2506.16504); status per [triposr.org](https://triposr.org/blog/hunyuan3d-versions) and [cinevva](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[both AGGREGATOR]**
- **Hunyuan3D 3.0** — announced 16 Sep 2025 at Tencent's Global Digital Ecosystem Conference; global hosted platform (3d.hunyuanglobal.com) live **26 Nov 2025**; **weights never released**. **Hunyuan3D 3.1** — 28 Jan 2026, hosted only. — [cinevva timeline](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[AGGREGATOR]**; corroborated by [wireflow.ai](https://www.wireflow.ai/blog/best-hunyuan3d-v3-tools-in-2026) which "found no official open-weight v3 release as of October 2026" **[AGGREGATOR]**
- Independent corroboration that 3.0 is API-only: ComfyUI exposes Hunyuan 3D 3.0 only through **Partner (API) nodes**, not local weights, from Feb 2026 — [blog.comfy.org](https://blog.comfy.org/p/hunyuan-3d-30-in-comfyui-state-of)
- **Tripo** — Tripo 2.5 (Jan 2025), Tripo 3.0 (Aug 2025), Tripo P1.0 / H3.1 announced 9 Mar 2026: all **API/hosted**. The open Tripo artifacts are the older **TripoSR** (Stability-hosted, Aug 2024) and **TripoSG** (MIT, ~1.5B, Mar 2025). — [cinevva timeline](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[AGGREGATOR]**; TripoSR on HF 251k downloads, last updated Aug 9 2024 — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **Rodin / Hyper3D** — Gen-1.5 (May 2025, 4B+), Gen-2 (1 Oct 2025, **10B**), Gen-2 Edit (31 Mar 2026), Gen-2.5 (26 May 2026): all API/hosted. The CLAY lineage behind Rodin has **no 2026 open release**. — [cinevva timeline](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[AGGREGATOR]**
- **Meshy** 5/6/6 Lite/7 (through 12 Aug 2026) and **Tripo** are hosted-only. — same source **[AGGREGATOR]**

**Background (pre-mid-2025 — mark as background, superseded)**

- **TRELLIS v1** (`microsoft/TRELLIS-image-large`), last updated **Dec 6, 2024**, 2.54M downloads; TRELLIS text models Mar 2025, 342M–2.0B params, MIT. — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending); [cinevva](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[AGGREGATOR for text variants]**; original paper arXiv **2412.01506** — [arXiv:2412.01506](https://arxiv.org/pdf/2412.01506)
- **Stability SF3D** (`stabilityai/stable-fast-3d`) and **SPAR3D** (`stable-point-aware-3d`, 8 Jan 2025) — both last updated **Apr 8, 2025**, Stability AI Community License. SF3D 56.5k downloads, SPAR3D 6.41k. **Unmaintained for ~18 months.** — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **Step1X-3D (StepFun)**, 13 May 2025, Apache 2.0, **1.3B geometry + 3.5B texture** — [cinevva](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[AGGREGATOR]**; appears as a baseline in the TRELLIS.2 paper — [arXiv:2512.14692 HTML](https://arxiv.org/html/2512.14692v1)
- **Direct3D-S2 (DreamTech)**, 30 May 2025, MIT; arXiv **2505.17412**; Spatial Sparse Attention gives 3.9× forward / 9.6× backward speedup and enables **1024-resolution training on only 8 GPUs** — [arXiv:2505.17412](https://arxiv.org/pdf/2505.17412)
- **Hi3DGen (Stable-X)**, 28 Mar 2025, MIT — normal-bridged geometry generation; appears as a baseline in TRELLIS.2's table — [arXiv:2512.14692 HTML](https://arxiv.org/html/2512.14692v1)
- **Sparc3D** paper 20 May 2025 (arXiv **2505.14521**, earlier version titled "SparC"); at the time, **paper + demo only, no weights** — [arXiv:2505.14521](https://arxiv.org/html/2505.14521v2); no-weights status per [cinevva](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[AGGREGATOR]**. **This changed on 23 Oct 2026 when it shipped as Hi3D v1.0.**
- InstantMesh, Unique3D, CraftsMan3D, MeshAnything / MeshGPT-style mesh-token models: **no 2025–2026 primary activity surfaced in any search.** See Gaps.

**Newer / unverified names that appeared and are probably not worth chasing**

- **UltraShape 1.0** — arXiv **2512.21185**, submitted 24 Dec 2025. Two-stage coarse-then-refine diffusion with voxel-based refinement at fixed spatial locations and RoPE-encoded voxel queries; includes a watertight-processing + quality-filtering data pipeline. **Weights are only a future promise** ("All code and trained models will be released"). Abstract claims only that it "performs competitively with existing open-source methods" — no numbers on the abstract page. Params and resolution not stated. — [arXiv:2512.21185](https://arxiv.org/abs/2512.21185)
- **LATTICE** — arXiv **2512.03052**, submitted 24 Nov 2025; two-stage (sparse voxelized geometry anchor → rectified-flow transformer for detail). Described in a Hunyuan3D 2.5 report as a shape foundation model. I **could not confirm any weight release**: github.com/zeqiang-lai/lattice returned HTTP 404 on fetch. — [arXiv:2512.03052](https://arxiv.org/abs/2512.03052)
- **AssetGen** — arXiv **2605.26137** (May 2026), "Deployable 3D Asset Generation at Interactive Speed". Contains a critical comparison against TRELLIS.2 (see Q3). Open-weight status not established. — [arXiv:2605.26137](https://arxiv.org/pdf/2605.26137)
- **UniForge3D** (xibushu), **MeshAxiom-Base** (AlayaLab) — both appear on HF image-to-3D trending in the last ~2 weeks with essentially zero adoption (46 and 22 respectively). Unverified. — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **MoGe 3** — in the ComfyUI changelog under a **21 Sep 2026** entry as "fine-detail geometry estimation from a single image", ViT-L and ViT-g checkpoints. This is monocular geometry estimation, not full 3D asset generation. — [docs.comfy.org/changelog](https://docs.comfy.org/changelog)
- **TripoSplat** (VAST, image-to-3D Gaussian splat) in the ComfyUI changelog, undated in the snippet — [docs.comfy.org/changelog](https://docs.comfy.org/changelog)

### Inferences
- The open ecosystem has effectively consolidated onto the **O-Voxel / sparse-voxel-latent family**: TRELLIS.2 defines the representation, Pixal3D is a fine-tune/rebuild on its backbone, and ComfyUI now ships both natively. Anything not in that family (SF3D, TripoSR, InstantMesh) is a generation behind and unmaintained.
- Tencent has bifurcated: **geometry research goes open (Pixal3D, Hunyuan3D-Part) while the flagship Hunyuan3D product line went closed after 2.1**. Planning a local pipeline around "the next Hunyuan" is not viable.
- Hi3D v1.0 is the single most interesting Oct-2026 event for a printing workflow because it is a **refiner**, not a competitor — it composes with TRELLIS.2/Pixal3D output rather than replacing it.

### Gaps
- **InstantMesh, Unique3D, CraftsMan3D, MeshAnything/MeshGPT**: no primary 2025–2026 source surfaced. I could not confirm whether these are abandoned or merely low-profile. Mesh-token (autoregressive face-sequence) models in particular produced *zero* 2026 hits, which is itself weak evidence the approach lost to sparse-voxel latents — but I cannot assert that.
- **TRELLIS.2 / Pixal3D / Hi3D exact parameter counts** beyond "4B" and "1.3B DiT" are not published.
- No GitHub star counts captured for Hunyuan3D-2.1, Pixal3D, Direct3D-S2, Step1X-3D, PartCrafter (only HF download counts and the TRELLIS.2 / Hi3D repo stats).
- Whether Hunyuan3D 2.1's license territory exclusion (EU/UK/South Korea) is accurate — only asserted by aggregators ([triposr.org](https://triposr.org/blog/hunyuan3d-versions), [cinevva](https://app.cinevva.com/guides/ai-3d-model-generators)); I did not read the LICENSE file.

---

## Q2. Per-model: VRAM, output representation, watertightness, maintenance

### Takeaway
Only TRELLIS.2 publishes a hard VRAM floor (**24 GB, Linux, A100/H100-verified**); Hi3D's top 1536³ tier was validated **only on a 96 GB H20** with no memory table published; and **no open model claims watertight output** — TRELLIS.2 explicitly ships a separate hole-filling step for print use.

### Cited Findings

| Model | Date | Params | Output rep. | Res. | VRAM | License | Maintained? |
|---|---|---|---|---|---|---|---|
| TRELLIS.2-4B | Dec 2025 | 4B | O-Voxel → textured GLB + PBR | 512³–1536³ | **≥24 GB**, Linux, A100/H100 verified | MIT | 12.5k★, native in ComfyUI Aug 2026; texture-inference code still unreleased |
| Pixal3D | May 2026 | 1.3B DiT (total n/s) | GLB mesh + PBR (baseColor/normal/AO baked) | 1024 / 1536 | not stated; has low-VRAM mode | MIT | native in ComfyUI Aug 2026 |
| Hi3D v1.0 (ex-Sparc3D) | 23 Oct 2026 | not stated | **geometry only**, `trimesh.Trimesh` → GLB | 512³/1024³/1536³ (1/2/3 passes) | only 96 GB H20 validated | Hi3D Open License 1.0 (not OSI) | 603★, 9 commits, inference-only |
| Hunyuan3D 2.1 | Jun 2025 | 3.3B shape + 2B paint | mesh + PBR | — | 10 GB shape / 21 GB texture / 29 GB both | Tencent Community | HF unchanged since Oct 17 2025 |
| SAM 3D Objects | Nov 2025 | — | textured mesh **or** Gaussian .ply | — | — | Meta SAM License | — |
| SF3D / SPAR3D | 2025 | — | textured GLB | — | ~6 GB | Stability Community | unchanged since Apr 2025 |
| TripoSR | Aug 2024 | — | mesh | — | ~6 GB | MIT | unchanged since Aug 2024 |

- **TRELLIS.2 VRAM: "at least 24GB of GPU memory. Verified on NVIDIA A100 and H100."** O-Voxel→mesh conversion takes **<100 ms on CUDA**; O-Voxel conversion <10 s on a single CPU. Timing on H100: **~3 s at 512³** (2 s shape + 1 s material), **~17 s at 1024³**, **~60 s at 1536³** (35 s shape + 25 s material). — [github.com/microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2)
- One aggregator says TRELLIS.2 "uses at least 16GB VRAM", contradicting the repo's 24 GB **[AGGREGATOR, likely wrong]** — [cmarix](https://www.cmarix.com/blog/top-open-source-ai-models-for-3d-image-generation/)
- A quantized **`ilintar/trellis2-gguf`** exists with **183k downloads** — strong signal the community is running TRELLIS.2 below 24 GB. — [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **TRELLIS.2 topology claims:** repo says it supports "open surfaces, non-manifold geometry, and internal enclosed structures"; the paper says O-Voxel "can robustly model arbitrary topology, including open, non-manifold, and fully-enclosed surfaces." **It does not claim watertight output.** — [github.com/microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2); [arXiv:2512.14692](https://arxiv.org/abs/2512.14692)
- "TRELLIS.2 raw meshes can occasionally contain small holes or minor topological discontinuities. Microsoft ships a hole-filling step for print-ready needs." Hunyuan3D 2.1 is described as producing "holeless production meshes." **[AGGREGATOR]** — [trify3d.com](https://trify3d.com/blog/trellis-2-vs-hunyuan-3d)
- **Hi3D hardware:** Linux, Python 3.10, NVIDIA GPU **compute capability ≥8.0**, CUDA 12.0–12.5, **no CPU inference path**. "The 1536³ setting has only been validated on [a 96 GB H20]... peak memory and feasibility on smaller cards have not been established." No per-resolution VRAM figures. — [github.com/hi3d-official/Hi3Dv1.0](https://github.com/hi3d-official/Hi3Dv1.0)
- A third-party desk review estimates "a 512³ single pass may fit on a 24 GB card, but no memory table has been published", and notes **flash-attn has no fallback, so a build failure is fatal**. Author Rowan Sterling did **not** run the model; OrcaRouter sells API gateway access and the post pitches its own service. — [orcarouter.ai](https://www.orcarouter.ai/blog/hi3d-v1-0-3d-printing-reality-check) **[AGGREGATOR with commercial conflict]**
- **Hi3D output caveats for printing:** geometry only — no textures, materials, or vertex colors; output is **recentered and normalized to unit maximum radius**, so original world coordinates and absolute scale are lost (you must rescale to mm yourself). Watertightness is **not stated** anywhere in the repo. — [github.com/hi3d-official/Hi3Dv1.0](https://github.com/hi3d-official/Hi3Dv1.0)
- **Hi3D does not repair, it magnifies:** the README admits "coarse structure matters" and that severe coarse-mesh errors persist — non-manifold edges, self-intersections and inverted normals are made *finer*, not corrected. — [github.com/hi3d-official/Hi3Dv1.0](https://github.com/hi3d-official/Hi3Dv1.0); emphasized in [orcarouter.ai](https://www.orcarouter.ai/blog/hi3d-v1-0-3d-printing-reality-check)
- Hi3D's press release claims a **90% slicing success rate**; this figure "appears nowhere in the repo" and there is no slicer, test set, failure definition, or baseline to reproduce it. Press release also calls it "the first production-validated open-source AI 3D model" and "validated in real production workflows" while naming no customer, workflow, or measured output. — [PR Newswire](https://www.prnewswire.com/news-releases/hi3d-v1-0-goes-open-source-the-first-production-validated-open-source-ai-3d-model-302917973.html) **[PROMO]**; critique in [orcarouter.ai](https://www.orcarouter.ai/blog/hi3d-v1-0-production-validated-claim)
- **Hunyuan3D 2.1 memory: 10 GB shape, 21 GB texture, 29 GB both** **[AGGREGATOR]** — [trify3d.com](https://trify3d.com/blog/trellis-2-vs-hunyuan-3d)
- **ComfyUI native support (22 Aug 2026):** PR Comfy-Org/ComfyUI #14718 merged, adding TRELLIS.2 and Pixal3D with a rebuilt 3D pipeline — new Load/Preview/Save 3D nodes, mesh post-processing nodes, extended PBR texturing stage, with "no custom nodes, no compiled CUDA extensions, no PyTorch downgrades, and no non-commercial dependencies." — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native); [comfyui-wiki](https://comfyui-wiki.com/en/news/2026-08-22-trellis2-pixal3d-native-comfyui)
- In ComfyUI, Pixal3D and TRELLIS.2 share one graph: a `Boolean (Switch to Trellis2)` node defaults to `false` (Pixal3D) and `true` loads the TRELLIS.2 UNet. Pixal3D's ComfyUI shape refinement/upsampling stage targets **1536**. Model files are distributed as `pixal3d_int8_convrot.safetensors` (int8 UNet) plus bf16 VAEs — **int8 quantization is already the shipped default**. Output written to `ComfyUI/output/3d/`. VRAM not stated on the page. — [docs.comfy.org/tutorials/3d/pixal3d](https://docs.comfy.org/tutorials/3d/pixal3d)
- Pixal3D supports **multi-view input**: "a character turnaround sheet with front, side, and back views can improve side and back profiles," recommended for more accurate geometry. — [docs.comfy.org/tutorials/3d/pixal3d](https://docs.comfy.org/tutorials/3d/pixal3d)
- TRELLIS.2's official release does **not** include native multi-view generation **[AGGREGATOR]** — [cmarix](https://www.cmarix.com/blog/top-open-source-ai-models-for-3d-image-generation/). Hunyuan3D-2mv is the dedicated multi-view variant in the open Hunyuan line **[AGGREGATOR]** — same source.

### Inferences
- **A 24 GB consumer card (4090/5090) is the practical floor** for the current frontier, and the existence of `trellis2-gguf` plus Pixal3D's shipped int8 UNet suggests 16 GB is reachable with quantization at some quality cost.
- **Hi3D at 1536³ is probably out of reach on consumer hardware.** A 96 GB validation GPU with no published memory curve, plus 3 sequential passes, is not a reassuring profile. Hi3D at 512³ (single pass) is the realistic local target.
- **Nothing in the open stack is print-ready out of the box.** Expect a mandatory repair step (hole fill, manifold repair, scale-to-mm) between generation and slicer regardless of model.

### Gaps
- No published VRAM table for Hi3D at any resolution, and none for Pixal3D at all.
- No independent measurement of TRELLIS.2 or Pixal3D peak VRAM on 16 GB / 24 GB consumer cards.
- Watertightness is **unmeasured for every open model** — no source quantifies hole count, manifold-edge count, or slicer success on a controlled test set. The one number that exists (Hi3D's "90%") is unreproducible.

---

## Q3. What do head-to-head comparisons say about geometry quality ranking?

### Takeaway
The best primary evidence — the TRELLIS.2 paper's own tables and the Pixal3D paper's own tables — both show **enormous** margins over the 2025 cohort (TRELLIS v1, Hunyuan3D 2.1, Direct3D-S2, Step1X-3D, Hi3DGen, TripoSG), with TRELLIS.2 taking **66.5% user preference vs Hunyuan3D 2.1's 13.3%**, and Pixal3D then beating TRELLIS *v1* by ~4× on Chamfer distance. **Both are self-reported.** No independent 2026 benchmark that includes TRELLIS.2 was found, and the 2025 independent benchmarks that do exist (SAM 3D, Cue3D) put TRELLIS v1 and Hunyuan3D-2 roughly level.

### Cited Findings

**TRELLIS.2 paper, Table 1 — shape reconstruction (VAE fidelity), Toys4K / Sketchfab Featured.** Lower MD/CD better; higher normal-map PSNR better. — [arXiv:2512.14692 HTML](https://arxiv.org/html/2512.14692v1)

| Method | Downsample | Toys4K MD↓ | Toys4K CD↓ | Toys4K Normal PSNR↑/LPIPS↓ | Sketchfab MD↓ | Sketchfab CD↓ | Sketchfab PSNR↑/LPIPS↓ |
|---|---|---|---|---|---|---|---|
| Trellis (v1) | 4× | 85.07 | 2.755 | 30.29 / 0.067 | 49.20 | 8.171 | 24.31 / 0.110 |
| Direct3D-S2 512 | 8× | 137.6 | 23.85 | 26.34 / 0.138 | 128.0 | 26.64 | 22.76 / 0.159 |
| Direct3D-S2 1024 | 8× | 73.17 | 13.45 | 27.38 / 0.134 | 70.13 | 14.06 | 23.82 / 0.138 |
| SparseFlex 512 | 4× | 1.303 | 0.8366 | 36.56 / 0.027 | 3.221 | 1.881 | 29.46 / 0.055 |
| SparseFlex 1024 | 4× | 0.3132 | 0.8062 | 37.34 / 0.042 | 0.7593 | 1.129 | 32.12 / 0.036 |
| **TRELLIS.2 512** | 16× | 0.0323 | 0.5890 | 39.54 / 0.013 | 0.1572 | 0.7447 | 31.00 / 0.034 |
| **TRELLIS.2 1024** | 16× | **0.0042** | **0.5660** | **43.11 / 0.005** | **0.0170** | **0.6402** | **35.26 / 0.013** |

Dora (2.0K / 4.1K tokens) is also in the table with much higher MD and CD. The paper claims it "consistently outperforms all baselines by a substantial margin across every metric." Note the striking detail: TRELLIS.2 achieves this at **16× downsampling** vs baselines at 4–8×, i.e. better fidelity from a *more* compressed latent. Its VAE encodes a **1024³ asset into ~9.6K tokens** "with negligible perceptual degradation upon reconstruction."

**TRELLIS.2 paper, Table 2 — image-to-3D generation.** — [arXiv:2512.14692 HTML](https://arxiv.org/html/2512.14692v1)

| Method | CLIP↑ | CLIP-N↑ | ULIP-2↑ | Uni3D↑ | Pref%↑ | Pref-N%↑ |
|---|---|---|---|---|---|---|
| Trellis (v1) | 0.876 | 0.748 | 0.470 | 0.414 | 6.40% | 2.82% |
| Hi3DGen | – | 0.753 | 0.395 | 0.373 | – | 6.57% |
| Direct3D-S2 | – | 0.746 | 0.420 | 0.392 | – | 12.2% |
| Step1X-3D | 0.875 | 0.738 | 0.464 | 0.411 | 11.8% | 0.469% |
| Hunyuan3D 2.1 | 0.869 | 0.753 | 0.474 | 0.427 | 13.3% | 7.51% |
| **TRELLIS.2** | **0.894** | **0.758** | **0.477** | **0.436** | **66.5%** | **69.0%** |

Note the pattern: the automatic alignment metrics (CLIP/ULIP/Uni3D) separate the models by only ~1–5%, while **human preference separates them 5:1**. "Pref-N%" is preference judged on *normal maps* (i.e. geometry without texture) — TRELLIS.2 wins that even more decisively (69.0%) than the textured vote. **Sparc3D and TripoSG appear only in related work, with no reported metrics.**

**Pixal3D paper tables — self-reported, and notably it does NOT include TRELLIS.2 as a baseline despite being built on it.** — [arXiv:2605.10922 HTML](https://arxiv.org/html/2605.10922v1)

Table 1, single-view Toys4K (rendered vs GT normals):

| Method | IoU↑ | PSNR↑ | LPIPS↓ | Normal err Mean↓ | 11.25°↑ | 30°↑ |
|---|---|---|---|---|---|---|
| TRELLIS (v1) | 79.48 | 20.98 | 0.204 | 25.00 | 46.82 | 70.80 |
| TripoSG | 73.54 | 19.73 | 0.250 | 28.55 | 39.85 | 64.81 |
| Hunyuan3D-2.1 | 83.33 | 21.96 | 0.179 | 21.19 | 51.37 | 75.83 |
| Direct3D-S2 | 74.23 | 19.49 | 0.268 | 29.99 | 37.56 | 63.20 |
| **Pixal3D** | **93.57** | **24.21** | **0.108** | **16.63** | **53.13** | **85.35** |

Table 3, multi-view Toys4K (CD ×10⁻⁴↓ / EMD ×10⁻²↓ / F-Score↑):

| Method | 2 views | 4 views | 6 views |
|---|---|---|---|
| VGGT | 613.55 / 19.60 / 9.57 | 881.53 / 21.71 / 10.25 | 2791.10 / 25.33 / 9.67 |
| TRELLIS (v1) | 21.39 / 2.40 / 43.68 | 18.35 / 2.19 / 45.90 | 18.13 / 2.16 / 46.02 |
| **Pixal3D** | **5.27 / 1.13 / 64.94** | **4.73 / 1.05 / 67.85** | **4.16 / 1.00 / 69.04** |

Table 2, in-the-wild user study (30 participants, absolute 1–5 scale, not pairwise): TRELLIS 1.86 fidelity / 1.99 quality; TripoSG 2.25/2.14; Hunyuan3D-2.1 2.77/2.50; Direct3D-S2 3.21/3.64; **Pixal3D 4.91/4.74**. Pixal3D claims it "approach[es] the fidelity level of reconstruction."

**Independent / third-party benchmarks (none include TRELLIS.2)**

- **SAM 3D paper (arXiv 2511.16624), Table 2** — Chamfer↓ / F1@0.01↑: Trellis **0.0902**; HY3D-2.0 **0.0866**; HY3D-2.1 **0.1126**; SAM 3D **0.0400 / 0.2344** (best). — [arXiv:2511.16624](https://arxiv.org/pdf/2511.16624). Self-reported by Meta, but the first independent-ish table where Hunyuan 2.1 scores *worse* than Hunyuan 2.0.
- **Cue3D (arXiv 2511.22121)** — on GSO and Toys4K, Hunyuan3D-2 and Trellis are the top two native 3D generators; "Trellis demonstrates slightly better overall 3D quality, whereas Hunyuan3D-2 slightly excels in symmetry and visible surface quality." — [arXiv:2511.22121](https://arxiv.org/pdf/2511.22121)
- **Hi3DEval (arXiv 2508.05609)** — human-judgment leaderboard, not Chamfer/F-score: Hunyuan3D 2.5 highest overall (16.561); Trellis 4th (15.1989). Note 2.5 is API-only. — [arXiv:2508.05609](https://arxiv.org/pdf/2508.05609)
- **Plant-reconstruction study (PMC12888700)** — domain-specific (single-image bean plants, i.e. thin-structure-heavy): Hunyuan3D beats Trellis on both metrics, CD **0.00515 vs 0.00626** and F-score **0.8597 vs 0.7920**. — [PMC12888700](https://pmc.ncbi.nlm.nih.gov/articles/PMC12888700/)
- **Counter-evidence on TRELLIS.2:** the AssetGen paper (arXiv 2605.26137, May 2026) found "Trellis 2 is less robust than AssetGen and the commercial baselines on complex inputs" and showed an example where "the fingers are distorted despite the high polygon count." **This is a competing-method paper, so weigh accordingly.** — [arXiv:2605.26137](https://arxiv.org/pdf/2605.26137)
- **Direct3D-S2 mesh autoencoding** reported at CD **2.713 on Topo-Bench** and **2.313 on Dora-Bench**, per a paper-listing site that I could not confirm against the paper itself — [sota2.com](https://www.sota2.com/research/paper/68fa78e21e209131cea7afdb) **[AGGREGATOR, unverified]**

**3D Arena (ELO leaderboard)**

- 3D Arena uses anonymous pairwise comparisons with ELO ratings; the 2025 paper found **textured models scored well above untextured ones**, but noted some untextured models "like Hi3DGen, achieved higher ratings than multiple textured alternatives." — [3darena.art/about](https://3darena.art/about); [ResearchGate leaderboard figure](https://www.researchgate.net/figure/3D-Arena-Leaderboard-All-Models_tbl2_392942057)
- The only ranking snapshot found names **Cube (Common Sense Machines)** as top model — but that post is from **March 2025** and ~19 months stale. — [dylan_ebert_ on X](https://x.com/dylan_ebert_/status/1902383506262458461)
- **I could not reach the live leaderboard** — `3darena.art` failed DNS resolution (ENOTFOUND) on fetch.
- **Community topology vote** (cited via HF posts): Hunyuan3D-2 1st, TRELLIS 2nd, Hunyuan3D-2.1 3rd for *topology*. Vintage unclear, predates TRELLIS.2. — [huggingface.co/posts/dylanebert](https://huggingface.co/posts/dylanebert/577211626996199) **[community vote, not a measurement]**

### Inferences
- **The Pref-N% column is the single most decision-relevant number in all of this** for a geometry-first user: 69% preference on *normal-map-only* renders means TRELLIS.2's lead is in the geometry, not the texture. That is exactly the axis this ranking cares about.
- **Pixal3D is plausibly the current geometry champion, but it is unproven against TRELLIS.2.** Pixal3D is built on the TRELLIS.2 backbone and beats TRELLIS *v1* by ~4× on Chamfer, yet conspicuously omits TRELLIS.2 from every table. Its IoU jump (79→94) and normal-error drop (25°→16.6°) come from pixel-aligned back-projection, which is a reconstruction-style gain on the *visible* front face — it says nothing about the unseen back.
- Practical ranking for geometry fidelity, late Oct 2026, with confidence noted:
  1. **Pixal3D** (May/Sep 2026, MIT) — best front-face fidelity, pixel-aligned; *moderate confidence, self-reported only*
  2. **TRELLIS.2-4B** (Dec 2025, MIT) — best all-round geometry, only model with a published normal-map-only human preference win; *high confidence*
  3. **Hi3D v1.0** as a *post-process* on top of either, not a competitor; *low confidence on print-readiness*
  4. **Hunyuan3D 2.1** (Jun 2025) — close to TRELLIS v1, clearly behind TRELLIS.2; strongest *texture*; stale
  5. Direct3D-S2 / Step1X-3D / Hi3DGen / TripoSG — a generation behind
  6. SF3D / SPAR3D / TripoSR — fast, low-VRAM, not in the quality conversation
- Hunyuan3D 2.5 ranking #1 on Hi3DEval is **not actionable** — no weights.
- The gap between automatic metrics (~1–5% spread) and human preference (5:1 spread) means **Chamfer/F-score tables are nearly useless for picking a model at this quality tier.** Both frontier papers had to fall back on user studies.

### Gaps
- **No independent benchmark anywhere includes TRELLIS.2.** Every number favouring it comes from Microsoft's own paper. Same for Pixal3D and Tencent ARC.
- **No TRELLIS.2 vs Pixal3D head-to-head exists**, from anyone. This is the single biggest hole in the landscape.
- **No Hi3D v1.0 benchmark table exists in public** — the repo provides only visual comparisons and explicitly withholds the evaluation harness and benchmark splits.
- Live 3D Arena ELO standings unobtainable (DNS failure); current leader unknown.
- **I found no credible Reddit hands-on comparison threads.** Searches targeting r/StableDiffusion, r/3Dprinting and r/comfyui returned only SEO blogs. Either the search tool cannot reach Reddit or such threads are not indexed; I cannot distinguish. No miniature-scale print test of any open model was found.

---

## Q4. Which models are strong at sharp features, thin parts, and hard-surface/mechanical detail?

### Takeaway
**TRELLIS.2 is the only open model that makes sharp-feature preservation an explicit, repeated design claim**, backed by a dual-grid representation and gear/cockpit/thin-structure examples. Nothing else in the open space advertises hard-surface capability, and the one hands-on note on AI hard-surface detail (on a commercial tool) says panel lines come out "soft and clay-like."

### Cited Findings
- TRELLIS.2 paper, Introduction: the representation is designed to "preserve sharp edge features and normal discontinuities for accurate geometry reproduction." — [arXiv:2512.14692 HTML](https://arxiv.org/html/2512.14692v1)
- TRELLIS.2 §3.1.1: "**High precision and sharp feature preservation**" is listed as an explicit advantage of the **dual grid**. — same
- TRELLIS.2 §4.2: the method "faithfully preserve[s] fine-scale structures, sharp surface features, and internally complex or non-manifold shapes"; worked examples include "**detailed gears, enclosed cockpit and open leaves and flowers**." — same
- TRELLIS.2 Fig. 5 caption: results include "**thin structures, open surfaces, and translucent regions**." — same
- TRELLIS.2's normal-map PSNR of **43.11 / LPIPS 0.005** at 1024³ (vs SparseFlex 1024's 37.34/0.042 and TRELLIS v1's 30.29/0.067) is the best available quantitative proxy for edge/normal-discontinuity preservation. — same
- The **Pref-N% = 69.0%** metric is human preference judged on normal maps, i.e. shaded geometry with no texture to hide behind. — same
- **Pixal3D does *not* address sharp features or thin structures as distinct claims.** Its fine-detail examples are "keyboard layouts, facial details including eyes, the number and arrangement of flower petals" — detail *density*, not edge sharpness. — [arXiv:2605.10922 HTML](https://arxiv.org/html/2605.10922v1)
- Pixal3D's angular-accuracy metrics are relevant anyway: normal error mean **16.63°** vs Hunyuan3D-2.1's 21.19° and TRELLIS v1's 25.00°, and 85.35% of normals within 30° vs 70.80% for TRELLIS v1. — same
- **Hi3D v1.0 makes no explicit sharp-feature or thin-structure claim.** Its visual comparisons show "architectural moldings," "teeth," and "concentric grooves" — which are hard-surface-adjacent (moldings and grooves are exactly panel-line-class features). It warns that severe structural errors in the coarse input can persist. — [github.com/hi3d-official/Hi3Dv1.0](https://github.com/hi3d-official/Hi3Dv1.0)
- A third-party review notes Hi3D's **wall thickness, minimum feature size, and overhangs are unmeasured in the repo**. — [orcarouter.ai](https://www.orcarouter.ai/blog/hi3d-v1-0-3d-printing-reality-check) **[AGGREGATOR, desk review only]**
- **Sparc3D (the Hi3D predecessor paper)** uses a "sparse deformable marching-cubes representation, **Sparcubes**," that turns raw meshes into 1024³ surfaces by scattering **signed distance and deformation fields** onto a sparse cube for differentiable optimization. Deformation fields on marching-cubes vertices are the standard mechanism for recovering sharp creases that voxel-grid MC otherwise rounds off. Evaluated with CD (×10⁴), **Absolute Normal Consistency (ANC, ×10²)** and F1 (×10²) on ABO, Objaverse, and in-the-wild sets. — [arXiv:2505.14521](https://arxiv.org/html/2505.14521v2)
- A review reports Sparc3D remeshing at 1024 in ~30 s, 3× faster than its comparison pipeline, with lower CD and higher normal consistency and F1 — [voxelmatters](https://www.voxelmatters.com/sparc3d-introduces-next-gen-high-resolution-3d-model-generation/) **[AGGREGATOR]**. The sparc3d.org claim of "**100× lower Chamfer distance on wild meshes**" is marketing copy with no clear source — **treat as unverified** — [sparc3d.org](https://sparc3d.org/) **[PROMO]**. A third-party CD figure of 0.002 for 1024³ on ShapeNet/Objaverse is given without methodology **[AGGREGATOR, unverified]** — [vset3d.com](https://www.vset3d.com/sparc3d-a-game-changer-in-high-resolution-3d-modeling/)
- **Hi3DGen** (normal-bridged, MIT, Mar 2025) was singled out in the 3D Arena paper as an *untextured* model that still out-rated multiple textured models — evidence its geometry alone is competitive. — [3darena.art/about](https://3darena.art/about). One vendor blog claims a Hi3DGen user study against Hunyuan3D-2 and Trellis scored it highest on geometric fidelity; **no independent corroboration found** **[PROMO]**.
- **Hands-on hard-surface evidence (commercial tool, not open-weight):** a Meshy test reported good overall silhouettes but "micro-panel lines and sharp gauntlet bevels came out soft and clay-like," with a manual hard-surface pass in ZBrush recommended. — [Medium review](https://medium.com/illumination/meshy-ai-3d-generator-review-2026-full-production-pipeline-tested-298b006b4a42) **[AGGREGATOR]**
- Meshy shipped a dedicated "**Hard Surface Mode**" for cleaner topology on angular objects — a commercial feature with **no open-weight equivalent**. — [design4real.de](https://design4real.de/en/3d-models-with-ki/) **[AGGREGATOR]**
- General caveat from a printing-focused review: AI image-to-3D tools "aim to match the input image rather than produce watertight meshes, correct wall thickness, or clean topology." — [orefly.com](https://orefly.com/blog/ai-image-to-3d-model-fdm-printing-meshy-tripo3d-luma/) **[AGGREGATOR]**

### Inferences
- For panel lines, blades and lettering specifically, **TRELLIS.2 at 1536³ is the best-supported open choice**: it is the only model whose paper names sharp edges and normal discontinuities as a design target, demonstrates gears and thin plant structures, and wins a *geometry-only* human preference test.
- **Hi3D/Sparc3D's Sparcubes deformation-field mechanism is the most promising technical match for sharp features** of anything in the landscape — deformable MC vertices are precisely the fix for rounded creases — but there is **zero public measurement** of it on hard-surface content, and its headline numbers come from marketing.
- The most likely strong pipeline for miniatures is **TRELLIS.2 or Pixal3D at 1024–1536³ → Hi3D v1.0 refine at 512³ (the only tier likely to fit locally) → manual manifold/scale repair**. This is an inference, not something any source recommends.
- **Lettering is almost certainly going to fail on all of them.** No source makes any claim about text or raised lettering, and the Meshy hands-on suggests sub-millimetre relief is where these models smooth out.
- Hi3D's "concentric grooves" and "architectural moldings" examples are the closest thing in the landscape to a panel-line demonstration, which weakly supports using it as the refinement stage.

### Gaps
- **No controlled hard-surface or panel-line benchmark exists for any open model.** No source measured edge sharpness, minimum feature size, or crease angle error on mechanical geometry.
- **No source tests lettering or raised text.**
- **No measurement of thin-part survival** (blades, antennae, banner poles) — the only adjacent datapoint is the bean-plant study, where Hunyuan3D beat TRELLIS v1 on thin organic structures, which runs *against* the general ranking and may indicate TRELLIS-family weakness on very thin geometry. This is one small domain study; I would not build on it, but it is the only thin-structure number found.
- Whether Hi3D/Sparc3D actually preserves creases better than TRELLIS.2's dual grid: **completely unmeasured**, the two have never been compared.

---

## Q5. Is there a 2026 model explicitly targeting high-resolution geometry (1024³ or finer)?

### Takeaway
Yes — high-resolution geometry is *the* defining axis of the 2026 open releases. **TRELLIS.2 runs 512³–1536³**, **Pixal3D defaults to 1536** (1024 in low-VRAM mode), and **Hi3D v1.0 exists for nothing but pushing geometry to 1536³**. 1024³ is now the baseline, not the ceiling.

### Cited Findings
- **TRELLIS.2: 512³ to 1536³**, with H100 timings of ~3 s / ~17 s / ~60 s respectively. Its VAE encodes a 1024³ asset into ~9.6K tokens at 16× spatial downsampling. §4.5 notes "cascaded inference yielded finer details and enhanced structural stability." — [github.com/microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2); [arXiv:2512.14692 HTML](https://arxiv.org/html/2512.14692v1)
- **Pixal3D: inference defaults to 1536 standard / 1024 low-VRAM**, overridable; trains through 256→512→1024 for shape and texture; sparse DiT trained at 256, 384, 512 and 1024; DINOv2 inputs 518×518 with 37×37 patch tokens; back-projection uses a 64³ voxel grid. ComfyUI's Pixal3D refinement/upsampling stage targets **1536**. — [huggingface.co/TencentARC/Pixal3D](https://huggingface.co/TencentARC/Pixal3D); [docs.comfy.org/tutorials/3d/pixal3d](https://docs.comfy.org/tutorials/3d/pixal3d)
- **Hi3D v1.0: requests of 512, 1024 and 1536 run 1, 2 or 3 passes with sparse extraction grids of 512³, 1024³, 1536³.** Mechanism: progressively samples sparse latents, decodes with a **self-pruning sparse VAE**, extracts mesh. Input is (reference image + coarse mesh). — [github.com/hi3d-official/Hi3Dv1.0](https://github.com/hi3d-official/Hi3Dv1.0)
- **Sparc3D** (Hi3D's predecessor) introduced **Sparcubes** to represent raw meshes as 1024³ surfaces via sparse signed-distance + deformation fields. — [arXiv:2505.14521](https://arxiv.org/html/2505.14521v2)
- **Direct3D-S2** (May 2025, MIT) was the model that made 1024 training tractable: Spatial Sparse Attention yields **3.9× forward / 9.6× backward speedup** and "enables training at 1024 resolution using only 8 GPUs." — [arXiv:2505.17412](https://arxiv.org/pdf/2505.17412)
- **UltraShape 1.0** (arXiv 2512.21185) is explicitly a "scalable geometric refinement" two-stage framework doing voxel-based refinement at fixed spatial locations, but **states no resolution figure** and its weights are only promised. — [arXiv:2512.21185](https://arxiv.org/abs/2512.21185)
- **LATTICE** (arXiv 2512.03052) uses a sparse voxelized geometry anchor then a rectified-flow transformer for detail; resolution not captured, weights unconfirmed (repo 404). — [arXiv:2512.03052](https://arxiv.org/abs/2512.03052)
- A secondary post claims Hi3D offers "high-res geometry refinement up to 1536³" and that it's usable "for 3D printing, physical prototyping" — matches the repo, but the post is a secondary source — [Paul Couvert on X](https://x.com/itsPaulAi/status/2113887594597527577) **[SECONDARY]**
- An aggregator claims Pixal3D "runs at 1024, the only resolution its single-image mode supports" — **this contradicts the model card's 1536 default** **[AGGREGATOR, likely wrong]** — [image-to-3dlab README](https://github.com/Bingeljell/image-to-3dlab)

### Inferences
- A **coarse-to-fine cascade is now the standard architecture** across every 2026 release (TRELLIS.2 cascaded inference, Pixal3D progressive training, Hi3D multi-pass, UltraShape two-stage, LATTICE anchor-then-detail). This convergence is itself the strongest signal that single-shot high-res generation does not work and refinement is mandatory.
- **1536³ is where the hardware wall is**, not the algorithm wall. TRELLIS.2 at 1536³ takes 60 s on an H100 and needs 24 GB+; Hi3D at 1536³ was only validated on 96 GB. On a consumer card, 1024³ is the realistic high-quality tier.
- Hi3D's "self-pruning sparse VAE" and multi-pass structure mean its cost scales with surface area, not volume — which is why 1536³ is even conceivable, but also why a highly detailed miniature (lots of surface) will be its worst case.

### Gaps
- No published resolution figure for UltraShape 1.0 or LATTICE; neither has confirmed weights.
- No measured VRAM-vs-resolution curve for any of the three frontier models.
- Whether TRELLIS.2's 1536³ tier actually *resolves* more real detail than its 1024³ tier, or just produces denser meshes, is unmeasured — Table 1 only reports 512 vs 1024.

---

## Q6. Which image-to-3D models also do part decomposition?

### Takeaway
Three credible open options — **Hunyuan3D-Part (P3-SAM + X-Part, Sep 2025, Tencent Community License)**, **PartCrafter (NeurIPS 2025, MIT, 8 GB VRAM)** and **NVIDIA PartPacker (Jun 2025, non-commercial)** — plus 2026 research (**UniPart**, SAM3D-Part, SCULPT) that is paper-stage. PartCrafter is the only one that goes **straight from a single image to multiple separate part meshes in one pass with no segmentation input**, which makes it the best fit for splitting limbs/weapons for printing.

### Cited Findings
- **PartCrafter** (NeurIPS 2025, arXiv/GitHub wgsxm/PartCrafter, MIT): code open-sourced **July 2025**; produces several parts in one pass from a single image; runs on a GPU with **at least 8 GB VRAM**; weights auto-download; works "without relying on any 2D or 3D segmentation information that existing models need." — [github.com/wgsxm/PartCrafter](https://github.com/wgsxm/PartCrafter); [NeurIPS 2025 paper](https://papers.nips.cc/paper_files/paper/2025/file/32cc61322f1e2f56f989d29ccc7cfbb7-Paper-Conference.pdf)
- **Hunyuan3D-Part** (Tencent, 28 Sep 2025, Tencent Community License): two components — **P3-SAM**, billed as "the industry's first native 3D part segmentation model", and **X-Part**, the part generation model. Tencent says it "eliminates the use of 2D SAM during training, relying solely on a large-scale dataset with **3.7 million shapes** and clean part annotations", and claims it "outperforms all existing open and close-source models." Weights on HF at `tencent/Hunyuan3D-Part`; HF shows `Hunyuan3D-Omni` at 5.68k downloads / 204 likes, last updated Oct 17 2025. — [github.com/Tencent-Hunyuan/Hunyuan3D-Part](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part); [Tencent Hunyuan on X](https://x.com/TencentHunyuan/status/1971491034044694798) **[vendor claim]**; [HF trending](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending)
- **Critical limitation:** Hunyuan3D-Part's README "recommends using meshes from Hunyuan3D V2.5 or V3.0 as input" — **both of which are API-only with no weights.** — [search summary of repo README](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part)
- **NVIDIA PartPacker**, 11 Jun 2025, **non-commercial research license** — [cinevva timeline](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) **[AGGREGATOR]**
- **OmniPart** (arXiv 2507.06165, Jul 2025): autoregressive transformer that predicts **explicit 3D part bounding boxes**; evaluated on 180K annotated objects. — [emergentmind](https://www.emergentmind.com/papers/2507.06165)
- **UniPart** (arXiv 2512.09435, revised March 2026): "Part-Level 3D Generation with Unified 3D Geom-Seg Latents", **built on Hunyuan3D-2.1** (i.e. on an open base). In its own benchmark: **PartCrafter CD 1.03 / F1 46.08 / IoU 5.63** vs **OmniPart CD 1.99 / F1 85.04 / IoU 27.94** — so PartCrafter has the better Chamfer distance while OmniPart is far better on F1 and IoU. Self-reported by a competing method. — [arXiv:2512.09435](https://arxiv.org/html/2512.09435)
- **2026 papers, status unconfirmed:** SAM3D-Part (arXiv 2609.15639, "Interactive Part Selection and Generation from 3D Objects") and SCULPT (arXiv 2608.13541, "Subtractive Composition for 3D Part Generation") appeared only as citation entries; **open-source status not established**. — [arXiv:2609.15639](https://arxiv.org/pdf/2609.15639); [arXiv:2608.13541](https://arxiv.org/pdf/2608.13541)
- **Hunyuan3D Studio** (arXiv 2509.12815) is described as an end-to-end pipeline for game-ready assets — relevance to part decomposition not confirmed. — [arXiv:2509.12815](https://arxiv.org/pdf/2509.12815)

### Inferences
- **PartCrafter is the practical pick** for printing: single image in, separate part meshes out, 8 GB VRAM, MIT license, no dependency on closed models. Its better Chamfer (1.03 vs 1.99) suggests more accurate part *surfaces*, while OmniPart's much higher F1/IoU suggests better part *boundaries* — for printing, boundary placement matters less than surface accuracy, since you can re-cut a seam but cannot un-blur a blade.
- **Hunyuan3D-Part is a trap in a local-only workflow**: its own README points at two models (2.5 / 3.0) you cannot download. Feeding it TRELLIS.2 or Hunyuan3D-2.1 meshes instead is untested.
- The part-decomposition field is **a full generation behind the single-mesh field** — the best open options are all from mid-to-late 2025 and none has been rebuilt on the 2026 sparse-voxel frontier. Expect part-mode geometry to be noticeably worse than TRELLIS.2's.
- Realistic workflow inference: generate the best single mesh with TRELLIS.2/Pixal3D, then segment it with **P3-SAM** (segmentation only, no closed-model dependency) rather than regenerating via a part model. Unverified by any source.

### Gaps
- No source compares part-model geometry quality against single-mesh models — so the quality cost of using PartCrafter instead of TRELLIS.2 is unknown.
- PartCrafter's part count limit, and whether it handles weapon/limb separation on humanoid figures specifically, is not documented in anything I found.
- Hunyuan3D-Part's parameter count, VRAM requirement and whether it accepts TRELLIS.2 meshes are all unknown.
- SAM3D-Part and SCULPT open-weight status unresolved.
- No information found on whether any part model preserves watertightness per part — critical for printing, since each part must slice independently.

---

## Cross-cutting notes for the report writer

- **Dating discipline:** TRELLIS v1 (Dec 2024), TripoSR (Aug 2024), SF3D/SPAR3D (Jan–Apr 2025), InstantMesh/Unique3D/CraftsMan3D (all pre-2025, no recent activity) should all be marked **background/superseded**. The live landscape is: TRELLIS.2 (Dec 2025), Pixal3D (May 2026), Hi3D v1.0 (Oct 2026).
- **The single most important naming fact:** *Sparc3D was renamed Hi3D*, and *Hi3D v1.0 is not Hi3DGen*. Three similarly named things: **Hi3DGen** (Stable-X, Mar 2025, MIT, normal-bridged generator), **Sparc3D/Hi3D v1.0** (Oct 2026, custom license, refiner), **Hi3DEval** (Aug 2025, evaluation benchmark). Conflating them is easy and would be a serious error in the report.
- **License ranking for someone who might sell prints:** MIT (TRELLIS.2, Pixal3D, PartCrafter, Direct3D-S2, Hi3DGen, TripoSG) > Apache 2.0 (Step1X-3D) > Hi3D Open License 1.0 (commercial OK below 200k MAU / $1M monthly, attribution required) > Tencent Community (Hunyuan3D 2.1, Hunyuan3D-Part; reported EU/UK/South Korea exclusion, unverified) > Meta SAM License (custom, export controls) > NVIDIA PartPacker (**non-commercial only**).
- **Every quality number favouring a frontier model is self-reported.** There is no independent 2026 benchmark of TRELLIS.2, Pixal3D or Hi3D. The report should not present the ranking as settled.
