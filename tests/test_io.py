#!/usr/bin/env python3

import io
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import jello.cli
from jello.lib import opts, read_file

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def redirected(encoding, data=b''):
    """A redirected or piped stream in the locale encoding, e.g. cp1252 on Windows."""
    return io.TextIOWrapper(io.BytesIO(data), encoding=encoding, newline='\n', write_through=True)


class MyTests(unittest.TestCase):

    def setUp(self):
        for name in ('initialize', 'version_info', 'helpme', 'compact', 'nulls', 'empty', 'raw',
                     'lines', 'force_color', 'mono', 'schema', 'types', 'raw_input', 'stream'):
            setattr(opts, name, None)

        fd, self.path = tempfile.mkstemp(suffix='.json')
        with os.fdopen(fd, 'wb') as f:
            f.write('{"city": "Москва"}'.encode('utf-8'))

        env = mock.patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop('PYTHONIOENCODING', None)

    def tearDown(self):
        os.remove(self.path)

    def test_read_file_utf8(self):
        """
        Test that -f and -q files are read as UTF-8, with or without a BOM
        """
        self.assertEqual('{"city": "Москва"}', read_file(self.path))

        with open(self.path, 'wb') as f:
            f.write(b'\xef\xbb\xbf' + '{"city": "Москва"}'.encode('utf-8'))
        self.assertEqual('{"city": "Москва"}', read_file(self.path))

    def test_stdin_utf8(self):
        """
        Test that STDIN is decoded as UTF-8, not in the locale encoding
        """
        with mock.patch.object(sys, 'stdin', redirected('cp1252', '{"city": "Москва"}'.encode('utf-8'))):
            self.assertEqual('{"city": "Москва"}', jello.cli.get_stdin().read())

    def test_redirected_stdout_utf8(self):
        """
        Test that output to a redirected STDOUT is UTF-8, so non-Latin text
        does not raise UnicodeEncodeError in the locale encoding
        """
        stdout = redirected('cp1252')
        with mock.patch.object(sys, 'stdout', stdout), \
             mock.patch.object(sys, 'argv', ['jello', '_.city']):
            jello.cli.main(data='{"city": "Москва"}')
        self.assertEqual('"Москва"\n', stdout.buffer.getvalue().decode('utf-8'))

    def test_redirected_stdout_keeps_pythonioencoding(self):
        os.environ['PYTHONIOENCODING'] = 'utf-16'
        stdout = redirected('utf-16')
        with mock.patch.object(sys, 'stdout', stdout), \
             mock.patch.object(sys, 'argv', ['jello', '_.city']):
            jello.cli.main(data='{"city": "abc"}')
        self.assertEqual('"abc"\n', stdout.buffer.getvalue().decode('utf-16'))

    def test_stdin_redirected_from_file(self):
        """
        Test that STDIN redirected from a file is read
        """
        with open(self.path, 'rb') as stdin:
            result = subprocess.run([sys.executable, '-m', 'jello', '_.city'], stdin=stdin, cwd=REPO,
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        self.assertEqual('"Москва"', result.stdout.decode('utf-8').strip())

    def _main(self, args, stdin_bytes):
        """Run jello with a cp1252 STDIN and STDOUT, like a pipe on Windows. Returns (stdout, stderr)."""
        stdout = redirected('cp1252')
        stderr = io.StringIO()
        with mock.patch.object(sys, 'stdin', redirected('cp1252', stdin_bytes)), \
             mock.patch.object(sys, 'stdout', stdout), mock.patch.object(sys, 'stderr', stderr), \
             mock.patch.object(sys, 'argv', ['jello'] + args):
            try:
                jello.cli.main()
            except SystemExit:
                pass
        return stdout.buffer.getvalue().decode('utf-8'), stderr.getvalue()

    def test_stream_stdin_utf8(self):
        """
        Test that -S reads STDIN as UTF-8, line by line
        """
        data = '{"city": "Москва"}\n{"city": "東京"}\n'.encode('utf-8')
        self.assertEqual(('"Москва"\n"東京"\n', ''), self._main(['-S', '(x.city for x in _)'], data))

    def test_print_in_query_utf8(self):
        """
        Test that print() in a query also writes UTF-8 to a redirected STDOUT
        """
        data = '{"city": "Москва"}'.encode('utf-8')
        self.assertEqual(('Москва\n"Москва"\n', ''), self._main(['print(_.city)\n_.city'], data))

    def test_invalid_utf8(self):
        """
        Test that input that is not UTF-8 gives an error message, not a traceback
        """
        for args in (['-R'], ['-SR'], []):
            stdout, stderr = self._main(args, b'"caf\xe9"\n')
            self.assertEqual('', stdout)
            self.assertTrue(stderr.startswith('jello:  Input is not valid UTF-8:'), (args, stderr))

        with open(self.path, 'wb') as f:
            f.write(b'"caf\xe9"\n')
        for args in (['-f', self.path], ['-S', '-f', self.path]):
            stdout, stderr = self._main(args, b'')
            self.assertTrue(stderr.startswith('jello:  Input is not valid UTF-8:'), (args, stderr))

    def test_stream_files_utf8(self):
        """
        Test that -S reads -f files as UTF-8 when the locale encoding is not UTF-8
        """
        env = dict(os.environ, LC_ALL='C', LANG='C', PYTHONCOERCECLOCALE='0', PYTHONUTF8='0')
        result = subprocess.run([sys.executable, '-m', 'jello', '-S', '-f', self.path],
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, cwd=REPO, env=env)
        # text-mode STDOUT ends lines with \r\n on Windows
        output = result.stdout.decode('utf-8').replace('\r\n', '\n')
        self.assertEqual('{"city":"Москва"}\n', output, result.stderr)

    def _enable_windows_colors(self, platform, isatty):
        stdout = mock.Mock()
        stdout.isatty.return_value = isatty
        with mock.patch('sys.platform', platform), mock.patch('sys.stdout', stdout), \
             mock.patch('subprocess.run') as run:
            jello.cli.enable_windows_colors()
        return run

    def test_enable_windows_colors_on_console(self):
        """
        Test that cmd.exe enables colors on a Windows console without getting
        jello's STDIN: when STDIN is a redirected file, cmd.exe moved its
        position to the end
        """
        run = self._enable_windows_colors('win32', isatty=True)
        run.assert_called_once_with('', shell=True, stdin=subprocess.DEVNULL)

    def test_enable_windows_colors_skipped(self):
        """
        Test that cmd.exe is not started when STDOUT is not a console or not on Windows
        """
        self._enable_windows_colors('win32', isatty=False).assert_not_called()
        self._enable_windows_colors('linux', isatty=True).assert_not_called()


if __name__ == '__main__':
    unittest.main()
