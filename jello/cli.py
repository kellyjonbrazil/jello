"""jello - query JSON at the command line with python syntax"""

import collections.abc
import contextlib
import json
import os
import sys
import signal
import shutil
import subprocess
import textwrap
import traceback
from textwrap import TextWrapper
import jello
import jello.lib as lib
from jello.lib import opts, load_json, read_file, pyquery, format_response


def ctrlc(signum, frame):
    """exit with error on SIGINT"""
    sys.exit(1)


def get_stdin():
    """return STDIN as a text stream decoded as UTF-8, like files read with -f"""
    if sys.stdin.isatty():
        return None

    # sys.stdin uses the locale encoding (e.g. cp1252 on Windows), not UTF-8.
    # Return the stream, not its contents, so -S can read it line by line.
    if hasattr(sys.stdin, 'reconfigure'):
        sys.stdin.reconfigure(encoding='utf-8-sig')
    return sys.stdin


def enable_windows_colors():
    """
    Enable colors in a Windows cmd.exe terminal. Only needed when STDOUT is a
    console. cmd.exe does not get our STDIN: when STDIN is a redirected file,
    cmd.exe moves its position to the end and jello then reads no input.
    """
    if sys.platform.startswith('win32') and sys.stdout.isatty():
        subprocess.run('', shell=True, stdin=subprocess.DEVNULL)


def utf8_stdout():
    """
    Write UTF-8 to a redirected or piped STDOUT. Otherwise Python uses the
    locale encoding (e.g. cp1252 on Windows), which cannot encode most
    non-Latin text. An encoding set with PYTHONIOENCODING is kept, and a
    terminal is left as is.
    """
    if (os.getenv('PYTHONIOENCODING')
            or not hasattr(sys.stdout, 'reconfigure')
            or sys.stdout.isatty()):
        return

    sys.stdout.reconfigure(encoding='utf-8')


LONG_OPTIONS = {
    'compact': 'c',
    'force-color': 'C',
    'empty': 'e',
    'file': 'f',
    'initialize': 'i',
    'lines': 'l',
    'monochrome': 'm',
    'nulls': 'n',
    'query-file': 'q',
    'raw': 'r',
    'raw-input': 'R',
    'schema': 's',
    'stream': 'S',
    'types': 't',
    'version': 'v',
    'help': 'h',
}


def print_help():
    print(textwrap.dedent('''\
        jello:  query JSON at the command line with python syntax

        Usage:  cat data.json | jello [OPTIONS] [QUERY | -q <query_file>]
                jello [OPTIONS] [QUERY | -q <query_file>] [-f <input_files>]

                -c, --compact       compact JSON output
                -C, --force-color   force color output, even in pipes (overrides -m)
                -e, --empty         empty data (don't process data from STDIN or file)
                -f, --file          load input data from JSON file or JSON Lines files
                -i, --initialize    initialize environment with .jelloconf.py
                                    located at ~ (linux) or %appdata% (Windows)
                -l, --lines         output as lines suitable for assignment to a bash
                                    array (an iterator/generator result is printed as
                                    it is produced)
                -m, --monochrome    monochrome output
                -n, --nulls         print selected null values
                -q, --query-file    load query from a file
                -r, --raw           raw string output (no quotes)
                -R, --raw-input     raw string input (don't auto convert input to
                                    dict/list). With -S, each line is a string
                -s, --schema        print the JSON schema in grep-able format
                -S, --stream        streaming mode: read JSON Lines from STDIN or -f
                                    files one at a time ("_" is an iterator over the
                                    values) and print each item of a list/iterator
                                    result as a line
                -t, --types         print type annotations in schema view
                -v, --version       version info
                -h, --help          help

        Use '_' as the input data and use python dict and list bracket syntax
        or dot notation to filter the results and/or rebuild the output.

        Examples:
                cat data.json | jello _.foo
                jello _.foo -f data.json
                jello '_["foo"]' -f data.json
                variable=($(cat data.json | jello -l _.foo))
    '''))
    sys.exit()


def print_error(message):
    """
    print error messages to STDERR and quit with error code. Wraps text based
    on the terminal width. File names and other long words are not split.
    """
    wrapper = TextWrapper(width=max(shutil.get_terminal_size().columns, 20),
                          subsequent_indent=' ' * 8,
                          break_long_words=False,
                          break_on_hyphens=False)
    print(wrapper.fill(message), file=sys.stderr)
    sys.exit(1)


def print_exception(e=None, data='', query='', response='', ex_type='Runtime', hint=''):
    exception_message = ''
    term_width = shutil.get_terminal_size().columns or 80
    split_length = int(term_width)
    if split_length < 10:
        split_length = 10

    # prepare short info where the error occurred
    stacktrace = traceback.extract_tb(e.__traceback__)
    stacklines = []
    if len(stacktrace):
        # the last line that ran in the query ("<string>") or .jelloconf.py
        user_frames = [frame for frame in stacktrace
                       if frame.filename == '<string>' or os.path.basename(frame.filename) == '.jelloconf.py']
        query_lines = query.split('\n')
        if user_frames and user_frames[-1].filename != '<string>':
            stacklines.append(f'.jelloconf.py, line {user_frames[-1].lineno}')
            stacklines.append(f'  {user_frames[-1].line}')
        elif stacktrace[-1].filename == '<string>' and stacktrace[-1].lineno <= len(query_lines):
            stacklines.append(f"Jello query, line {stacktrace[-1].lineno}")
            # lineno begins with 1, lists with 0 -> subtract 1
            stacklines.append("  " + query_lines[stacktrace[-1].lineno-1])

    wrapper = TextWrapper(width=term_width,
                                initial_indent='',
                                subsequent_indent=' ' * 12)
    exception_message = wrapper.fill(f'jello:  {ex_type} Exception:  {e.__class__.__name__}') + '\n'

    wrapper = TextWrapper(width=term_width,
                          initial_indent=' ' * 8,
                          subsequent_indent=' ' * 12)

    # add pre-formatted stacktrace text: flatten the info into lines, normalize newlines
    for errstring in stacklines:
        for errline in errstring.split('\n'):
            if len(errline.replace('\n', '')):
                exception_message += wrapper.fill(errline.replace('\n', '')) + '\n'

    exception_message += wrapper.fill(f'{e}') + '\n'

    if hint:
        exception_message += wrapper.fill(hint) + '\n'

    e_text = ''
    if hasattr(e, 'text'):
        e_text = str(e.text).replace('\n', '')

    detail = {
        f'{e.__class__.__name__}': e_text,
        'query': text_of(query).replace('\n', '\\n'),
        'data': text_of(data).replace('\n', '\\n'),
        'response': text_of(response).replace('\n', '\\n')
    }

    for item in detail:
        if len(detail[item]) > (split_length * 2) + 10:
            detail[item] = f'{item}:  {detail[item][:split_length]} ... {detail[item][-split_length:]}'
        elif detail[item]:
            detail[item] = f'{item}:  {detail[item]}'

        if detail[item]:
            detail[item] = wrapper.fill(detail[item])
            exception_message += f'{detail[item]}' + '\n'

    print(exception_message, file=sys.stderr)
    sys.exit(1)


def text_of(value):
    """
    str() for the error details. Some values can't be shown: str() of an
    integer over 4300 digits raises ValueError, also inside a list or dict.
    """
    try:
        return str(value)
    except Exception:
        return f'<{value.__class__.__name__} that cannot be shown>'


def shown(value):
    """
    Value for the data and response details of an error message. Streaming
    input and iterator results are not shown: their repr() means nothing to
    the user and reading them would consume them.
    """
    if isinstance(value, (lib.StreamingJsonInput, collections.abc.Iterator)):
        return ''
    return value


def streaming_hint(e):
    """
    In streaming mode _ is a generator, so queries written for a dict or list
    (_.foo, _[0], len(_)) fail with errors about a 'generator' object.
    """
    if opts.stream and isinstance(e, (AttributeError, TypeError)) and "'generator'" in str(e):
        return ('Hint:  In streaming mode (-S) "_" is an iterator over the input '
                'values, not a list or dict. Loop over it instead, e.g. '
                '(x.foo for x in _) or a for loop with yield.')
    return ''


def print_json_streaming_error(e, query='', ex_type=None):
    if ex_type is None:
        ex_type = 'Raw Input' if opts.raw_input else 'JSON Load'
    cause = e.__cause__
    if isinstance(cause, OSError):
        print_error(f'jello:  Issue reading data file: {cause}')
    if isinstance(cause, UnicodeDecodeError):
        print_error(f'jello:  Input is not valid UTF-8: {cause}')
    data = None
    if isinstance(cause, json.JSONDecodeError):
        data = cause.doc
    print_exception(
        cause,
        data=data,
        query=query,
        ex_type=ex_type
    )


def read_query_file(path):
    try:
        return read_file(path)
    except Exception as e:
        print_error(f'jello:  Issue reading query file: {e}')


def main(data=None, query='_'):
    # break on ctrl-c keyboard interrupt
    signal.signal(signal.SIGINT, ctrlc)

    # break on pipe error. need try/except for windows compatibility
    try:
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    except AttributeError:
        pass

    enable_windows_colors()
    utf8_stdout()

    stdin = None
    if data is None:
        stdin = get_stdin()

    options = []
    arg_section = ''  # can be query_file or data_files
    data_files = []

    for arg in sys.argv[1:]:
        if arg.startswith('--') and not arg_section:
            name, has_value, value = arg[2:].partition('=')
            option = LONG_OPTIONS.get(name)

            if option == 'f' and has_value:
                data_files.append(value)
                continue
            if option == 'q' and has_value:
                query = read_query_file(value)
                continue
            if option is None or has_value:
                print_error(f'jello:  Unknown option: {arg}  (use -h for help)')

            arg = f'-{option}'

        if arg == '-q':
            arg_section = 'query_file'

        elif arg == '-f':
            data = ''
            arg_section = 'data_files'

        elif arg_section == 'query_file':
            query = read_query_file(arg)
            arg_section = ''

        elif arg_section == 'data_files':
            # -f must be the final option: every following argument is a file
            data_files.append(arg)

        elif arg.startswith('-'):
            options.extend(arg[1:])

        else:
            query = arg

    unknown_options = [o for o in options if o not in 'cCeilmnRrSsthv']
    if unknown_options:
        print_error(f'jello:  Unknown or misplaced option: -{unknown_options[0]}  (use -h for help)')

    opts.compact = opts.compact or 'c' in options
    opts.initialize = opts.initialize or 'i' in options
    opts.lines = opts.lines or 'l' in options
    opts.empty = opts.empty or 'e' in options
    opts.force_color = opts.force_color or 'C' in options
    opts.mono = opts.mono or ('m' in options or bool(os.getenv('NO_COLOR')))
    opts.nulls = opts.nulls or 'n' in options
    opts.raw = opts.raw or 'r' in options
    opts.raw_input = opts.raw_input or 'R' in options
    opts.schema = opts.schema or 's' in options
    opts.stream = opts.stream or 'S' in options
    opts.lines = opts.lines or opts.stream    # streaming output uses the -l format
    opts.types = opts.types or 't' in options
    opts.version_info = opts.version_info or 'v' in options
    opts.helpme = opts.helpme or 'h' in options

    if opts.helpme:
        print_help()

    if opts.version_info:
        py_ver: str = '.'.join((str(sys.version_info.major), str(sys.version_info.minor), str(sys.version_info.micro)))
        print(textwrap.dedent(f'''\
            jello:  Version: {jello.__version__}
                    Python Version: {py_ver}
                    Python Path: {sys.executable}
                    Author: {jello.AUTHOR}
                    Website: {jello.WEBSITE}
                    Copyright: {jello.COPYRIGHT}
                    License: {jello.LICENSE}
        '''))
        sys.exit()

    # input files from -f replace STDIN and the data argument
    if data_files:
        data = None
        stdin = None

    if not opts.empty and data is None and not stdin and not data_files:
        print_error('jello:  Missing JSON or JSON Lines data via STDIN or file via -f option.')

    # read all the file sources
    input_context_manager = contextlib.nullcontext()
    if opts.empty:
        # no input: _ is an empty dict as in 1.6.x, an empty iterator with
        # -S (_ is always an iterator there), or an empty string with -R
        if opts.stream:
            data = iter(())
        elif opts.raw_input:
            data = ''
        else:
            data = {}
    elif opts.stream:
        data = lib.StreamingJsonInput(data, stdin, data_files, raw=opts.raw_input)
        input_context_manager = data
    else:
        try:
            data = lib.read_data_nonstreaming(data, stdin, data_files)
        except OSError as e:
            print_error(f'jello:  Issue reading data file: {e}')
        except UnicodeDecodeError as e:
            print_error(f'jello:  Input is not valid UTF-8: {e}')
        if opts.raw_input:
            data = str(data).rstrip('\r\n')
        else:
            try:
                data = load_json(data)
            except (ValueError, RecursionError) as e:
                # ValueError includes JSONDecodeError and integers over the
                # int_max_str_digits limit (4300 digits)
                print_exception(e, ex_type='JSON Load')

    # closes input data resources
    with input_context_manager as _:
        # Read .jelloconf.py (if it exists) and run the query
        response = ''
        try:
            response = pyquery(data, query)
        except lib.StreamingJsonError as e:
            # when streaming input errors are not raised until the data is
            # pulled by the user query
            print_json_streaming_error(e)
        except Exception as e:
            print_exception(e, shown(data), query, ex_type='Query', hint=streaming_hint(e))

        # reset opts.mono after pyquery since initialization in pyquery can change values
        if opts.force_color:
            opts.mono = False

        # Create and print schema or JSON/JSON-Lines/Lines
        try:
            format_response(response)
        except lib.StreamingJsonError as e:
            # when streaming (-S) we don't parse input and process it until we
            # pull from the output iterator here
            print_json_streaming_error(e)
        except Exception as e:
            print_exception(e, shown(data), query, shown(response), ex_type='Output',
                            hint=streaming_hint(e))


if __name__ == '__main__':
    main()
