#!/usr/bin/env python3
"""Geometry-only image-to-3D run through a local ComfyUI, via its HTTP API.

    python run3d.py <image_in_ComfyUI_input> [--model trellis2|pixal3d] [--res 1024|1536] [--seed N]

Mirrors the official "Pixal3D & TRELLIS.2: Image to Model" template, with the entire
texture branch removed: for resin printing only the mesh matters, and dropping texture
avoids the texture VAE, the bake/unwrap stages and the nvdiffrast render path (which
carries NVIDIA's non-commercial licence).

Pipeline: load image -> BiRefNet background mask -> crop to subject -> DINOv3 conditioning
-> structure pass -> decode voxels -> shape pass -> upsample cascade -> shape pass 2
-> decode mesh -> save GLB.
"""
import argparse, json, time, urllib.request, urllib.error, uuid, sys

HOST = "http://127.0.0.1:8188"
# CFG/rescale values copied from the shipped template, whose own note says they exist
# "to match the original default pipeline behaviour".
STRUCT = dict(cfg_override=(1.0, 0.667, 1.0), rescale=0.7, shift=5.0, seed=56, steps=12, cfg=7.5, sched="normal")
SHAPE1 = dict(cfg_override=(1.0, 0.769, 1.0), rescale=0.5, seed=42, steps=20, cfg=7.5, sched="normal")
SHAPE2 = dict(seed=42, steps=12, cfg=7.5, sched="simple")


def build(image_name, model_file, target_res, seed_offset=0, qef=False, tag='out', remesh=768, smooth=20, faces=700000):
    g = {}

    def node(i, class_type, **inputs):
        g[str(i)] = {"class_type": class_type, "inputs": inputs}

    node(1, "LoadImage", image=image_name)
    node(2, "LoadBackgroundRemovalModel", bg_removal_name="birefnet.safetensors")
    node(3, "RemoveBackground", bg_removal_model=["2", 0], image=["1", 0])
    node(4, "ImageCropToMask", images=["1", 0], masks=["3", 0],
         width=1024, height=1024, pad_factor=1.0, grow_mask=0, background="#000000")
    node(5, "CLIPVisionLoader", clip_name="dino_v3_L_naf_fp32.safetensors")
    # Pixal3D is pixel-aligned: its sampler needs projection features that only
    # Pixal3DConditioning computes (camera_angle_x is the template default FOV).
    if "pixal3d" in model_file:
        node(6, "Pixal3DConditioning", clip_vision_model=["5", 0], image=["4", 0], camera_angle_x=49.13)
    else:
        node(6, "Trellis2Conditioning", clip_vision_model=["5", 0], image=["4", 0])

    node(10, "UNETLoader", unet_name=model_file, weight_dtype="default")
    node(11, "VAELoader", vae_name="trellis_2_shape_vae_bf16.safetensors")

    # --- structure pass: 16^3 latent -> coarse voxel occupancy
    node(20, "CFGOverride", model=["10", 0], cfg=STRUCT["cfg_override"][0],
         start_percent=STRUCT["cfg_override"][1], end_percent=STRUCT["cfg_override"][2])
    node(21, "RescaleCFG", model=["20", 0], multiplier=STRUCT["rescale"])
    node(22, "ModelSamplingSD3", model=["21", 0], shift=STRUCT["shift"])
    node(23, "EmptyTrellis2LatentStructure", batch_size=1)
    node(24, "KSampler", model=["22", 0], seed=STRUCT["seed"] + seed_offset, steps=STRUCT["steps"],
         cfg=STRUCT["cfg"], sampler_name="euler", scheduler=STRUCT["sched"],
         positive=["6", 0], negative=["6", 1], latent_image=["23", 0], denoise=1.0)
    node(25, "VaeDecodeStructureTrellis2", samples=["24", 0], vae=["11", 0], resolution="32")

    # --- shape pass 1 at the coarse resolution
    node(30, "CFGOverride", model=["10", 0], cfg=SHAPE1["cfg_override"][0],
         start_percent=SHAPE1["cfg_override"][1], end_percent=SHAPE1["cfg_override"][2])
    node(31, "RescaleCFG", model=["30", 0], multiplier=SHAPE1["rescale"])
    node(32, "Trellis2ShapeStage", positive=["6", 0], negative=["6", 1], voxel=["25", 0])
    node(33, "KSampler", model=["31", 0], seed=SHAPE1["seed"] + seed_offset, steps=SHAPE1["steps"],
         cfg=SHAPE1["cfg"], sampler_name="euler", scheduler=SHAPE1["sched"],
         positive=["32", 0], negative=["32", 1], latent_image=["32", 2], denoise=1.0)

    # --- cascade up and refine
    node(40, "Trellis2UpsampleStage", positive=["32", 0], negative=["32", 1],
         shape_latent=["33", 0], vae=["11", 0], target_resolution=target_res)
    node(41, "KSampler", model=["31", 0], seed=SHAPE2["seed"] + seed_offset, steps=SHAPE2["steps"],
         cfg=SHAPE2["cfg"], sampler_name="euler", scheduler=SHAPE2["sched"],
         positive=["40", 0], negative=["40", 1], latent_image=["40", 2], denoise=1.0)

    node(50, "VaeDecodeShapeTrellis", samples=["41", 0], vae=["11", 0])

    # The raw decode is a dense, messy soup (millions of faces, tens of thousands of shells).
    # "solid" remesh runs a global inside/outside graph cut: one watertight solid, double shells
    # removed, small holes closed. qef recovers sharp edges - right for hard-surface subjects,
    # jagged on organic ones. This is the step that makes the mesh printable at all.
    node(52, "RemeshMesh", mesh=["50", 0], resolution=remesh, sign_mode="solid",
         **{"sign_mode.fill": 20.0, "sign_mode.qef": qef},
         band=1.0, project_back=0.0, fix_poles=False, smooth_iters=smooth,
         drop_small_components=0.01, precluster_max_verts=20000000)
    node(53, "DecimateMesh", mesh=["52", 0], target_face_count=faces, placement_mode="midpoint")
    node(54, "MeshSmoothNormals", mesh=["53", 0], crease_angle=180.0)
    node(55, "SaveGLB", mesh=["54", 0],
         filename_prefix=f"3d/{tag}")
    return g


def post(path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(HOST + path, data=data,
                                 headers={"Content-Type": "application/json"} if data else {})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--model", default="trellis2", choices=["trellis2", "pixal3d"])
    ap.add_argument("--res", type=int, default=1024)
    ap.add_argument("--seed", type=int, default=0, help="offset added to the template seeds")
    ap.add_argument("--qef", action="store_true", help="sharp-edge vertex placement (hard-surface subjects)")
    ap.add_argument("--remesh", type=int, default=768, help="remesh voxel resolution: caps how fine the output can be")
    ap.add_argument("--smooth", type=int, default=20, help="Taubin smoothing passes; high values melt small detail like faces")
    ap.add_argument("--faces", type=int, default=700000)
    a = ap.parse_args()

    model_file = {"trellis2": "trellis_2_int8_convrot.safetensors",
                  "pixal3d": "pixal3d_int8_convrot.safetensors"}[a.model]
    tag = f"{a.image.rsplit('.',1)[0]}_{a.model}_{a.res}r{a.remesh}s{a.smooth}" + ("_qef" if a.qef else "")
    graph = build(a.image, model_file, a.res, a.seed, a.qef, tag, a.remesh, a.smooth, a.faces)
    cid = str(uuid.uuid4())
    t0 = time.time()
    try:
        r = post("/prompt", {"prompt": graph, "client_id": cid})
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print("REJECTED by ComfyUI:\n", body[:3000])
        sys.exit(1)
    pid = r["prompt_id"]
    print(f"queued {pid}  ({a.model}, res {a.res}, qef={a.qef}, image {a.image})", flush=True)

    last = None
    while True:
        time.sleep(5)
        h = urllib.request.urlopen(f"{HOST}/history/{pid}", timeout=30)
        hist = json.loads(h.read().decode())
        if pid in hist:
            entry = hist[pid]
            st = entry.get("status", {})
            if st.get("completed"):
                outs = entry.get("outputs", {})
                print(f"DONE in {time.time()-t0:.0f}s")
                for nid, o in outs.items():
                    for key in ("3d", "result", "gltf", "images", "files"):
                        if key in o:
                            print("  output:", json.dumps(o[key])[:300])
                return
            if st.get("status_str") == "error" or st.get("messages"):
                for m in st.get("messages", []):
                    if m[0] in ("execution_error", "execution_interrupted"):
                        print("ERROR:", json.dumps(m[1])[:2000]); return
        q = json.loads(urllib.request.urlopen(f"{HOST}/queue", timeout=30).read().decode())
        running = [x for x in q.get("queue_running", [])]
        msg = f"  running… {time.time()-t0:.0f}s" if running else f"  waiting… {time.time()-t0:.0f}s"
        if msg != last:
            print(msg, flush=True); last = msg


if __name__ == "__main__":
    main()
