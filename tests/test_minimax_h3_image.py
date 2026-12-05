import contextlib
import io
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

try:
    import minimax_h3_image as downloader
except ModuleNotFoundError as exc:
    if exc.name != 'minimax_h3_image':
        raise
    downloader = None


BASE_FILES = (
    'diffusion_models/minimax_h3_image_pruned_int8_convrot.safetensors',
    'text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors',
    'vae/minimax_h3_image_vae_fp16.safetensors',
)
ENHANCER = 'text_encoders/qwen3.5_9b_w4a8_gptq.safetensors'
SWAP_LORA = 'h3_image_character_swap_v1.safetensors'


class ImageDownloaderTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(downloader, 'Official image downloader is missing')
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.comfy = Path(scratch.name) / 'ComfyUI'
        self.stdout = io.StringIO()
        self.enterContext(contextlib.redirect_stdout(self.stdout))

    def test_dry_run_needs_no_hub_or_model_directory(self):
        with patch.dict(sys.modules, {'huggingface_hub': None}):
            self.assertEqual(downloader.main(['--dry-run', '--comfyui-dir', str(self.comfy)]), 0)
        for name in BASE_FILES:
            self.assertIn(str(self.comfy / 'models' / name), self.stdout.getvalue())
        self.assertIn(str(self.comfy / 'models' / 'loras' / SWAP_LORA), self.stdout.getvalue())
        self.assertNotIn(ENHANCER, self.stdout.getvalue())
        self.assertFalse(self.comfy.exists())

    def test_download_routes_base_weights_and_swap_lora_to_comfyui(self):
        self.comfy.mkdir()
        for flags, names in [((), BASE_FILES), (('--prompt-enhancer',), (*BASE_FILES, ENHANCER))]:
            with self.subTest(flags=flags):
                calls = []
                fake = SimpleNamespace(hf_hub_download=lambda **kwargs: calls.append(kwargs))
                with patch.dict(sys.modules, {'huggingface_hub': fake}):
                    self.assertEqual(downloader.main(['--comfyui-dir', str(self.comfy), *flags]), 0)
                base_calls = [dict(repo_id='Comfy-Org/MiniMax-H3-Image', filename=name,
                                   revision='a70325ac34ca5c0c83df578bb5e02237460c1d8d',
                                   local_dir=self.comfy / 'models') for name in names]
                self.assertEqual(calls, base_calls + [dict(
                    repo_id='akatz-ai/MiniMax-H3-Image-Character-Swap-LoRA', filename=SWAP_LORA,
                    revision='ddbf0193e2d7982e7c71ba8a119bfb981ebb4fd5',
                    local_dir=self.comfy / 'models' / 'loras',
                )])

    def test_download_failure_exits_nonzero_without_success(self):
        self.comfy.mkdir()

        def fail(**kwargs):
            raise OSError('test failure')

        with patch.dict(sys.modules, {'huggingface_hub': SimpleNamespace(hf_hub_download=fail)}):
            with contextlib.redirect_stderr(io.StringIO()) as stderr:
                self.assertEqual(downloader.main(['--comfyui-dir', str(self.comfy)]), 1)
        self.assertIn('test failure', stderr.getvalue())
        self.assertNotIn('Download complete', self.stdout.getvalue())
