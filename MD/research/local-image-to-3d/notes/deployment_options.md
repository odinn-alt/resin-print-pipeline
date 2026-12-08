# Deployment paths for open-weight image-to-3D on Windows 11 + RTX 5070 Ti (16GB, Blackwell sm_120)

Research date: 2026-10-28. Target machine: Windows 11 Home 26200, RTX 5070 Ti 16GB (sm_120 / compute_120), Blender 5.2 installed, ComfyUI downloaded but not installed, **no Docker, no WSL**.

Headline finding up front, because it reorders the whole menu: **as of 2026-08-31 TRELLIS.2 and Pixal3D are built into ComfyUI core** (v0.34.0+), with no compiled CUDA extensions and no PyTorch downgrade required. That makes the "install a custom node pack and compile a rasterizer" era largely optional. Everything below is ranked against that.

---

## COMFYUI ROUTE: which custom node packs support image-to-3D as of Oct 2026, maintenance status, Blackwell/torch 2.7+/CUDA 12.8 support, Windows failure modes, prebuilt wheels

### Takeaway
The lowest-friction path is now **no custom nodes at all**: ComfyUI core gained native TRELLIS.2 + Pixal3D nodes on 2026-08-31, explicitly advertised as "no compiled CUDA extensions, no PyTorch downgrades," which removes the exact class of problem that makes 3D packs painful on Blackwell. Of the custom packs, kijai/ComfyUI-Hunyuan3DWrapper is the most alive and now ships wheels up to torch 2.10/cu130 — but its bundled `custom_rasterizer` wheels are reported as **not built for sm_120**, so a 5070 Ti needs a local compile with `TORCH_CUDA_ARCH_LIST=12.0`. MrForExample/ComfyUI-3D-Pack is not archived but shows no evidence of Blackwell support; its only documented build target is torch 2.5.1+cu124.

### Cited Findings

**ComfyUI core native 3D (the recommended route)**
- ComfyUI's official blog post "Trellis.2 and Pixal3D Are Now Native in ComfyUI" is dated **August 31, 2026**, and says to update to "the latest version 0.34.0" — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- The post states the native integration requires **no compiled CUDA extensions and no PyTorch downgrades**, because the post-processing was reimplemented in PyTorch and SciPy — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- New/relevant core nodes named: Load 3D (Advanced), Preview 3D (Advanced), Save 3D (Advanced), Remesh Mesh, Decimate Mesh, Smooth Mesh Normals, Fill Holes, Merge Meshes, Paint Mesh, Render Mesh, plus a new UV unwrapping node — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- TRELLIS.2 is a **4-billion-parameter** model producing assets at effective resolutions up to **1536³**; the post says it "runs on consumer hardware" but gives no VRAM figure — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- The post is candid about quality: closed-source generators (Hunyuan 3D, Tripo, Rodin) "still produce better results," and Pixal3D "generally performs better than Trellis.2" because its mesh aligns more closely to the input image. On textures: "Are these textures perfect? No." — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- Models are free for commercial use with no non-commercial dependencies — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- Workflow template: `templates/3d_pixal3d_trellis2_image_to_model.json` in the Comfy-Org workflow_templates repo — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- Exact model files and placement, from the official tutorial — [docs.comfy.org/tutorials/3d/trellis2](https://docs.comfy.org/tutorials/3d/trellis2):
  - `models/diffusion_models/trellis_2_int8_convrot.safetensors` (from `Comfy-Org/TRELLIS.2`)
  - `models/diffusion_models/pixal3d_int8_convrot.safetensors` (from `Comfy-Org/Pixal3D`) — loaded by default
  - `models/vae/trellis_2_shape_vae_bf16.safetensors`
  - `models/vae/trellis_2_texture_vae_bf16.safetensors`
  - `models/clip_vision/dino_v3_L_naf_fp32.safetensors` (from `Comfy-Org/Pixal3D`; swappable for `dino_v3_vit_l.safetensors` in the TRELLIS.2 repo)
  - `models/background_removal/birefnet.safetensors` (from `Comfy-Org/BiRefNet`)
  - Both diffusion checkpoints are required; a switch selects which runs. Output lands in `ComfyUI/output/3d/ComfyUI/`.
- Documented troubleshooting for the native route is thin: missing nodes = outdated ComfyUI (try Nightly) or nodes that failed to import at startup; Comfy Cloud lags the stable release — [docs.comfy.org/tutorials/3d/trellis2](https://docs.comfy.org/tutorials/3d/trellis2)
- The tutorial does **not** list file sizes, VRAM requirements, or any GPU/driver notes — [docs.comfy.org/tutorials/3d/trellis2](https://docs.comfy.org/tutorials/3d/trellis2)
- A second Comfy-Org HF repo is involved for FOV estimation: `Comfy-Org/MoGe` — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)

**kijai/ComfyUI-Hunyuan3DWrapper** (most-maintained custom pack; ~1k stars, 207 commits, 140 open issues at time of reading)
- Repo covers **Hunyuan3D-2 only** per its README; 2.1 / 2.5 / 3.0 are not mentioned — [github.com/kijai/ComfyUI-Hunyuan3DWrapper](https://github.com/kijai/ComfyUI-Hunyuan3DWrapper)
- Portable install command: `python_embeded\python.exe -m pip install -r ComfyUI\custom_nodes\ComfyUI-Hunyuan3DWrapper\requirements.txt` — [github.com/kijai/ComfyUI-Hunyuan3DWrapper](https://github.com/kijai/ComfyUI-Hunyuan3DWrapper)
- Texture generation requires a compiled `custom_rasterizer`; geometry-only generation works without it. `mesh_processor` (differentiable_renderer) is built with `setup.py build_ext --inplace` and is only used for vertex inpainting — a slower CPU fallback exists and the node can be bypassed — [github.com/kijai/ComfyUI-Hunyuan3DWrapper](https://github.com/kijai/ComfyUI-Hunyuan3DWrapper)
- The repo's `wheels/` directory currently contains (verified by directory listing, 2026-10-28) — [github.com/kijai/ComfyUI-Hunyuan3DWrapper/tree/main/wheels](https://github.com/kijai/ComfyUI-Hunyuan3DWrapper/tree/main/wheels):
  - `custom_rasterizer-0.1-cp312-cp312-win_amd64.whl`
  - `custom_rasterizer-0.1.0+torch260.cuda126-cp312-cp312-win_amd64.whl`
  - `custom_rasterizer-0.1.0+torch270.cuda128-cp312-cp312-win_amd64.whl`
  - `custom_rasterizer-0.1.0+torch2100.cuda130-cp312-cp312-win_amd64.whl`
  - (The presence of torch 2.7/cu128 and torch 2.10/cu130 wheels is direct evidence the repo has been updated well past its cu126-era README text.)
- Known Windows build pitfalls from the README: missing `Python.h` when compiling against embedded Python (points to the triton-windows instructions); high-poly UV wrapping needs a manual xatlas upgrade (uninstall xatlas, clone xatlas-python + xatlas, comment out two `#if 0`/`#endif` lines in `xatlas.cpp`, pip install); Preview3D requires a very recent ComfyUI — [github.com/kijai/ComfyUI-Hunyuan3DWrapper](https://github.com/kijai/ComfyUI-Hunyuan3DWrapper)
- Wheel/torch matching advice: check `python_embeded\python.exe -c "import torch; print(torch.__version__)"` before picking a wheel — [comfyui-wiki.com Hunyuan3D-2 guide](https://comfyui-wiki.com/en/tutorial/advanced/3d/huanyuan3d-2)

**The Blackwell-specific evidence (this is the single best source for the 5070 Ti)**
- There is a dedicated guide repo: `webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide`, **tested on an RTX 5070 Ti 16GB (sm_120), Windows 11, Python 3.12 (ComfyUI `python_embeded`), PyTorch 2.8.0+cu128, CUDA Toolkit 12.8, VS 2022 Build Tools MSVC v14.44**, with the page stating "Tested on… April 2026" — [github.com/webportalim/...Blackwell-Installation-Guide](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)
- That guide claims **all four bundled wheels are unusable on sm_120**: `custom_rasterizer-0.1-cp312` (unknown), `+torch260.cuda126`, `+torch270.cuda128`, and `+torch2100.cuda130` are each described as built for sm_90 / incompatible. **You must compile from source with `TORCH_CUDA_ARCH_LIST=12.0`.** — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)
- Prerequisites it specifies: VS 2022 Build Tools from `https://aka.ms/vs/17/release/vs_BuildTools.exe` with the "Desktop development with C++" workload; CUDA Toolkit 12.8 (NVIDIA 12.8.0 archive, Windows x86_64 exe local); other CUDA versions may stay installed alongside. **"Do NOT use Visual Studio 2026. CUDA 12.8 only supports VS 2017–2022."** — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)
- Extra deps the node needs beyond requirements.txt: `Cython`, then `insightface onnxruntime-gpu` (installed with `python_embeded\python.exe -m pip install ...`) — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)
- Required `setup.py` patch (Blackwell only): in `custom_nodes\ComfyUI-Hunyuan3DWrapper\hy3dgen\texgen\custom_rasterizer\setup.py`, change `nvcc_args = []` to `nvcc_args = ['--allow-unsupported-compiler']`, because CUDA 12.8 doesn't officially support VS 2022 v14.44+ — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)
- The compile environment (one CMD window, all `set` vars session-scoped; replace `14.44.35207` with your MSVC version) — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide):
  ```cmd
  set PATH=C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64;C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin;C:\Windows\System32
  set INCLUDE=...MSVC\14.44.35207\include;...Windows Kits\10\Include\10.0.26100.0\{ucrt,um,shared}
  set LIB=...MSVC\14.44.35207\lib\x64;...Windows Kits\10\Lib\10.0.26100.0\{ucrt,um}\x64
  set CUDA_HOME=C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8
  set TORCH_CUDA_ARCH_LIST=12.0
  set VCToolsInstallDir=C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC\14.44.35207\
  cd \custom_nodes\ComfyUI-Hunyuan3DWrapper\hy3dgen\texgen\custom_rasterizer
  <ComfyUI_root>\python_embeded\python.exe setup.py build_ext --inplace
  <ComfyUI_root>\python_embeded\python.exe -m pip install . --force-reinstall
  ```
  A successful build ends by copying `custom_rasterizer_kernel.cp312-win_amd64.pyd` into the current directory.
- Documented error → cause table — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide):
  - `No module named 'custom_rasterizer'` → wheel/extension not installed; compile.
  - `Windows fatal exception: code 0xc0000139` → DLL mismatch from wrong wheel for your torch/CUDA; recompile.
  - `CUDA error: no kernel image is available for execution on the device` → built for the wrong arch; set `TORCH_CUDA_ARCH_LIST=12.0`.
  - `unsupported Microsoft Visual Studio version` → VS 2026 or wrong VS on PATH.
  - `Config not found at .../unet/config.json` → models nested one folder too deep (see the `xcopy` fix below).
  - `CUDA version mismatch` → wrong CUDA active; fix `CUDA_HOME` + PATH.
- Model layout it prescribes: `hunyuan3d-dit-v2-0-fp16.safetensors` (from `Kijai/Hunyuan3D-2_safetensors`) → `models/diffusion_models/hy3dgen/`; `hunyuan3d-paint-v2-0` and `hunyuan3d-delight-v2-0` (diffusers) → `models/diffusers/...`; plus any SDXL checkpoint and ControlNet Union SDXL under `models/checkpoints/SDXL/`. `snapshot_download` nests files, so verify `/models/diffusers/hunyuan3d-paint-v2-0/unet/config.json` exists and `xcopy` contents up a level if not — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)
- Caveat on this source's weight: the repo has **1 star, 0 forks, 2 commits**, and the title mentions 5080/5090 but the page only documents a 5070 Ti test — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)

**MrForExample/ComfyUI-3D-Pack (Comfy3D)**
- **Not archived**, public, 281 commits; the most recent *dated* item on the README is "Last update: 5/June/2025" for example workflows — [github.com/MrForExample/ComfyUI-3D-Pack](https://github.com/MrForExample/ComfyUI-3D-Pack)
- Documented pre-builds target **Windows 10/11, Python 3.12, CUDA 12.4, torch 2.5.1+cu124**; `install.py` auto-downloads them when they match your env, otherwise an automatic build script runs. Docker instructions exist separately. VS Build Tools still needed for the InstantNGP and marching-cubes nodes — [same](https://github.com/MrForExample/ComfyUI-3D-Pack)
- A third-party portable build exists: **Comfy3D-WinPortable** — [same](https://github.com/MrForExample/ComfyUI-3D-Pack)
- Model coverage is by far the widest of any pack: TRELLIS, Hunyuan3D (V1, V2 variants, 2.1), PartCrafter, MV-Adapter, Stable3DGen, TripoSG, StableFast3D, CharacterGen, Unique3D, Era3D, InstantMesh, Zero123++, CRM, TripoSR, Wonder3D, LGM, Triplane Gaussian Transformers — [same](https://github.com/MrForExample/ComfyUI-3D-Pack)
- The README says **nothing** about Blackwell/sm_120 or torch 2.7+ — [same](https://github.com/MrForExample/ComfyUI-3D-Pack)
- Latest GitHub release is **v0.1.6, 2025-08-07** (SourceForge mirror confirms 2025-08-07; the mirror's own "Last Update: 2026-03-11" is a mirror refresh, not a release) — [github.com/MrForExample/ComfyUI-3D-Pack/releases](https://github.com/MrForExample/ComfyUI-3D-Pack/releases); [SourceForge mirror](https://sourceforge.net/projects/comfyui-3d-pack.mirror/files/v0.1.6/)
- Issues were still being filed in 2026 (#567 opened 2026-04-07, #561 opened 2026-02-04), which shows continued use but not maintainer activity — [github.com/MrForExample/ComfyUI-3D-Pack/issues](https://github.com/MrForExample/ComfyUI-3D-Pack/issues)

**TRELLIS / TRELLIS.2 custom node packs**
- Pre-native popular packs: **ComfyUI-TRELLIS2** (Andrea Pozzetti) and **ComfyUI-Trellis2** (VisualBruno), together over a thousand stars; installable via ComfyUI-Manager, workflow = mesh gen → texture gen → GLB save — [nextdiffusion.ai TRELLIS.2 tutorial](https://www.nextdiffusion.ai/tutorials/generate-high-quality-3d-assets-trellis2-comfyui); [earngenix guide](https://www.earngenix.com/workflows/trellis2-image-to-3d-comfyui)
- Still-useful niche packs after the native release: **Aero-Ex/ComfyUI-Trellis2-TiledDecode** adds VRAM-bounded tiling to the *native* decode nodes, aimed at GPUs that OOM on large shapes — [github.com/Aero-Ex/ComfyUI-Trellis2-TiledDecode](https://github.com/Aero-Ex/ComfyUI-Trellis2-TiledDecode); **starsFriday/ComfyUI-SimpleTrellis2** offers a single-node image→GLB workflow — [comfy.icu listing](https://comfy.icu/extension/starsFriday__ComfyUI-SimpleTrellis2); **steelxt/comfyui-trellis2-gguf-rocm** is a GGUF + ROCm variant (irrelevant for NVIDIA but shows GGUF quant nodes exist) — [github.com/steelxt/comfyui-trellis2-gguf-rocm](https://github.com/steelxt/comfyui-trellis2-gguf-rocm)
- Hunyuan3D 2.1 custom-node alternative to kijai's: **visualbruno/ComfyUI-Hunyuan3d-2-1** (wrapper for Hunyuan3D v2.1 with PBR materials) — [github.com/visualbruno/ComfyUI-Hunyuan3d-2-1](https://github.com/visualbruno/ComfyUI-Hunyuan3d-2-1)

**ComfyUI base install on Blackwell (prerequisite for all of the above)**
- ComfyUI's own Blackwell support thread (Comfy-Org/ComfyUI Discussion #6643, opened early 2025) says you need a PyTorch built against CUDA 12.8 — [github.com/Comfy-Org/ComfyUI/discussions/6643](https://github.com/Comfy-Org/ComfyUI/discussions/6643)
- A 2026 guide recommends PyTorch nightly with cu128 wheels, CUDA Toolkit 12.8, driver 570+ — [thetoolshub.net ComfyUI RTX 5090 setup 2026](https://thetoolshub.net/pages/blog/comfyui-rtx-5090-setup-2026)
- A Windows-focused Blackwell project argues for **cu130** instead, saying cu128 nightlies "technically work" but miss Blackwell-specific NVFP4 quantization optimizations, and warns that **xformers is incompatible with Blackwell nightly builds and "installing it silently destroys your environment"** — [github.com/hiroki-abe-58/ComfyUI-Win-Blackwell](https://github.com/hiroki-abe-58/ComfyUI-Win-Blackwell/blob/master/README.md)
- There is also a community one-click ComfyUI setup for RTX 5090 on Windows explicitly advertised as "No WSL2, No Docker" — [dev.to/genelab_999](https://dev.to/genelab_999/i-built-a-one-click-comfyui-setup-for-rtx-5090-on-windows-no-wsl2-no-docker-4n1i); [Medium writeup](https://medium.com/@genelab_999/every-comfyui-install-guide-failed-on-my-rtx-5090-so-i-built-my-own-and-open-sourced-it-00f8232072bc)

### Inferences
- The native-ComfyUI route is almost certainly the correct first attempt on a 5070 Ti: every documented Blackwell failure mode in the custom-node world (sm_120 kernel image errors, 0xc0000139 DLL mismatch, VS/CUDA compiler pairing) originates in the compiled `custom_rasterizer` / marching-cubes extensions, which the native path does not use.
- The `int8_convrot` naming on both native checkpoints implies int8-quantized weights, which is consistent with 16GB being comfortable rather than marginal — but this is inference from filenames, not a stated VRAM figure.
- The conflict about kijai's wheels is resolvable but unresolved: the Blackwell guide says the `+torch270.cuda128` and `+torch2100.cuda130` wheels are sm_90 builds, yet those wheels postdate the guide's own README-era description. Either the guide inspected them in April 2026 and they have since been rebuilt, or they genuinely still omit `12.0` from their arch list. **Practical approach: install the wheel matching your torch build first, run a texture node, and only compile if you get "no kernel image is available."**
- ComfyUI-3D-Pack should be treated as a fallback for exotic models (PartCrafter, TripoSG, MV-Adapter) rather than a primary install on Blackwell: a torch 2.5.1+cu124 pre-build target is pre-Blackwell, so you would land in the automatic-build path with no documented sm_120 story.
- Because ComfyUI is already downloaded but not installed, there is a real risk the downloaded build predates 0.34.0 and lacks the native 3D nodes. Updating (or re-downloading current/Nightly) should precede anything else.

### Gaps
- No stated VRAM requirement for native TRELLIS.2/Pixal3D in ComfyUI anywhere I could find — neither the blog post nor the docs page gives a number.
- Could not retrieve last-commit dates for kijai/ComfyUI-Hunyuan3DWrapper, MrForExample/ComfyUI-3D-Pack, or the Blackwell guide repo: GitHub's commit-date column did not render in fetched content. Commit counts and relative HF dates were available; absolute repo dates were not.
- Could not confirm whether ComfyUI's current Windows portable build ships a cu128/cu130 torch by default in Oct 2026, i.e. whether a 5070 Ti works with zero torch intervention.
- No direct confirmation of whether the native TRELLIS.2 nodes have been tested on 50-series cards; the blog post does not mention GPU architectures at all.
- The claim that native nodes fully replace the custom packs is contested: the earngenix guide still lists ComfyUI-TRELLIS2 + comfyui-geometrypack as required, and I could not establish whether that guide postdates 2026-08-31.

---

## DOCKER / WSL ROUTE: exact steps, published Dockerfiles/images for TRELLIS, TRELLIS.2, Hunyuan3D; image names and tags; CUDA base image for sm_120

### Takeaway
There is **no official Docker image** from Tencent or Microsoft for any of these models; everything on Docker Hub is community-maintained, mostly stale, and mostly built for pre-Blackwell CUDA. The one Blackwell-relevant data point is a community Dockerfile in a Hunyuan3D-2.1 GitHub issue based on `nvidia/cuda:12.8.0-devel-ubuntu22.04`, which is the right base family for sm_120. Given no Docker and no WSL currently installed, this route costs the most setup for the least evidence of working.

### Cited Findings
- **Hunyuan3D community images on Docker Hub**:
  - `maccam912/hunyuan3d` — **35.6 GB** image, last updated over a year ago, requires Docker Desktop 4.37.1+ — [hub.docker.com/r/maccam912/hunyuan3d](https://hub.docker.com/r/maccam912/hunyuan3d)
  - `thelocallab/hunyuan3d-2.1-comfyui` — ComfyUI-based, **updated ~25 days before 2026-10-28** (so roughly early Oct 2026), ~1.7K pulls, no overview text — [hub.docker.com/r/thelocallab/hunyuan3d-2.1-comfyui](https://hub.docker.com/r/thelocallab/hunyuan3d-2.1-comfyui)
  - `thelocallab/hunyuan3d-comfyui` — earlier variant of the same family — [hub.docker.com/r/thelocallab/hunyuan3d-comfyui](https://hub.docker.com/r/thelocallab/hunyuan3d-comfyui)
  - `nykk3/comfyui-hunyuan3d-2.1` — bundles ComfyUI + Hunyuan3D-V2.1 workflows, ComfyUI Manager, ComfyUI-Basic-Auth, ComfyUI-Hunyuan3d-2-1, and a Filebrowser — [hub.docker.com/r/nykk3/comfyui-hunyuan3d-2.1](https://hub.docker.com/r/nykk3/comfyui-hunyuan3d-2.1)
  - `albtaiuti/hunyuan3d-2-docker:v1.3` — RunPod-style Ubuntu image — [hub.docker.com layer page](https://hub.docker.com/layers/albtaiuti/hunyuan3d-2-docker/v1.3/images/sha256-f8e352ab4eeeed14a68c903c2e5b5d447af888732d0a109837a1a21642b323e8)
  - `loopinnetwork/hunyuan3d` and `harveyff/hunyuan3dv21` also exist on Docker Hub — [loopinnetwork](https://hub.docker.com/r/loopinnetwork/hunyuan3d); [harveyff tags](https://hub.docker.com/r/harveyff/hunyuan3dv21/tags)
- **Blackwell-specific Docker evidence**: issue **#122 "Docker 5090"** on `Tencent-Hunyuan/Hunyuan3D-2.1` shares a community Dockerfile based on **`nvidia/cuda:12.8.0-devel-ubuntu22.04`**, aimed at GeForce 50-series cards — [github.com/Tencent-Hunyuan/Hunyuan3D-2.1/issues/122](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/issues/122)
- A Japanese walkthrough builds a Hunyuan3D 2.1 environment from a bare **Ubuntu 24.04** base, with notes on PyTorch versions for RTX 50-series GPUs — [zenn.dev/edom18](https://zenn.dev/edom18/articles/make-docker-hunyuan3d?locale=en)
- **Unverified "official" claim**: hunyuan3dai.com's Docker guide lists `tencent/hunyuan3d-2` as an official image. I could not verify that repository exists — treat as unconfirmed — [hunyuan3dai.com Docker guide](https://hunyuan3dai.com/posts/hunyuan3d-docker-deployment/)
- **TRELLIS (v1) Docker options**:
  - `UNES97/trellis-3d-docker` — Dockerized Microsoft TRELLIS; Dockerfile base is **`nvidia/cuda:12.0.1-cudnn8-runtime-ubuntu22.04`**, exposes port 7860 for a Gradio app — [github.com/UNES97/TRELLIS-DOCKER](https://github.com/UNES97/TRELLIS-DOCKER); [Dockerfile](https://github.com/UNES97/TRELLIS-3D-DOCKER/blob/main/Dockerfile)
  - `SanBingYouYong/TRELLIS-API` — fork wrapping TRELLIS text-to-3D as a REST API; its Dockerfile "also upgrades the environment to latest torch and cuda"; includes a Docker Compose file — [github.com/SanBingYouYong/TRELLIS-API](https://github.com/SanBingYouYong/TRELLIS-API)
  - `samueltagliabracci/trellis3d-ubuntu22` — Docker Hub image with published Dockerfile, **last updated ~690 days before 2026-10-28** (so roughly Dec 2024); author notes a 30-minute build on an RTX 4090 and that the CUDA architecture must be set for your GPU — [hub.docker.com/r/samueltagliabracci/trellis3d-ubuntu22](https://hub.docker.com/r/samueltagliabracci/trellis3d-ubuntu22)
- **TRELLIS.2 containers**: I found **no** published Docker image or Dockerfile specifically for TRELLIS.2. The one WSL2-based packaging I found is a Pinokio launcher that creates its own isolated Ubuntu WSL2 distro with NVIDIA GPU passthrough: `hoodtronik/Pixal3D-Pinokio`, "runs the TRELLIS.2 Gradio demo inside an isolated Ubuntu WSL2 distro with NVIDIA GPU passthrough" — [github.com/hoodtronik/Pixal3D-Pinokio](https://github.com/hoodtronik/Pixal3D-Pinokio)
- ComfyUI-3D-Pack documents a Docker install path of its own (separate instructions in-repo) — [github.com/MrForExample/ComfyUI-3D-Pack](https://github.com/MrForExample/ComfyUI-3D-Pack)

### Inferences
- `nvidia/cuda:12.8.0-devel-ubuntu22.04` (or a 12.9/13.0 `-devel` tag) is the appropriate base for sm_120: you need `-devel` (not `-runtime`) because every one of these projects compiles CUDA extensions, and you need ≥12.8 because that is the first CUDA with sm_120 support. The 12.0.1-runtime base in UNES97's Dockerfile cannot produce sm_120 kernels without modification.
- The standard Windows prerequisite chain for this route is: install WSL2 (`wsl --install`), install Docker Desktop with the WSL2 backend, keep a Windows NVIDIA driver ≥570 (host driver provides GPU access; no CUDA toolkit inside WSL needed for the driver), then run containers with `--gpus all`. I did **not** find a 2026 source that walks this specifically for these 3D models, so treat the step list as inference from standard NVIDIA Container Toolkit practice rather than a quoted procedure. Note that on Docker Desktop + WSL2 the NVIDIA Container Toolkit is generally already wired in, which is a common point of confusion.
- Practical cost assessment: this route adds a WSL2 install, a Docker Desktop install, a 35 GB-class image pull, plus a WSL2 virtual disk that lives on C: by default — for images that are mostly stale and none of which target TRELLIS.2. It is the worst value of the five routes on this specific machine.

### Gaps
- No image tag anywhere with documented, tested Blackwell/sm_120 support. The closest is an unofficial Dockerfile posted in a GitHub issue; I did not read the Dockerfile body itself.
- Could not determine specific tags for `thelocallab/hunyuan3d-2.1-comfyui` or `nykk3/comfyui-hunyuan3d-2.1` (Docker Hub tag listings were not retrieved), nor their image sizes or bundled torch versions.
- No published image sizes for most Hunyuan3D images except maccam912's 35.6 GB.
- No source found that gives a start-to-finish Windows 11 → WSL2 → Docker Desktop → NVIDIA Container Toolkit → image-to-3D procedure dated 2026.

---

## NATIVE WINDOWS ROUTE: which projects genuinely run native on Windows without WSL

### Takeaway
Hunyuan3D 2.x genuinely runs native on Windows, and the only hard part is compiling two Python extensions (`custom_rasterizer` and `differentiable_renderer`) — both of which are documented, and both of which have a Blackwell-specific recipe (see the ComfyUI section). Hunyuan3D **3.0 appears to have no open weights at all** and is hosted-only, so there is no native-Windows story for it. TRELLIS.2 runs native on Windows through ComfyUI core with no compilation.

### Cited Findings
- A Windows/Linux install guide for Hunyuan 3D-2 states the one complication is "the need to compile two python packages from source (custom_rasterizer and differentiable_renderer)," and reports it working on NVIDIA GPUs on both platforms; the official Hunyuan3D 2.0 README uses the same two compile steps — [medium.com/@ttio2tech_28094](https://medium.com/@ttio2tech_28094/installing-hunyuan-3d-on-windows-or-linux-1821dc0251f6)
- A full Windows-specific step-by-step for the newer model exists: `ethanstoner/Hunyuan3D-2.1-Complete-Install-Guide`, "a comprehensive step-by-step installation guide for Hunyuan3D-2.1 with ComfyUI on Windows" — [github.com/ethanstoner/Hunyuan3D-2.1-Complete-Install-Guide](https://github.com/ethanstoner/Hunyuan3D-2.1-Complete-Install-Guide)
- **Hunyuan3D 3.0 open-weight status**: a third-party comparison article says Hunyuan3D **2.1 is the last release with open weights**, and that 2.5, PolyGen, 3.0 and 3.1 are hosted-only, adding that there is no 3.0 repository on Hugging Face — [triposr.org/blog/hunyuan3d-versions](https://triposr.org/blog/hunyuan3d-versions)
- Access routes the same article gives for 3.0: the Hunyuan 3D platform, the Tencent Cloud API, and ComfyUI partner nodes; a community ComfyUI node wraps the Tencent Cloud Global API v3 and **requires an API key and a paid service** — [triposr.org/blog/hunyuan3d-versions](https://triposr.org/blog/hunyuan3d-versions)
- Contradicting, older report: Notebookcheck's **September 2025** coverage said the Hunyuan 3D 3.0 platform is free to use and that an open-source release was planned — I found no later confirmation it happened — [notebookcheck.net](https://www.notebookcheck.net/Tencent-s-new-Hunyuan-3D-3-0-brings-realistic-AI-model-generation-to-developers-and-creators.1116964.0.html)
- Tencent Cloud's own techpedia page describes Hunyuan 3D 3.0's features (high-precision geometry, 8K textures) — [tencentcloud.com techpedia 148305](https://www.tencentcloud.com/techpedia/148305?lang=en)
- Hunyuan3D 2.1 open weights are at `tencent/Hunyuan3D-2.1` on Hugging Face under the **tencent-hunyuan-community license** — [huggingface.co/tencent/Hunyuan3D-2.1](https://huggingface.co/tencent/Hunyuan3D-2.1/tree/main)
- ComfyUI core native TRELLIS.2/Pixal3D requires no compilation at all, which makes it a native-Windows route by definition — [blog.comfy.org](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native)
- TRELLIS (v1) upstream Blackwell support came via a community fork: 6Morpheus6's TRELLIS.2 fork added "Blackwell GPU and Linux support" as patches against `microsoft/TRELLIS.2` main (PR #2 to `6Morpheus6/TRELLIS.2-Pinokio`), posted **2026-02-05** — [beta.pinokio.co post](https://beta.pinokio.co/posts/01kgqd5m31m38ja0n9bqmx7yw3)

### Inferences
- "Native Windows" for Hunyuan3D in practice means "native Windows inside ComfyUI": every current Windows guide I found routes through ComfyUI + a wrapper node rather than running Tencent's own Gradio app directly. If the goal is 3D printing (geometry matters, textures mostly don't), the geometry-only path skips `custom_rasterizer` entirely and therefore skips all the compilation pain — kijai's README explicitly says geometry works without the compiled extension.
- Hunyuan3D 3.0 should be treated as out of scope for local deployment until an official HF weights repo appears. The only source asserting this directly is a third-party blog, but it is consistent with the absence of any 3.0 install guide, Docker image, or Pinokio launcher in any of my searches.
- Because Blender 5.2 is already installed, a geometry-only local pipeline (ComfyUI native TRELLIS.2 → GLB → Blender → decimate/repair → STL/3MF) avoids the entire texture-compilation surface. That is the shortest credible path to a printable mesh.

### Gaps
- Did not read `ethanstoner/Hunyuan3D-2.1-Complete-Install-Guide` directly, so I cannot quote its steps or say whether it covers sm_120.
- Could not independently verify from Tencent's own GitHub/HF whether Hunyuan3D 3.0 weights exist; the negative claim rests on one third-party blog plus absence of evidence.
- No source found on whether Hunyuan3D 2.1's own standalone Gradio app (outside ComfyUI) installs cleanly on native Windows with Blackwell.

---

## ONE-CLICK / PACKAGED ROUTE: maintained installers and app bundles current in 2026

### Takeaway
Pinokio is the live one-click ecosystem for this, and it is TRELLIS.2-centric: there are at least three current community launchers (TRELLIS.2-Pinokio, UltraTex-Pinokio, Pixal3D-Pinokio), one of which is explicitly Windows+NVIDIA with Low/High VRAM modes sized exactly around 8GB vs 16GB+. Hunyuan3D support in packaged tools appears to be actively receding. Stability Matrix shows no evidence of 3D package support.

### Cited Findings
- **`Deathdadev/TRELLIS.2-Pinokio`** — one-click Pinokio installer for microsoft/TRELLIS.2, but the repo is labeled **"[ALPHA] Please do not use unless you are contributing"** — [github.com/Deathdadev/TRELLIS.2-Pinokio](https://github.com/Deathdadev/TRELLIS.2-Pinokio); listed on Pinokio at [beta.pinokio.co/apps/github-com-deathdadev-trellis-2-pinokio](https://beta.pinokio.co/apps/github-com-deathdadev-trellis-2-pinokio)
- A Pinokio post dated **2026-02-05** titled "TRELLIS.2 now works fully on Linux (and on RTX 5000 series GPUs!) + Major Fixes by Morpheus" says the 6Morpheus6 patches add "Blackwell GPU and Linux support." The post's own testing was on CachyOS (Linux) and it **does not mention Windows**; it does not state torch/CUDA versions, VRAM, or disk requirements — [beta.pinokio.co post](https://beta.pinokio.co/posts/01kgqd5m31m38ja0n9bqmx7yw3)
- **`hoodtronik/UltraTex-Pinokio`** — the most directly relevant packaged option for a 16GB Blackwell card. Details — [github.com/hoodtronik/UltraTex-Pinokio](https://github.com/hoodtronik/UltraTex-Pinokio):
  - Pipeline: image → 3D mesh with TRELLIS.2, then PBR textures with UltraTex (FLUX.2 Klein), behind a Gradio GUI on a private ComfyUI instance.
  - Installs a private ComfyUI plus UltraTex and GGUF node packs at pinned versions, plus PyTorch. Pinokio supplies Python, Git, conda and uv.
  - **Platform: Windows 10/11 + NVIDIA only.** WSL is not mentioned and not stated as required.
  - **Low VRAM mode (default): 8 GB** — UltraTex on GGUF Q4, TRELLIS.2 at int8. **High VRAM mode: 16 GB+** — UltraTex FLUX.2 Klein fp8 with Standard (6 views) or Advanced (10 views), TRELLIS.2 at bf16; High mode **requires a Hugging Face login** for a gated model.
  - **Disk: ~15 GB for the app, plus 20 GB (Low) to 33 GB (High) for models.**
  - **Driver 580+ gets the CUDA 13 build of PyTorch; older drivers get CUDA 12.8.**
  - Install: Pinokio → Discover → Download from URL → paste the repo URL → Download → Install (**~10–20 minutes**; log should end with "Triton sparse attention: OK") → Start → "Open Trellis2 + UltraTex".
  - Repo shows 20 commits on main; last-commit date not visible.
  - Models are **not** downloaded at install time; they download on first run of each step.
- **`hoodtronik/Pixal3D-Pinokio`** — one-click launcher for TencentARC Pixal3D that "runs the TRELLIS.2 Gradio demo inside an isolated Ubuntu WSL2 distro with NVIDIA GPU passthrough"; tied to SIGGRAPH 2026 — [github.com/hoodtronik/Pixal3D-Pinokio](https://github.com/hoodtronik/Pixal3D-Pinokio)
- **`CakarK/localassetstudio` v0.3.0, dated 2026-10-22** — "TRELLIS and one-click setup"; this release made **TRELLIS.2 the sole 3D backend and removed Hunyuan/DINOv2 model downloads** — [github.com/CakarK/localassetstudio/releases/tag/v0.3.0](https://github.com/CakarK/localassetstudio/releases/tag/v0.3.0)
- **Hunyuan3D on Pinokio**: only older guides. One Mac-focused guide describes a Pinokio flow that pulls **50 GB+** of weights and launches the Gradio UI; another says Hunyuan3D appears in Pinokio's Discover list in a standard version and a "Low VRAM" version. I found **no official 2026 Hunyuan3D Pinokio listing** — [codersera.com Hunyuan3D-2 guide](https://codersera.com/blog/how-to-install-and-run-hunyuan3d-2-on-macos-a-step-by-step-guide/)
- **Comfy3D-WinPortable** (third-party portable build of ComfyUI-3D-Pack) is the closest thing to a prebuilt, no-compile distribution for the wide-model 3D pack — [github.com/MrForExample/ComfyUI-3D-Pack](https://github.com/MrForExample/ComfyUI-3D-Pack)
- **ComfyUI-Windows-Portable (YanWenKun)** is an all-in-one Windows pack in the same family — [hysenlabs.com project page](https://hysenlabs.com/projects/yanwenkun-comfyui-windows-portable)
- **Stability Matrix**: described as a multi-platform package manager for Stable Diffusion; its package list (SD-webui, Fooocus, ComfyUI, StableSwarmUI and others) is image-focused, and the visible changelog covers ComfyUI/A1111/Forge image features with **no 3D items** — [alternativeto.net Stability Matrix](https://alternativeto.net/software/stability-matrix/about); [LykosAI/StabilityMatrix CHANGELOG](https://github.com/LykosAI/StabilityMatrix/blob/main/CHANGELOG.md)
- Stability AI's own 3D models (Stable Fast 3D — "high-quality 3D assets from a single image in just 0.5 seconds", Stable Point Aware 3D) are reachable as ComfyUI custom nodes combined with Preview3DModel / Save3DModel, i.e. an add-on to ComfyUI rather than a Stability Matrix package — [stability.ai/stable-3d](https://stability.ai/stable-3d); [comfydeploy node browser](https://comfydeploy.com/comfy-node/aicuai/aicu-comfyui-stability-ai-api)

### Inferences
- UltraTex-Pinokio is the best-matched packaged option on paper for this exact machine: a 5070 Ti 16GB sits precisely at the High VRAM threshold, and the "driver 580+ → CUDA 13 torch, else CUDA 12.8" logic means the launcher is Blackwell-aware by construction. The tradeoff is ~35–48 GB of disk and a dependency on an unaffiliated 20-commit repo.
- Stability Matrix is a dead end for 3D as a packaged route, but it would still be a legitimate way to *manage* a ComfyUI install into which 3D nodes are added — that is inference, not something a source states.
- The packaged-tool ecosystem's visible drift from Hunyuan3D toward TRELLIS.2 (localassetstudio dropping Hunyuan on 2026-10-22; three TRELLIS.2 launchers vs zero current Hunyuan3D ones) corroborates the ComfyUI-core signal: TRELLIS.2 is where the no-compile tooling is consolidating.
- Flagging an unresolved risk: Pinokio apps install their own private Python/conda environments. Running Pinokio's TRELLIS.2 alongside a separate ComfyUI install means paying for the weights twice unless directories are shared manually.

### Gaps
- Found no evidence of a maintained Stable Diffusion WebUI Forge extension for image-to-3D in 2026; I did not search Forge extensions specifically.
- No last-commit dates obtainable for any Pinokio launcher repo.
- No standalone desktop GUI app (non-Pinokio, non-ComfyUI) for local open-weight image-to-3D surfaced in these searches; localassetstudio is the nearest and I did not examine it beyond its release notes.
- Could not confirm whether UltraTex-Pinokio needs WSL (the README does not say either way).

---

## FREE HOSTED ROUTE: test quality before installing

### Takeaway
Both leading models have free, official Hugging Face Spaces running on ZeroGPU — `microsoft/TRELLIS.2` and `tencent/Hunyuan3D-2.1` — plus many community duplicates as fallbacks. GLB download is reported for TRELLIS.2 Spaces. Concrete free-tier queue/quota numbers were not documented in anything I found; ZeroGPU is shared and time-limited in general, which is why PRO is advertised on the Space page.

### Cited Findings
- **`microsoft/TRELLIS.2`** exists and was running at time of check (2026-10-28), showing a **"Running on Zero"** badge (ZeroGPU hardware). The page content did not mention login requirements or state queue/quota limits — it only links to "Get PRO" — [huggingface.co/spaces/microsoft/TRELLIS.2](https://huggingface.co/spaces/microsoft/TRELLIS.2)
- A guide points to that Space and says the demo is "completely free with no registration required," with steps: upload an image, click Generate, download your 3D model as GLB — [trellis2.app](https://trellis2.app/blog/how-to-use-trellis-2-online-free)
- **Community TRELLIS.2 Spaces** (fallbacks when the official one is busy), several describing upload → preview → GLB download:
  - [shinkalusion/trellis2-image-to-3d](https://huggingface.co/spaces/shinkalusion/trellis2-image-to-3d)
  - [Bonebit/TRELLIS.2](https://huggingface.co/spaces/Bonebit/TRELLIS.2)
  - [M1ch3al/trellis2-studio](https://huggingface.co/spaces/M1ch3al/trellis2-studio)
  - [simonpick/TRELLIS_2_4K](https://huggingface.co/spaces/simonpick/TRELLIS_2_4K) — duplicated from microsoft/TRELLIS.2
  - [SIGMitch/3D](https://huggingface.co/spaces/SIGMitch/3D) — duplicated from microsoft/TRELLIS.2
  - [Gemini899/TRELLIS.2](https://huggingface.co/spaces/Gemini899/TRELLIS.2) — **showed a "Configuration error"** in results
- **`tencent/Hunyuan3D-2.1`** is the official Hunyuan3D demo Space and also shows **"Running on Zero"** (ZeroGPU) — [huggingface.co/spaces/tencent/Hunyuan3D-2.1](https://huggingface.co/spaces/tencent/Hunyuan3D-2.1/tree/main)
- Community duplicates of the Hunyuan3D Space include [dylanebert/Hunyuan3D-2.1](https://huggingface.co/spaces/dylanebert/Hunyuan3D-2.1/tree/main/hy3dshape/demos), [cpuai/Hunyuan3D-2.1](https://huggingface.co/spaces/cpuai/Hunyuan3D-2.1/tree/main/hy3dshape/demos) and [Gemini899/Hunyuan3D-2.1](https://huggingface.co/spaces/Gemini899/Hunyuan3D-2.1/tree/main/hy3dshape/demos); some showed build or runtime errors
- TRELLIS.2 is described as a 4-billion-parameter open-source model released **December 2025** — [pixal-3d.com TRELLIS.2 page](https://pixal-3d.com/models/trellis-2)
- Hunyuan3D 3.0 is accessible free/hosted via the Hunyuan 3D platform and Tencent Cloud API, but the ComfyUI partner node path requires an API key and a paid service — [triposr.org/blog/hunyuan3d-versions](https://triposr.org/blog/hunyuan3d-versions); earlier Notebookcheck coverage called the platform free to use — [notebookcheck.net](https://www.notebookcheck.net/Tencent-s-new-Hunyuan-3D-3-0-brings-realistic-AI-model-generation-to-developers-and-creators.1116964.0.html)
- **Source caution**: trellis-2.org is a third-party aggregator whose pages show inconsistent details (a "December 2024" update date, a Python API referencing a different model name) — treat its claims as unreliable — [trellis-2.org](https://trellis-2.org/)

### Inferences
- The right sequencing for this user is to spend an hour on `microsoft/TRELLIS.2` and `tencent/Hunyuan3D-2.1` with their actual reference images, download the GLBs, and open them in Blender 5.2 to judge printability (watertightness, thin features, poly budget) before committing 20–50 GB and a CUDA toolchain. This is strongly implied by the ComfyUI blog's own admission that open-weight texture quality is imperfect and that closed generators are better.
- ZeroGPU Spaces in general enforce per-user GPU-seconds quotas that reset on a rolling window, and are typically more generous for logged-in and PRO accounts — but I could not find this stated on either Space page, so treat quota specifics as unverified.
- "No registration required" for the official Space (per trellis2.app) conflicts in spirit with how ZeroGPU usually gates anonymous users; the Space page itself was silent. Expect to need an HF login in practice.

### Gaps
- No documented queue times, GPU-second quotas, or free-tier limits for either official Space — neither page stated them and I did not find a source that did.
- Could not confirm from the `microsoft/TRELLIS.2` page itself that GLB download is offered (the page content did not mention it); that claim rests on secondary guides and community Space descriptions.
- Did not verify whether the official Spaces expose Pixal3D as well as TRELLIS.2.
- No free API tier (as opposed to a Space UI) identified for either model.

---

## DISK SPACE AND DOWNLOAD SIZES BY ROUTE

### Takeaway
The native-ComfyUI route is the smallest at roughly 19 GB of weights for the full TRELLIS.2 repo (and less if you pull only the six files the tutorial lists), plus ComfyUI itself. The Pinokio UltraTex route is 35–48 GB. The Docker route is the largest and worst-characterized, with the one sized Hunyuan3D image at 35.6 GB before you add a WSL2 virtual disk.

### Cited Findings
- `Comfy-Org/TRELLIS.2` HF repo **totals 18.8 GB** on `main` (root-level figure shown by HF; per-folder sizes not displayed). Folder commit recency: `clip_vision/` ~5 months ago, `diffusion_models/` ~2 months ago, `vae/` ~4 months ago, README ~1 month ago (as of 2026-10-28) — [huggingface.co/Comfy-Org/TRELLIS.2](https://huggingface.co/Comfy-Org/TRELLIS.2/tree/main)
- UltraTex-Pinokio: **~15 GB app + 20 GB (Low VRAM) to 33 GB (High VRAM) models** = ~35–48 GB total — [github.com/hoodtronik/UltraTex-Pinokio](https://github.com/hoodtronik/UltraTex-Pinokio)
- `maccam912/hunyuan3d` Docker image: **35.6 GB** — [hub.docker.com/r/maccam912/hunyuan3d](https://hub.docker.com/r/maccam912/hunyuan3d)
- A Hunyuan3D-2 Pinokio flow is described as pulling **50 GB+** of weights — [codersera.com](https://codersera.com/blog/how-to-install-and-run-hunyuan3d-2-on-macos-a-step-by-step-guide/)
- The Hunyuan3D ComfyUI route needs, beyond the Hunyuan weights themselves, **an SDXL checkpoint and ControlNet Union SDXL** for the texture pipeline — [webportalim Blackwell guide](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)
- CUDA Toolkit 12.8 (needed only for the compile routes) is an NVIDIA local-exe installer; the guide notes other CUDA versions can coexist — [same](https://github.com/webportalim/ComfyUI-Hunyuan3DWrapper-RTX-50xx-Blackwell-Installation-Guide)

### Inferences
- The native route's *actual* download is smaller than 18.8 GB: the tutorial names six specific files across three Comfy-Org repos, and `Comfy-Org/TRELLIS.2`'s 18.8 GB total includes variants (e.g. both `dino_v3_vit_l` and the int8/bf16 alternatives) you don't all need. A realistic figure is probably in the 8–14 GB range, but no source gives per-file sizes, so this is an estimate, not a quote.
- Rough disk budget to plan against (inferred by combining the figures above, not quoted from any single source):
  - ComfyUI native TRELLIS.2/Pixal3D: ComfyUI ~5–10 GB + weights ~10–19 GB ≈ **15–30 GB**, no CUDA toolkit, no VS Build Tools.
  - ComfyUI + Hunyuan3DWrapper with textures on Blackwell: add Hunyuan weights + SDXL + ControlNet, plus **CUDA Toolkit 12.8 (~3–5 GB) and VS 2022 Build Tools (~5–10 GB)** ≈ **40–60 GB**.
  - Pinokio UltraTex: **35–48 GB** (quoted).
  - Docker/WSL2: WSL2 distro + Docker Desktop + a 35 GB-class image, with the WSL2 VHDX defaulting to C: ≈ **50 GB+**.
- The compile routes carry a hidden cost the weight figures hide: VS 2022 Build Tools with the C++ workload plus the CUDA 12.8 toolkit is a double-digit-GB install that the native route avoids entirely.

### Gaps
- No per-file sizes published for any of the six Comfy-Org model files the tutorial requires.
- No size figures for `Comfy-Org/Pixal3D`, `Comfy-Org/BiRefNet` or `Comfy-Org/MoGe` repos.
- No image sizes for the ComfyUI-based Hunyuan3D Docker images (`thelocallab/*`, `nykk3/*`).
- No stated size for a ComfyUI base install in 2026, nor for the CUDA 12.8 toolkit / VS 2022 Build Tools installs — those figures above are estimates.

---

## RANKED MENU (synthesis, for the report writer)

1. **ComfyUI core native TRELLIS.2 + Pixal3D** — highest likelihood of working without a fight. Dated 2026-08-31, requires ComfyUI ≥0.34.0, explicitly no compiled CUDA extensions and no torch downgrade, ~19 GB of weights or less, workflow template shipped. The only Blackwell exposure left is getting ComfyUI's own torch on cu128/cu130, which is a solved and widely documented problem. Caveat: no stated VRAM number and no explicit 50-series testing claim.
2. **Free hosted Spaces first** — `microsoft/TRELLIS.2` and `tencent/Hunyuan3D-2.1`, both on ZeroGPU, GLB download reported. Zero install, should precede route 1 as a quality gate. Caveat: no documented quotas.
3. **Pinokio UltraTex-Pinokio** — one-click, Windows+NVIDIA, Blackwell-aware driver/CUDA logic, Low/High VRAM modes bracketing 16 GB exactly, 10–20 minute install, 35–48 GB disk. Caveat: 20-commit unaffiliated repo, HF login needed for High mode.
4. **ComfyUI + kijai/ComfyUI-Hunyuan3DWrapper (geometry-only)** — skips `custom_rasterizer` entirely, which skips every documented Blackwell failure. Good if Hunyuan3D geometry beats TRELLIS.2 on the user's subjects.
5. **ComfyUI + kijai/ComfyUI-Hunyuan3DWrapper with textures on sm_120** — fully documented recipe exists and was tested on this exact GPU in April 2026, but needs CUDA 12.8 + VS 2022 Build Tools, a `setup.py` patch, `TORCH_CUDA_ARCH_LIST=12.0`, and a from-source compile. Textures are largely irrelevant for 3D printing anyway.
6. **ComfyUI-3D-Pack / Comfy3D** — widest model zoo, but documented build target is torch 2.5.1+cu124 with no Blackwell story and no release since 2025-08-07. Fallback only, for exotic models.
7. **Docker + WSL2** — worst value here. No official images, nothing targeting TRELLIS.2, community images stale, requires installing both WSL2 and Docker Desktop on a machine that has neither, 50 GB+. The only Blackwell-correct base to build from is `nvidia/cuda:12.8.0-devel-ubuntu22.04` or newer.

Out of scope: **Hunyuan3D 3.0** — hosted/API only, no open weights found, no local path.
