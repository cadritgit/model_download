"""Test the image-only setup with sandbox Git and a Python command stub."""
import subprocess

import test_setup


class MiniMaxImageSetupTests(test_setup.SetupTests):
    pip = '-m pip install -U huggingface_hub hf_xet'
    downloader = 'minimax_h3_image.py'

    def setUp(self):
        super().setUp()
        (self.origin / self.downloader).write_text('# fixture\n')
        self.git('-C', str(self.origin), 'add', self.downloader)
        self.git('-C', str(self.origin), 'commit', '-m', 'Add image fixture')

    def run_setup(self, *args):
        source = test_setup.REPO / 'setup_minimax_h3_image.sh'
        self.assertTrue(source.is_file(), 'Image setup script is missing')
        script = self.root / source.name
        script.write_text(source.read_text()
                          .replace('/workspace/runpod-slim', str(self.base))
                          .replace('https://github.com/cadritgit/model_download.git', str(self.origin)))
        return subprocess.run(['bash', str(script), *args], env=self.env,
                              capture_output=True, text=True)

    def test_fresh_clone_and_ordered_downloads(self):
        result = self.run_setup()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.calls(), [self.pip, self.downloader])
        self.assertIn('[DONE]', result.stdout)
        head = self.git('-C', str(self.origin), 'commit', '--allow-empty', '-m', 'New upstream').returncode
        self.assertEqual(head, 0)
        result = self.run_setup('--prompt-enhancer')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.calls()[2:], [self.pip, self.downloader + ' --prompt-enhancer'])
        self.assertEqual(self.git('-C', str(self.base / 'model_download'), 'rev-parse', 'HEAD').stdout,
                         self.git('-C', str(self.origin), 'rev-parse', 'HEAD').stdout)

    def test_dry_run_skips_pip_and_forwards_options(self):
        result = self.run_setup('--dry-run', '--prompt-enhancer')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.calls(), [self.downloader + ' --dry-run --prompt-enhancer'])
        self.assertNotIn('[DONE]', result.stdout)

    def test_dependency_failure_stops_before_model_download(self):
        self.env['FAIL_CALL'] = self.pip
        result = self.run_setup()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.calls(), [self.pip])
        self.assertNotIn('[DONE]', result.stdout)

    def test_model_download_failure_is_not_success(self):
        self.env['FAIL_CALL'] = self.downloader
        result = self.run_setup()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.calls(), [self.pip, self.downloader])
        self.assertNotIn('[DONE]', result.stdout)
