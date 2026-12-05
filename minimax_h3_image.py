"""Download official MiniMax H3 Image weights for ComfyUI (not H3 video).

Install in the target environment: python3 -m pip install -U huggingface_hub hf_xet
Preview: python3 minimax_h3_image.py --dry-run
Source: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
Check the model license before downloading or using the weights:
https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
The license excludes the EU, UK, Republic of Korea, and US.
"""

import argparse
from pathlib import Path
import sys

REPO_ID = 'Comfy-Org/MiniMax-H3-Image'
REVISION = 'a70325ac34ca5c0c83df578bb5e02237460c1d8d'
DEFAULT_COMFYUI_DIR = Path('/workspace/runpod-slim/ComfyUI')
BASE_FILES = (
    'diffusion_models/minimax_h3_image_pruned_int8_convrot.safetensors',
    'text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors',
    'vae/minimax_h3_image_vae_fp16.safetensors',
)
PROMPT_ENHANCER = 'text_encoders/qwen3.5_9b_w4a8_gptq.safetensors'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--comfyui-dir', type=Path, default=DEFAULT_COMFYUI_DIR)
    parser.add_argument('--dry-run', action='store_true', help='List files without downloading or creating folders')
    parser.add_argument('--prompt-enhancer', action='store_true',
                        help='Also download the optional Qwen 3.5 9B model selected by the official templates')
    args = parser.parse_args(argv)
    comfyui = args.comfyui_dir.expanduser()
    models_dir = comfyui / 'models'
    files = (*BASE_FILES, PROMPT_ENHANCER) if args.prompt_enhancer else BASE_FILES
    for filename in files:
        print(f'{REPO_ID}/{filename} -> {models_dir / filename}')
    if args.dry_run:
        return 0
    if not comfyui.is_dir():
        print(f'ComfyUI directory not found: {comfyui}. Use --comfyui-dir to point to it.', file=sys.stderr)
        return 1
    try:
        from huggingface_hub import hf_hub_download
    except ImportError:
        print('Install dependencies: python3 -m pip install -U huggingface_hub hf_xet', file=sys.stderr)
        return 1
    for filename in files:
        try:
            hf_hub_download(repo_id=REPO_ID, filename=filename, revision=REVISION, local_dir=models_dir)
        except Exception as exc:
            print(f'Download failed for {filename}: {exc}', file=sys.stderr)
            return 1
    print('Download complete: MiniMax H3 Image')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
