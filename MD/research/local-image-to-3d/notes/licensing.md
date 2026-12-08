# Licensing of open-weight image-to-3D models (as of late October 2026)

Scope: code license vs weights license, commercial-use rights, territory limits, output
ownership, attribution duties, infecting dependency licenses, and the separate (non-licensing)
IP question of using photos of copyrighted sculptures as input.

**Not legal advice.** Everything below is a reading of license text as published on the dates
noted. Where text is ambiguous or unverifiable it is marked as such rather than resolved.

---

## Key Question 1: For each model family, what is the CODE license and what is the WEIGHTS license?

### Takeaway
Two distinct camps. The MIT/Apache camp (TRELLIS, TRELLIS.2, TripoSR, TripoSG, InstantMesh,
Direct3D-S2, CraftsMan3D, PartCrafter, Pixal3D) applies one permissive license to both code and
weights with no commercial restriction and no territory limit. The bespoke-license camp
(every Tencent Hunyuan3D release, and Stability's SF3D) uses a single custom "community"
license covering code *and* weights together, with user/revenue thresholds, and — for Tencent —
a territory carve-out excluding the EU, UK and South Korea. In both camps the *outputs*
(the generated mesh) are explicitly disclaimed by the licensor.

### Cited Findings — comparison table

| Model | Code license | Weights license | Commercial use | Territory limit | Output ownership |
|---|---|---|---|---|---|
| Microsoft TRELLIS | MIT, "Copyright (c) Microsoft Corporation" — [LICENSE](https://raw.githubusercontent.com/microsoft/TRELLIS/main/LICENSE) | HF card metadata: "License: mit" — [HF card](https://huggingface.co/microsoft/TRELLIS-image-large) | Yes, unrestricted | None | Not claimed (MIT is silent on outputs) |
| Microsoft TRELLIS.2 (4B) | MIT, "Copyright (c) Microsoft Corporation" — [LICENSE](https://raw.githubusercontent.com/microsoft/TRELLIS.2/main/LICENSE); README: "This model and code are released under the MIT License." and "Please note that certain dependencies operate under separate license terms:" — [repo](https://github.com/microsoft/TRELLIS.2) | HF card metadata "License: mit"; body: "This model is released under the MIT License." — [HF card](https://huggingface.co/microsoft/TRELLIS.2-4B) | Yes, unrestricted (but see nvdiffrast/nvdiffrec, Q5) | None | Not claimed |
| Tencent Hunyuan3D 2.0 | "TENCENT HUNYUAN 3D 2.0 COMMUNITY LICENSE AGREEMENT", "Release Date: January 21, 2025" — covers code and weights as "Materials" — [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE) | Same agreement (HF repo carries the same LICENSE + NOTICE) — [HF LICENSE](https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE) | Yes, below 1M MAU; above that "you must request a license from Tencent" | **Yes** — excludes EU, UK, South Korea | §6(d) "Tencent claims no rights in Outputs You generate." |
| Tencent Hunyuan3D 2.1 | "TENCENT HUNYUAN 3D 2.1 COMMUNITY LICENSE AGREEMENT", "Release Date: June 13, 2025" — [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2.1/main/LICENSE) | HF card metadata: "License: tencent-hunyuan-community" — [HF card](https://huggingface.co/tencent/Hunyuan3D-2.1) | Yes, below 1M MAU | **Yes** — excludes EU, UK, South Korea | §6(d) "Tencent claims no rights in Outputs You generate." |
| Tencent Hunyuan3D 2.5 | No open-weight release confirmed; secondary reporting describes it as a ~10B model offered mainly via API — [CGWorld](https://cgworld.jp/flashnews/01-202506-Hunyuan3D21.html); Tencent's own open-sourcing statement at 2.5 launch lists only 1.0/2.0-family weights — [AIBase](https://www.aibase.com/news/17448) | Not found | Unverified | Unverified | Unverified |
| Tencent Hunyuan3D 3.0 | No open-weight release confirmed. Announced Sept 16 2025 at Tencent's Global Digital Ecosystem Summit — [howaiworks.ai](https://howaiworks.ai/blog/tencent-hunyuan-3d-3-0-announcement). No `Hunyuan3D-3.0` repo appears in the Tencent-Hunyuan GitHub org 3D listing — [org repos](https://github.com/orgs/Tencent-Hunyuan/repositories?q=3D&type=all). `huggingface.co/tencent/Hunyuan3D-3.0` returns 401/not public. One guide states "the last open weights at version 2.1 from June 2025, with the 3.x family hosted-only" — [cinevva guide](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026) | Not found | Unverified | Unverified | Unverified |
| Tencent Hunyuan3D-Omni | "TENCENT HUNYUAN 3D Omni COMMUNITY LICENSE AGREEMENT", "Release Date: September 26, 2025" — [License.txt](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-Omni/main/License.txt) | Same agreement | Yes, below 1M MAU | **Yes** — §1(l) "the worldwide territory, excluding the territory of the European Union, United Kingdom and South Korea" | §6(d) "Tencent claims no rights in Outputs You generate." |
| Tencent Hunyuan3D-Part | "TENCENT HUNYUAN 3D-PART COMMUNITY LICENSE AGREEMENT", "Release Date: September 23, 2025" — [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-Part/main/LICENSE) | Same agreement; weights at `huggingface.co/tencent/Hunyuan3D-Part` — [repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part) | Yes, below 1M MAU | **Yes** — excludes EU, UK, South Korea | §6(d) "Tencent claims no rights in Outputs You generate." |
| TripoSR | MIT, "Copyright (c) 2024 Tripo AI & Stability AI" — [LICENSE](https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/LICENSE) | Same MIT (no separate weights license found in repo) | Yes, unrestricted | None | Not claimed |
| TripoSG | MIT, "Copyright 2025 VAST-AI-Research and contributors"; license text "does not mention model weights" — [LICENSE](https://raw.githubusercontent.com/VAST-AI-Research/TripoSG/main/LICENSE) | Not separately stated — treat as the repo MIT, but see Gaps | Yes, unrestricted | None | Not claimed |
| Stability AI Stable Fast 3D (SF3D) | "STABILITY AI COMMUNITY LICENSE AGREEMENT", "Last Updated: July 5, 2024" — [LICENSE.md](https://raw.githubusercontent.com/Stability-AI/stable-fast-3d/main/LICENSE.md) | Same agreement. HF API: license field `"other"`, `license_name: "stabilityai-ai-community"`, `gated: "auto"` — [HF API](https://huggingface.co/api/models/stabilityai/stable-fast-3d). README: "Our model is gated at [Hugging Face]" — [repo](https://github.com/Stability-AI/stable-fast-3d) | Free for research, non-commercial, **and commercial** use only while you/your affiliates earn <USD $1M annual revenue; licenses "terminate" above it | None | §IV(c)(iii) "You own any outputs generated from the Models or Derivative Works" — qualified "to the extent permitted by applicable law" |
| InstantMesh | Apache License 2.0 — [LICENSE](https://raw.githubusercontent.com/TencentARC/InstantMesh/main/LICENSE) | HF card metadata: "License: apache-2.0" — [HF card](https://huggingface.co/TencentARC/InstantMesh) | Yes, unrestricted | None | Not claimed |
| Step1X-3D | Apache License 2.0 at repo root — [LICENSE](https://raw.githubusercontent.com/stepfun-ai/Step1X-3D/main/LICENSE) **but** the texture module carries a Tencent header: "Hunyuan 3D is licensed under the TENCENT HUNYUAN NON-COMMERCIAL LICENSE AGREEMENT" — [step1x3d_texture/differentiable_renderer/__init__.py](https://raw.githubusercontent.com/stepfun-ai/Step1X-3D/main/step1x3d_texture/differentiable_renderer/__init__.py) | HF card metadata: "License: apache-2.0"; card names no license in body text — [HF card](https://huggingface.co/stepfun-ai/Step1X-3D) | **Ambiguous** — see Q5 | Repo-level: none. Tencent-derived files may carry Tencent terms | Not claimed at repo level |
| Direct3D-S2 | README: "Direct3D-S2 is released under the MIT License."; GitHub sidebar shows "MIT license" — [repo](https://github.com/DreamTechAI/Direct3D-S2) | "The page doesn't mention a separate license for the model weights"; weights at `wushuang98/Direct3D-S2` — same source | Yes, unrestricted | None | Not claimed |
| CraftsMan3D | README License section: "CraftsMan3D is under MIT License." — [repo](https://github.com/wyysf-98/CraftsMan) | "The page gives no separate license for the weights" — same source | Yes, unrestricted (per README) | None | Not claimed |
| PartCrafter | MIT, "copyright 2025 Yuchen Lin"; "The license has no non-commercial restriction." — [LICENSE](https://raw.githubusercontent.com/wgsxm/PartCrafter/main/LICENSE) | Not separately stated in the LICENSE file | Yes, unrestricted | None | Not claimed |
| Pixal3D (2026 newcomer) | README: "This project is released under the MIT License." plus "The third-party components included in this project remain licensed under their respective original terms" (see NOTICE). Sidebar: "MIT license". News entry: "May 2026: Release inference code and online demo" — [repo](https://github.com/TencentARC/Pixal3D) | Not stated on the repo page; weights at `huggingface.co/TencentARC/Pixal3D` — same source | Yes per README, subject to third-party NOTICE | None stated | Not claimed |
| Hi3D v1.0 (2026, refinement not generation) | Repo `hi3d-official/Hi3Dv1.0`, release note "Release Hi3D v1.0 inference code and documentation", dated Oct 23 2026; it is a mesh-refinement stage (image + coarse mesh → higher-res mesh), not a generator — [orcarouter](https://www.orcarouter.ai/blog/hi3d-v1-0-open-source-what-shipped) | Not found | Unverified | Unverified | Unverified |

### Inferences
- "Code license vs weights license differ" is largely a non-issue in this field as of late Oct
  2026: the bespoke licenses (Tencent, Stability) define "Materials" / "Models" to cover code
  *and* trained weights in one instrument, and the MIT/Apache repos apply the same tag on HF.
  The real split is repo-root license vs *vendored third-party file* headers (Step1X-3D) and
  repo license vs *runtime dependency* license (nvdiffrast).
- Microsoft's TRELLIS and TRELLIS.2 are the cleanest licensing position of the whole set: MIT
  on code and weights, no thresholds, no territory, no attribution beyond keeping the MIT
  notice — with the nvdiffrast/nvdiffrec caveat applying only if those renderers are used.

### Gaps
- TripoSG, PartCrafter, Direct3D-S2, CraftsMan3D and Pixal3D: none of the fetched LICENSE files
  or README license sections explicitly say the license *extends to the weights*. Several repo
  READMEs say "model and code" (TRELLIS.2) or "this project" (Pixal3D), which is weaker. Their HF
  model cards were not individually confirmed for all five. This is a real, unresolved ambiguity:
  a permissive code license does not automatically license separately-distributed weights.
- Hunyuan3D 2.5 and 3.0: I could **not** confirm an open-weight release or any license text for
  either. `huggingface.co/tencent/Hunyuan3D-3.0` and `.../Hunyuan3D-2.5` returned 401. The
  Tencent-Hunyuan GitHub org 3D repo listing shows no 2.5 or 3.0 repository. Secondary sources
  say both are API/hosted-only. Treat "the 2.5 / 3.0 license says X" as unanswerable until
  Tencent publishes weights; do **not** assume 2.0/2.1 terms carry over.
- Two newer Tencent 3D repos appear in the org listing with **no license label shown**:
  `Hunyuan3D-WorldClaw` (updated Aug 13 2026) and `Hunyuan3D-Buffalo1.0` (updated Aug 10 2026) —
  [org repos](https://github.com/orgs/Tencent-Hunyuan/repositories?q=3D&type=all). Their license
  terms were not retrieved.
- Pixal3D's claimed SIGGRAPH 2026 acceptance and August 2026 date come from a promotional page
  ([promptzone](https://www.promptzone.com/staluxy/pixal3d-pixel-aligned-image-to-3d-generation-open-source-3294.md));
  the repo itself dates the inference-code release to May 2026. Dates conflict.

---

## Key Question 2: Who owns the output mesh? Can prints be sold? Can the STL be sold/redistributed?

### Takeaway
Every license examined that addresses outputs disclaims the licensor's rights in them: Tencent
"claims no rights in Outputs You generate" and Stability says "You own any outputs." So no
examined license blocks selling physical prints or the mesh file. But licensor disclaimer is not
the same as the user *owning* a copyright — under US Copyright Office guidance and Thaler, a
purely AI-generated mesh likely has no copyright for anyone.

### Cited Findings
- Tencent Hunyuan3D 2.0 §6(d): "Tencent claims no rights in Outputs You generate." The user and
  their users "are solely responsible for outputs and their subsequent uses" —
  [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE). The same
  clause and wording appears at §6(d) in the 2.1, Omni and 3D-Part agreements.
- Tencent §1(g): "outputs by themselves are not considered Model Derivatives" — so generating a
  mesh does not make the mesh a licensed artifact subject to the agreement's distribution terms —
  [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE).
- Tencent §6(a): "You will own any derivative works and modifications of the Materials and any
  Model Derivatives that are made by or for You", subject to Tencent's own ownership and your
  compliance — [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE).
- Stability AI Community License §IV(c)(iii): "You own any outputs generated from the Models or
  Derivative Works", qualified "to the extent permitted by applicable law" —
  [LICENSE.md](https://raw.githubusercontent.com/Stability-AI/stable-fast-3d/main/LICENSE.md),
  [stability.ai](https://stability.ai/community-license-agreement). §IV(c) also: "As between You
  and Stability AI, You are the owner of Derivative Works You create."
- MIT and Apache-2.0 say nothing about model outputs at all (they are software licenses), so for
  TRELLIS, TRELLIS.2, TripoSR, TripoSG, InstantMesh, Direct3D-S2, CraftsMan3D, PartCrafter,
  Pixal3D there is no output clause to comply with — confirmed from the fetched license texts
  above.
- US Copyright Office, *Copyright and Artificial Intelligence, Part 2: Copyrightability*,
  published **January 29, 2025** — [copyright.gov/ai](https://www.copyright.gov/ai/). Its
  conclusions: protection is available where "a human-authored work is perceptible in an AI
  output" or where a human makes "creative arrangements or modifications of the output"; it is
  "not the mere provision of prompts" that qualifies; extending protection to material whose
  "expressive elements are determined by a machine" would undermine copyright's constitutional
  goals; using AI as an assistive tool or including AI material in a larger human work does not
  bar copyrightability; and the "case has not been made" for changing existing law —
  [Copyright Office NewsNet 1060](https://www.copyright.gov/newsnet/2025/1060.html).
- *Thaler v. Perlmutter* (D.C. Cir., No. 23-5233), decided **March 18, 2025**, unanimous, Millett,
  J.: the Copyright Act of 1976 "requires works to be authored in the first instance by a human
  being"; a machine cannot be an author. Commentators stress the ruling is narrow and "does not
  impede the protection of works made with artificial intelligence", and did not decide how much
  human involvement AI-assisted works need —
  [Skadden](https://www.skadden.com/-/media/files/publications/2025/03/appellate_court_affirms_human_authorship_requirement_for_copyrighting_aigenerated_works.pdf),
  [Loeb](https://www.loeb.com/en/insights/publications/2025/03/thaler-v-perlmutter),
  [Wolters Kluwer](https://legalblogs.wolterskluwer.com/copyright-blog/thaler-v-perlmutter-human-authors-at-the-center-of-copyright/).
  How much human input suffices for *prompted* AI output is reportedly reserved for another test
  case, *Allen v. Perlmutter* — [Dreyfus](https://www.dreyfus.fr/en/2025/04/09/thaler-v-perlmutter-affirmation-of-human-authorship-in-copyright-law/).
- Separate from model licenses, *hosted* generator terms often restrict reselling the file even
  when they allow commercial use: a vendor guide notes "a commercial license may not automatically
  permit selling the OBJ, FBX, GLB, or STL as a standalone downloadable asset" —
  [Tripo3D](https://www.tripo3d.ai/blog/explore/commercial-use-stl-files). These are marketing
  pages from tool vendors, not authority; they are relevant only as a reminder that SaaS terms
  differ from local open-weight licenses.

### Inferences
- For a US hobbyist running these models locally, no license examined prohibits (a) selling
  physical prints or (b) selling or redistributing the mesh/STL — subject to the general compliance
  conditions of the license being honored and to the input-image question in Q4.
- The practical asymmetry: you are free to sell, but you probably cannot *stop others* from
  copying a purely machine-generated mesh, because a mesh whose expressive elements were
  determined by the model likely has no copyright owner at all. Adding substantial human
  sculpting, repair, re-topology, supports, splitting, scaling and posing work is the documented
  route to a protectable contribution (protection would cover the human additions, not the AI
  base) — this follows directly from the Part 2 conclusions above.
- Running the model locally also means the hosted-service terms of Tripo/Meshy/etc. do not apply;
  only the weights license does. Mixing a hosted service into the pipeline reintroduces those terms.

### Gaps
- No case law was found applying copyright to an AI-generated 3D mesh or STL specifically. The
  authority is text-and-image-centric and is being read across by analogy.
- Whether a *print* of a non-copyrightable mesh gains any protection (e.g. as a useful article, or
  through the hobbyist's finishing work) was not researched.

---

## Key Question 3: Territory restrictions — do 2.1 / 2.5 / 3.0 mirror 2.0's EU/UK/South Korea exclusion, and does it matter for a US user?

### Takeaway
Every Tencent Hunyuan 3D community license whose text I could retrieve — 2.0, 2.1, 3D-Part and
3D Omni — carries the identical EU/UK/South Korea exclusion. It is a standing feature of the
license family, not a 2.0 quirk. For a US-resident, US-operating hobbyist it is facially
inapplicable, but it constrains distribution and any audience in those regions.

### Cited Findings
- 2.0 header: the agreement "DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH
  KOREA." §1(l) defines Territory as "the worldwide territory, excluding the territory of the
  European Union, United Kingdom and South Korea." §5(c) prohibits use outside the Territory, and
  any such use is unlicensed —
  [2.0 LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE).
- 2.1 preamble: it "DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA."
  §1(l) same Territory definition; §5(c) says use outside the Territory is "unlicensed and
  unauthorized under this Agreement" —
  [2.1 LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2.1/main/LICENSE).
- Hunyuan 3D Omni §1(l): "the worldwide territory, excluding the territory of the European Union,
  United Kingdom and South Korea" —
  [License.txt](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-Omni/main/License.txt).
- Hunyuan 3D-Part §1(l): "excluding the territory of the European Union, United Kingdom and South
  Korea" — [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-Part/main/LICENSE).
- The 2.0 agreement is catalogued as a distinct license identifier by license-scanning databases,
  i.e. it is treated as a non-standard bespoke license, not an OSI-style one —
  [ScanCode LicenseDB](https://scancode-licensedb.aboutcode.org/tencent-hunyuan-3d-2.0-cla.json),
  [Wind River license list](https://open.windriver.com/info/uni-license-list/licenses/tencent-hunyuan-3d-2.0-cla.html).
- No territory restriction exists in any of: MIT (TRELLIS, TRELLIS.2, TripoSR, TripoSG,
  Direct3D-S2, CraftsMan3D, PartCrafter, Pixal3D), Apache-2.0 (InstantMesh, Step1X-3D — "Territory:
  None. The grant is worldwide"), or the Stability AI Community License (no territory clause found
  in the fetched text).

### Inferences
- The exclusion reads as a regulatory hedge (EU AI Act / UK / Korean AI and data rules) rather
  than an export control. A US hobbyist using the weights in the US is inside the Territory.
- It still bites in three realistic hobbyist situations: physically relocating to or working from
  the EU/UK/Korea; distributing the weights or a fine-tune to recipients there (§3(a) requires
  passing the agreement on, and §5(c) makes their use unlicensed); or running a public web demo
  reachable from those regions. Selling *prints* or *meshes* to EU/UK/Korea customers is a weaker
  concern, because §1(g) says outputs are not Model Derivatives and §6(d) disclaims rights in them —
  but the license text does not address output distribution by territory, so this is an area where
  the license is silent rather than permissive.

### Gaps
- 2.5 and 3.0 territory terms: unknown, because no public license text or open weights were found
  (see Q1 Gaps). Any statement that 2.5/3.0 "also exclude the EU/UK/Korea" would be unsupported.
- Whether §5(c) is intended to reach *end customers of outputs* in excluded territories is not
  addressed by the text I retrieved. Genuinely ambiguous.

---

## Key Question 4: Commercial-use gates, non-commercial-only releases, and attribution duties

### Takeaway
No model in the examined set is flatly non-commercial at the repo level, but three real gates
exist: Tencent's 1M-MAU trigger, Stability's $1M-annual-revenue termination, and the
non-commercial *dependency* and *vendored-file* licenses (nvdiffrast, nvdiffrec, the Tencent
non-commercial header inside Step1X-3D). Attribution duties are nontrivial only for Tencent
(Notice file + trademark statement) and Stability ("Powered by Stability AI" displayed
prominently).

### Cited Findings — commercial gates
- Tencent (all four retrieved agreements) §4 "ADDITIONAL COMMERCIAL TERMS": if "the monthly active
  users of all products or services made available by or for Licensee is greater than 1 million"
  in the preceding calendar month, "You must request a license from Tencent", which Tencent "may
  grant or deny at its sole discretion", and you may not exercise rights under the agreement until
  it is expressly granted —
  [2.0](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE),
  [2.1](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2.1/main/LICENSE),
  [Omni](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-Omni/main/License.txt),
  [3D-Part](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-Part/main/LICENSE).
- Tencent §5(b) bars using the works or their outputs "to improve any other AI model", except
  Tencent Hunyuan 3D 2.0 or its Model Derivatives —
  [2.0 LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE).
- Tencent licenses also incorporate an Acceptable Use Policy as an exhibit —
  [ScanCode entry](https://scancode-licensedb.aboutcode.org/tencent-hunyuan-3d-2.0-cla.html).
- Stability AI Community License, "Last Updated: July 5, 2024": §III — if you or your Affiliates
  "generate more than USD $1,000,000 in annual revenue", then "any licenses granted to You under
  this Agreement shall terminate as of such date." "Non-Commercial Purpose" is "any purpose other
  than a Research Purpose that is not primarily intended for commercial advantage", with personal
  hobbyist use and evaluation given as examples; "Commercial Purpose" is one "primarily intended
  for commercial advantage or monetary compensation to You or others", including products,
  services, hosted services/APIs and internal business operations —
  [LICENSE.md](https://raw.githubusercontent.com/Stability-AI/stable-fast-3d/main/LICENSE.md),
  [stability.ai](https://stability.ai/community-license-agreement).
- SF3D weights are **gated** on Hugging Face (`gated: "auto"`), so acquiring them requires
  accepting terms through an HF account — [HF API](https://huggingface.co/api/models/stabilityai/stable-fast-3d),
  README: "Our model is gated at [Hugging Face]" — [repo](https://github.com/Stability-AI/stable-fast-3d).
- MIT and Apache-2.0 repos impose no commercial gate: TripoSR's MIT "places no use restrictions...
  including commercially"; PartCrafter's MIT "has no non-commercial restriction"; InstantMesh's
  Apache-2.0 "does not restrict commercial use" — per the fetched license texts cited in Q1.

### Cited Findings — attribution / notice duties
- **Tencent (2.0 / 2.1 / Omni / 3D-Part):** §3(a) give every third-party recipient a copy of the
  agreement; §3(b) "modified files must carry prominent notices that you changed them";
  §3(d) "All distributions to Third Parties (other than through a Hosted Service) must be
  accompanied by a 'Notice' text file" whose text includes, for 2.1: "Tencent Hunyuan 3D 2.1 is
  licensed under the Tencent Hunyuan 3D 2.1 Community License Agreement", "Copyright © 2025
  Tencent. All Rights Reserved.", and "The trademark rights of 'Tencent Hunyuan' are owned by
  Tencent or its affiliate." §3(c) *encourages but does not require* marking products "Powered by
  Tencent Hunyuan" —
  [2.1 LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2.1/main/LICENSE);
  the Omni and 3D-Part agreements use identical structure with their own product names.
- **Stability:** §IV(a) provide a copy of the agreement to third parties; keep a "Notice" text file
  containing "This Stability AI Model is licensed under the Stability AI Community License,
  Copyright © Stability AI Ltd." (all rights reserved); and "prominently display" "Powered by
  Stability AI" on a related website, user interface, blog post, about page, or product
  documentation. Derivative Works may add your own notices but must clearly identify which
  attributions apply to the Stability materials and state that you changed them —
  [LICENSE.md](https://raw.githubusercontent.com/Stability-AI/stable-fast-3d/main/LICENSE.md).
- **MIT (TRELLIS, TRELLIS.2, TripoSR, TripoSG, Direct3D-S2, CraftsMan3D, PartCrafter, Pixal3D):**
  "The above copyright notice and this permission notice shall be included in all copies or
  substantial portions of the Software."
- **Apache-2.0 (InstantMesh, Step1X-3D):** recipients must get a copy of the license, modified
  files must be marked as changed, copyright/patent/trademark/attribution notices must be kept, and
  any NOTICE file content must be included in redistributions; no trademark rights are granted.
- TRELLIS.2's HF card asks users to cite the work, but this "is a request, not a license
  condition" — [HF card](https://huggingface.co/microsoft/TRELLIS.2-4B).

### Inferences
- A hobbyist is nowhere near 1M MAU or $1M revenue, so both headline gates are inert for the stated
  use case. Their practical effect is on *resale terms* if the hobby later becomes a business, and
  on the fact that Stability's gate is a **termination** clause rather than a request-a-license
  clause — crossing $1M ends the license, where Tencent's lets you ask.
- Attribution duties attach to **distributing the model or its code/weights**, not to selling a
  print. Tencent §3(d) is triggered by distributions to third parties; Stability §IV(a) by
  distributing the materials or a Derivative Work. Neither text, as retrieved, requires a notice on
  a physical print or an output mesh — consistent with §1(g) (outputs are not Model Derivatives)
  and §6(d) / §IV(c)(iii) (licensor disclaims output rights). Anyone redistributing a *fine-tune*
  or a *bundled tool* does incur the full Notice obligations.
- Practical consequence: if the hobbyist publishes a ComfyUI node pack, a Windows bundle or a
  fine-tuned checkpoint of a Hunyuan3D or SF3D model, they must ship the agreement, a Notice file
  with the exact strings above, mark changed files, and (Stability only) display "Powered by
  Stability AI".

### Gaps
- No explicitly CC-BY-NC or research-only image-to-3D model surfaced among the named families at
  the repo level. The non-commercial exposure in this field comes from dependencies and vendored
  files (Q5), not from headline model licenses. I did not exhaustively survey academic
  single-image-to-3D releases outside the named list, so an NC-licensed research release elsewhere
  cannot be ruled out.
- Hunyuan3D-WorldClaw and Hunyuan3D-Buffalo1.0 (Aug 2026, no license label in the org listing)
  could carry different commercial terms; not retrieved.

---

## Key Question 5: Dependency licenses that infect the pipeline

### Takeaway
nvdiffrast and nvdiffrec are the real trap: NVIDIA's Source Code License restricts the work and
derivatives to non-commercial research/evaluation, and TRELLIS.2 explicitly uses both for
rendering/PBR. A second trap is the Tencent non-commercial header on Step1X-3D's texture module,
which contradicts the repo's Apache-2.0 root license.

### Cited Findings
- nvdiffrast ships the "Nvidia Source Code License (1-Way Commercial)". §3.3: "The Work and any
  derivative works thereof only may be used or intended for use non-commercially."
  "Non-commercially" is defined as "for research or evaluation purposes only and not for any direct
  or indirect monetary gain." NVIDIA and its affiliates are carved out and "may be used or intended
  for use by Nvidia or its affiliates commercially or non-commercially." §3.1 redistribution: only
  under this License, with "a complete copy of this License", retaining "without modification any
  copyright, patent, trademark, or attribution notices" —
  [LICENSE.txt](https://raw.githubusercontent.com/NVlabs/nvdiffrast/main/LICENSE.txt).
- TRELLIS.2's README states that "certain dependencies operate under separate license terms",
  names **nvdiffrast** (used to render generated assets, "governed by its own license") and
  **nvdiffrec** (split-sum renderer for PBR materials, "has its own license"), and exposes
  `--nvdiffrast` / `--nvdiffrec` install flags; the rendering examples depend on them —
  [repo](https://github.com/microsoft/TRELLIS.2).
- Step1X-3D: repo root is Apache-2.0, but `step1x3d_texture/differentiable_renderer/__init__.py`
  begins "Hunyuan 3D is licensed under the TENCENT HUNYUAN NON-COMMERCIAL LICENSE AGREEMENT
  except for the third-party components listed below", and defines "Hunyuan 3D" to include "trained
  model weights, parameters (including optimizer states), machine-learning model code,
  inference-enabling code, training-enabling code, fine-tuning enabling code" —
  [file](https://raw.githubusercontent.com/stepfun-ai/Step1X-3D/main/step1x3d_texture/differentiable_renderer/__init__.py).
  HF metadata for the weights nonetheless says "License: apache-2.0" —
  [HF card](https://huggingface.co/stepfun-ai/Step1X-3D).
- Pixal3D's README carries the same general warning: "The third-party components included in this
  project remain licensed under their respective original terms", pointing to a NOTICE file —
  [repo](https://github.com/TencentARC/Pixal3D).
- Apache-2.0 (InstantMesh, Step1X-3D root) requires that "any NOTICE file content must be included
  in redistributions" — so a NOTICE file can itself carry restrictive third-party terms forward.

### Inferences
- The nvdiffrast restriction attaches to the *renderer*, not to the generative model. A pipeline
  that uses TRELLIS.2 or a similar model to produce a mesh and then exports/slices/prints it without
  invoking nvdiffrast or nvdiffrec is not touching that license at all. A pipeline that renders
  previews, bakes textures or does the split-sum PBR step through those libraries is, on the plain
  text of §3.3, using them for "direct or indirect monetary gain" if prints or meshes are sold.
  Whether using a non-commercial *tool* to produce a commercially sold *artifact* breaches §3.3 is
  exactly the kind of question the text does not resolve — it says the Work "may be used or
  intended for use non-commercially", which reads as restricting the act of use, not the artifact.
  Flagging as genuinely ambiguous; a lawyer would be needed before relying on either reading.
- Mitigation that follows from the text, not advice: many of these pipelines have non-nvdiffrast
  rasterization paths, and for 3D *printing* specifically the texture/PBR stages are usually
  irrelevant (prints are generally untextured resin/FDM). Avoiding the nvdiffrast install path
  removes the question entirely.
- Step1X-3D is the one model in the set where the shape and texture halves plausibly carry different
  terms. The repo-root Apache-2.0 and the in-file Tencent non-commercial header cannot both be
  correct for that file. Do not treat Step1X-3D's **texture** stage as commercially clear.

### Gaps
- I did not retrieve the full NOTICE files for Step1X-3D, Pixal3D, Hunyuan3D-2.1 or Hunyuan3D-Part
  (the 2.1 NOTICE path 404'd on the raw URL tried). A full third-party-component audit of any
  chosen pipeline was out of scope and would be needed before commercial reliance.
- Whether the "TENCENT HUNYUAN NON-COMMERCIAL LICENSE AGREEMENT" referenced in Step1X-3D's header
  is the operative license for those files, or a stale header copied from an upstream Hunyuan
  repo, is unresolved. The header itself also inconsistently refers to the "TENCENT HUNYUAN
  COMMUNITY LICENSE AGREEMENT" in its last sentence.
- Diffusers/Stable Diffusion-derived components in InstantMesh (Zero123++ lineage) were not
  license-audited; the InstantMesh HF card "doesn't mention Zero123++ or Stable Diffusion
  dependencies."

---

## Key Question 6: The separate issue — using a photo of a copyrighted sculpture (e.g. a Games Workshop miniature) as the input image

### Takeaway
This is an input-side copyright question entirely independent of the model license: no model
license in the set grants rights in the user's input image, and all of them push responsibility
onto the user. The commentary consensus is that a 3D reconstruction of a still-copyrighted
sculpture is the kind of unauthorized derivative/copy that the sculpture's owner can act on, and
Games Workshop has a documented record of enforcing against 3D-print files — but I found no court
ruling on the merits of an AI-generated-from-photo mesh.

### Cited Findings
- **Licenses disclaim it.** Tencent §6(d) puts users "solely responsible for outputs and their
  subsequent uses" — [2.0 LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/main/LICENSE).
  Stability's output-ownership clause is qualified "to the extent permitted by applicable law" —
  [LICENSE.md](https://raw.githubusercontent.com/Stability-AI/stable-fast-3d/main/LICENSE.md).
  Neither grants rights in input material.
- **Public-domain originals: commentary says no new copyright arises from faithful reproduction.**
  In the Augustana College dispute, a photographer 3D-scanned a cast of Michelangelo's *Moses* and
  the college demanded takedown; commentators said there was no copyright basis, arguing "there was
  no copyright on the original sculpture, and there is no copyright in the exact copies of the
  original sculpture", and by analogy "casting a copy of a 16th century sculpture doesn't give me
  a new copyright in the cast" —
  [Make: magazine](https://makezine.com/article/craft/photography-video/3d-scanned-statue-copyright-debacle-how-a-university-got-it-wrong/),
  [Michael Weinberg](https://michaelweinberg.org/post/109815466035/doubling-down-on-copyfraud-you-dont-need/).
- **Still-copyrighted originals: the same commentary flips.** "If Fisher were practicing his 3D
  scanning on original sculptures made in the early 1970s, the sculptures would likely still be
  protected by copyright" —
  [Make:](https://makezine.com/article/craft/photography-video/3d-scanned-statue-copyright-debacle-how-a-university-got-it-wrong/).
  Current-production game miniatures are firmly in that category.
- **Statutory damages exposure** is noted in the same commentary: rights holders "have the option
  to sue for what are called 'statutory damages'", which "can be far larger than actual losses" —
  [Make:](https://makezine.com/article/craft/photography-video/3d-scanned-statue-copyright-debacle-how-a-university-got-it-wrong/).
- **Games Workshop's enforcement record (reported):**
  - 2012: GW sent "what is probably one of the first cease-and-desist Digital Millennium Copyright
    Act (DMCA) notifications based on a CAD design and a 3D printed object" over a Thingiverse
    upload; the files were removed —
    [Digital Engineering 24/7](https://www.digitalengineering247.com/article/3d-printing-ip-and-industry-opening-shots).
  - ~2023, Cults3D: GW's lawyers flagged more than 200 models as infringing; Cults disabled
    visibility/access for 65, "specifically the ones where creators are charging people to download
    them" — [Fauxhammer](https://www.fauxhammer.com/?p=21598).
  - 2023, US **Copyright Claims Board**: GW filed 12 claims against a modeler alleging he
    "extracted model files from Warhammer video games and converted them to a format that is usable
    by 3D printers and uploaded them for free use" on Cults3D; as of 2024 coverage he had not
    responded on the merits —
    [Plagiarism Today](https://www.plagiarismtoday.com/2024/01/24/printed-minis-and-the-power-of-the-copyright-claims-board/).
    Note the CCB is a low-cost small-claims tribunal, which lowers the practical threshold for a
    rights holder to bring an action against a hobbyist.
  - Most recent reported: "PropaneProd" — a creator reported his Discord server and YouTube channel
    removed and some Instagram posts taken down, reportedly over near-1:1 printed copies shown
    alongside real kits. **Single source, commentary, unverified** —
    [Spikey Bits](https://spikeybits.com/gw-nukes-another-3d-printer-and-his-entire-community/).
  - Secondary guidance notes GW-run tournaments permit only Citadel miniatures and ban 3D-printed
    figures, and advises avoiding GW's copyrighted models and trademarked terms —
    [AmeraLabs](https://blog.ameralabs.com/?p=44014). Secondary blog; check GW's current policy.
- **Trademark is a distinct overlay.** A vendor guide notes that "generating and selling models of
  trademarked designs (famous brands, characters) is a problem regardless of how the model was
  made" — [3DAiStudio](https://www.3daistudio.com/3d-generator-ai-comparison-alternatives-guide/can-i-use-ai-3d-models-commercially).
  Vendor marketing, cited only for the framing.
- **Model licenses do not help here.** Even where Tencent "claims no rights in Outputs", that is a
  statement about *Tencent's* rights; it says nothing about a third party's copyright in the input
  photo or the sculpture depicted.
- **AI-generation does not launder the input.** The Copyright Office's Part 2 report addresses the
  *copyrightability* of AI output, not infringement by AI output —
  [copyright.gov/ai](https://www.copyright.gov/ai/). The Office's separate Part 3, *Generative AI
  Training* (pre-publication released May 9, 2025), covers training-data questions, not
  user-supplied inputs — same source.

### Inferences
- The structure of the risk, as the sources present it: (1) the input photo may itself be someone
  else's copyrighted photograph; (2) the sculpture depicted may be a separately copyrighted
  sculptural work; (3) a 3D mesh that reproduces that sculpture's expression is the kind of
  unauthorized copy/derivative that commentary treats as actionable while the sculpture is in
  copyright; (4) printing and selling is the aggravating step, matching the pattern in GW's
  Cults3D action where paid downloads were targeted; (5) names, logos and faction terms add an
  independent trademark problem. None of this is affected by which model license you used.
- Two low-risk input categories emerge from the same commentary: public-domain sculptures (no
  copyright in the original, and per the Weinberg/Make: reasoning no new copyright in a faithful
  reproduction) and the user's own photographs of their own original sculpts.
- The AI pipeline arguably *worsens* the hobbyist's position relative to hand-sculpting: a
  machine-derived mesh from a copyrighted photo is both more likely to reproduce the original's
  expression closely and less likely to carry the hobbyist's own protectable authorship (per Q2).

### Gaps
- **No court ruling on the merits.** I found no decided case holding that a 3D scan or AI
  reconstruction of a copyrighted sculpture is an infringing derivative work. All substantive
  sources here are blog posts, law-firm notes and hobby-press commentary, and should be read as
  informed opinion.
- The *Musée Rodin* matter surfaced in a Techdirt headline ("court likely to compel Musée Rodin to
  release its 3D scans") — [Techdirt / Rodin tag](https://www.techdirt.com/tag/rodin/) — but I
  could not confirm its details or outcome and it is French, not US, law.
- No official Games Workshop enforcement policy statement was located; the enforcement record
  above is press/commentary reconstruction.
- 2026-specific case law or Copyright Office guidance on AI-assisted 3D reconstruction was not
  found. The newest authority located is the Jan 2025 Part 2 report and the Mar 2025 *Thaler*
  decision. *Allen v. Perlmutter* was reported as the forthcoming test case on prompted-output
  authorship; its status as of late Oct 2026 was not verified.
- Whether a US hobbyist's single print of a GW-derived mesh for personal use would be defensible
  as fair use was not researched and is fact-specific.

---

## Summary notes for the report writer

- **Cleanest for a US hobbyist who may sell:** TRELLIS / TRELLIS.2 (MIT code + MIT weights, no
  thresholds, no territory, no attribution beyond the MIT notice) — provided nvdiffrast/nvdiffrec
  are not in the path. Then the other MIT/Apache repos (TripoSR, TripoSG, InstantMesh, Direct3D-S2,
  CraftsMan3D, PartCrafter, Pixal3D), with the caveat that several never explicitly extend the
  license to the weights.
- **Workable but with homework:** Hunyuan3D 2.0 / 2.1 / Omni / 3D-Part (fine below 1M MAU and
  outside EU/UK/Korea; Notice-file and trademark-statement duties if you redistribute);
  SF3D (gated download, fine below $1M revenue, must display "Powered by Stability AI" if you
  redistribute).
- **Do not treat as commercially clear:** Step1X-3D's texture stage (conflicting Apache-2.0 root vs
  Tencent non-commercial header); anything routed through nvdiffrast or nvdiffrec.
- **Unanswerable as of this research:** Hunyuan3D 2.5 and 3.0 licensing — no public weights or
  license text located; secondary sources describe them as hosted/API-only.
- **Two independent legal layers, repeatedly conflated:** (1) the weights license, which governs
  your use of the model and your redistribution of it; (2) the copyright status of the input image
  and the sculpture it depicts, which no model license touches. Add a third: whether your output
  mesh has any copyright at all (per the Jan 2025 Copyright Office report and *Thaler*, likely not
  without substantial human creative work).
