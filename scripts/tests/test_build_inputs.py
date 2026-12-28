"""Local build checks. Run before pushing, even when CI cannot load its YAML."""
from pathlib import Path
import os
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class BuildInputs(unittest.TestCase):
    def test_no_shell_startup_errors_in_tracked_files(self):
        files = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT)
        errors = []
        for raw in files.split(b'\0'):
            if not raw:
                continue
            path = ROOT / os.fsdecode(raw)
            if path.is_symlink():
                continue
            with path.open('rb') as stream:
                first = stream.readline(1024)
            if re.match(rb'^/[^:\n]+/\.(?:zprofile|zshrc|bash_profile|bashrc):\d+:', first):
                errors.append(str(path.relative_to(ROOT)))
        self.assertEqual(errors, [], 'shell startup output found before file contents')

    def test_macos_helper_targets_and_output_paths(self):
        # Record the compiler arguments on Linux without the macOS SDK.
        with tempfile.TemporaryDirectory() as tmp:
            compiler = Path(tmp, 'swiftc')
            compiler.write_text('#!/bin/sh\nprintf "%s\\n" "$@" >> "$CALLS"\n')
            compiler.chmod(0o755)
            out = Path(tmp, 'artifact dir')
            out.mkdir()
            calls = Path(tmp, 'calls')
            env = dict(os.environ, CALLS=str(calls), PATH=tmp + os.pathsep + os.environ['PATH'])
            env.pop('MACOSX_DEPLOYMENT_TARGET', None)
            for target in ('11.0', '13.2'):
                if target != '11.0':
                    env['MACOSX_DEPLOYMENT_TARGET'] = target
                calls.write_text('')
                subprocess.run(['bash', 'scripts/build_ble_macos.sh', str(out)], check=True,
                               cwd=ROOT, env=env)
                expected = []
                for arch in ('arm64', 'x86_64'):
                    expected.extend(['-target', f'{arch}-apple-macos{target}',
                                     'macos/CybOSBLEAdvertiser.swift', '-o',
                                     str(out / f'cybOS-ble-{arch}'), '-framework', 'CoreBluetooth'])
                self.assertEqual(calls.read_text().splitlines(), expected)

    def test_ci_and_packaging_use_the_same_builder(self):
        for name in ('.github/workflows/ci.yml', 'scripts/package_macos.sh'):
            script = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('bash scripts/build_ble_macos.sh ', script, name)
            self.assertNotRegex(script, r'\bswiftc\s+-arch\b', name)


if __name__ == '__main__':
    unittest.main()
