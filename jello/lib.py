"""jello - query JSON at the command line with python syntax"""

import collections.abc
import os
import sys
import types
import ast
import copy
import json
import math
import re
import shutil
import unicodedata
from keyword import iskeyword
from textwrap import TextWrapper
from jello.dotdict import DotDict, to_dotdict

# make pygments import optional
try:
    from pygments import highlight
    from pygments.style import Style
    from pygments.token import (Name, Number, String, Keyword)
    from pygments.lexers import JsonLexer
    from pygments.lexers.javascript import JavascriptLexer
    from pygments.formatters import Terminal256Formatter
    from pygments.formatters import HtmlFormatter
    PYGMENTS_INSTALLED = True
except Exception:
    PYGMENTS_INSTALLED = False


def is_valid_variable_name(name: str) -> bool:
    """True if a key can be used with dot notation (_.name)."""
    # Python normalizes identifiers while parsing a query, but not string keys.
    return (name.isidentifier() and unicodedata.is_normalized('NFKC', name)
            and not iskeyword(name) and not hasattr(DotDict, name)
            and not (name.startswith('__') and name.endswith('__')))


class opts:
    initialize = None
    version_info = None
    helpme = None
    compact = None
    empty = None
    nulls = None
    raw = None
    raw_input = None
    lines = None
    force_color = None
    mono = None
    schema = None
    types = None
    keyname_color = None
    keyword_color = None
    number_color = None
    string_color = None
    stream = None


class JelloTheme:
    if PYGMENTS_INSTALLED:
        theme = {
            Name: 'bold ansiblue',
            Keyword: 'ansibrightblack',
            Number: 'ansimagenta',
            String: 'ansigreen'
        }

    def set_colors(self):
        """
        Updates the JelloTheme.theme dictionary used by the JelloStyle class.

        Grab custom colors from JELLO_COLORS environment variable and opts class set by .jelloconf.py file.
        Individual colors from JELLO_COLORS take precedence over .jelloconf.py. Individual colors from
        JELLO_COLORS will fall back to .jelloconf.py or default if the env variable color is set to 'default'

        JELLO_COLORS env variable takes 4 comma separated string values and should be in the format of:

        JELLO_COLORS=<keyname_color>,<keyword_color>,<number_color>,<string_color>

        Where colors are: black, red, green, yellow, blue, magenta, cyan, gray, brightblack, brightred,
                          brightgreen, brightyellow, brightblue, brightmagenta, brightcyan, white, default

        Default colors:
            JELLO_COLORS=blue,brightblack,magenta,green
            or
            JELLO_COLORS=default,default,default,default
        """
        env_colors = os.getenv('JELLO_COLORS')
        input_error = False

        if env_colors:
            color_list = env_colors.split(',')

        if env_colors and len(color_list) != 4:
            input_error = True

        if env_colors:
            for color in color_list:
                if color not in ['black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'gray', 'brightblack', 'brightred',
                                 'brightgreen', 'brightyellow', 'brightblue', 'brightmagenta', 'brightcyan', 'white', 'default']:
                    input_error = True
        else:
            color_list = ['default', 'default', 'default', 'default']

        # if there is an issue with the env variable, just set all colors to default and move on
        if input_error:
            warning_message(['could not parse JELLO_COLORS environment variable'])
            color_list = ['default', 'default', 'default', 'default']

        if PYGMENTS_INSTALLED:
            # first set theme from opts class or fallback to defaults
            self.theme = {
                Name: f'bold ansi{opts.keyname_color}' if opts.keyname_color else self.theme[Name],
                Keyword: f'ansi{opts.keyword_color}' if opts.keyword_color else self.theme[Keyword],
                Number: f'ansi{opts.number_color}' if opts.number_color else self.theme[Number],
                String: f'ansi{opts.string_color}' if opts.string_color else self.theme[String]
            }

            # then set theme from JELLO_COLORS env variable or fallback to existing colors
            self.theme = {
                Name: f'bold ansi{color_list[0]}' if not color_list[0] == 'default' else self.theme[Name],
                Keyword: f'ansi{color_list[1]}' if not color_list[1] == 'default' else self.theme[Keyword],
                Number: f'ansi{color_list[2]}' if not color_list[2] == 'default' else self.theme[Number],
                String: f'ansi{color_list[3]}' if not color_list[3] == 'default' else self.theme[String]
            }


class Schema(JelloTheme):
    """Inherits theme and set_colors() from JelloTheme"""

    def __init__(self):
        self._schema_list = []

    def color_output(self, data):
        if not opts.mono and PYGMENTS_INSTALLED:
            class JelloStyle(Style):
                styles = self.theme

            lexer = JavascriptLexer()
            formatter = Terminal256Formatter(style=JelloStyle)
            return highlight(data, lexer, formatter)[0:-1]

        else:
            return data

    def html_output(self, data):
        class JelloStyle(Style):
            styles = self.theme

        lexer = JavascriptLexer()
        formatter = HtmlFormatter(style=JelloStyle, noclasses=True)
        return highlight(data, lexer, formatter)

    def create_schema(self, data, path='_'):
        self._schema_gen(_plain(data), path=path)
        myschema = '\n'.join(self._schema_list)
        # unsure if this is helpful, but trying to reduce memory footprint by clearing the list
        self._schema_list *= 0
        return myschema

    def _schema_gen(self, src, path='_'):
        """
        Creates a grep-able schema representation of the JSON.
        This method is recursive, and output is stored within self._schema_list (list).
        """
        if isinstance(src, list):
            # print empty brackets as first list definition
            self._schema_line(path, '[]', '//   (array)')
            for i, item in enumerate(src):
                self._schema_gen(item, path=f'{path}[{i}]')

        elif isinstance(src, dict):
            # print empty curly brackets as first object definition
            self._schema_line(path, '{}', '//  (object)')
            for k, v in src.items():
                self._schema_gen(v, path=f'{path}{_schema_key(k)}')

        else:
            self._schema_line(path, _dumps(src), _schema_type(src))

    def _schema_line(self, path, val, val_type):
        padding = ''
        if opts.types:
            width = len(path) + len(val) + len(val_type)
            padding = ' ' * (76 - width) if width < 76 else '  '
        else:
            val_type = ''

        self._schema_list.append(f'{path} = {val};{padding}{val_type}')


def _schema_key(key):
    """
    Path part for a dict key: .name, or ["key"] when the key is not a valid
    variable name. Keys that are not strings are shown the way JSON prints
    them: 1 -> ["1"], True -> ["true"], None -> ["null"].
    """
    if not isinstance(key, str):
        if not isinstance(key, (int, float)) and key is not None:
            raise TypeError(f'keys must be str, int, float, bool or None, not {key.__class__.__name__}')
        key = json.dumps(key)

    if is_valid_variable_name(key):
        return f'.{key}'

    return f'[{json.dumps(key, ensure_ascii=False)}]'


def _schema_type(value):
    if isinstance(value, bool):
        return '// (boolean)'
    if value is None:
        return '//    (null)'
    if isinstance(value, (int, float)):
        return '//  (number)'
    return '//  (string)'


class Json(JelloTheme):
    """Inherits theme and set_colors() from JelloTheme"""

    def color_output(self, data):
        if not opts.mono and PYGMENTS_INSTALLED:
            class JelloStyle(Style):
                styles = self.theme

            # keep blank lines at the start and end: they are null values with -l
            lexer = JsonLexer(stripnl=False, ensurenl=False)
            formatter = Terminal256Formatter(style=JelloStyle)
            return highlight(data, lexer, formatter)

        else:
            return data

    def html_output(self, data):
        class JelloStyle(Style):
            styles = self.theme

        lexer = JsonLexer()
        formatter = HtmlFormatter(style=JelloStyle, noclasses=True)
        return highlight(data, lexer, formatter)

    def create_line(self, entry):
        """
        One item of streaming output (-S, or -l with an iterator): compact JSON
        on a single line. Strings are JSON-escaped unless -r is used; null is
        an empty line unless -n is used, as with -l.
        """
        entry = _native(entry)
        if _is_null(entry):
            return 'null' if opts.nulls else ''

        if isinstance(entry, str) and opts.raw:
            # replace \n with \\n so lines with newlines literally print the \n char
            return entry.replace('\n', '\\n')

        return _dumps(entry, separators=(',', ':'))

    def create_json(self, data):
        data = _native(data)
        if isinstance(data, tuple):
            data = list(data)

        separators = None
        indent = 2

        if opts.compact or opts.lines:
            separators = (',', ':')
            indent = None

        if isinstance(data, dict):
            return _dumps(data, separators=separators, indent=indent)

        if isinstance(data, list):
            if not opts.lines:
                return _dumps(data, separators=separators, indent=indent)

            # print lines
            else:
                flat_list = ''
                for entry in data:
                    entry = _native(entry)
                    if _is_null(entry):
                        if opts.nulls:
                            flat_list += 'null\n'
                        else:
                            flat_list += '\n'

                    elif isinstance(entry, str) and opts.raw:
                        # replace \n with \\n here so lines with newlines literally print the \n char
                        flat_list += entry.replace('\n', '\\n') + '\n'

                    else:
                        # raises TypeError for types JSON can't represent, instead of skipping them
                        flat_list += _dumps(entry, separators=separators) + '\n'

                # only the last newline: _print() adds it again
                return flat_list.removesuffix('\n')

        # naked single item return case
        elif data is None:
            if opts.nulls:
                return 'null'
            else:
                return ''

        elif isinstance(data, (bool, int, float)):
            return _dumps(data)

        elif isinstance(data, str):
            if opts.raw:
                # replace \n with \\n here so lines with newlines literally print the \n char
                return data.replace('\n', '\\n')
            return _dumps(data)

        # other types: _dumps() converts them or raises TypeError
        else:
            return _dumps(data)

 
_JSON_TYPES = (dict, list, str, int, float, bool, type(None))


def _json_default(obj):
    """
    json.dumps() calls this for objects it can't serialize itself. Returns
    something it can (which may be converted again): a known type is
    converted to its JSON equivalent, and any other object to its repr()
    string. Raises ValueError for a dict method (_.items), which is almost
    always a key that needs bracket notation.

    A type is only checked if its module was imported (by the query or
    .jelloconf.py): otherwise no object of that type can exist. This keeps
    those modules out of jello's startup time.
    """
    if isinstance(obj, (set, frozenset)):
        return list(obj)

    # _.items, _.keys, ... are dict methods: the key needs bracket notation
    if isinstance(getattr(obj, '__self__', None), dict):
        raise ValueError(f'Reserved key name. Use bracket notation to access this key: '
                         f'_["{obj.__name__}"] instead of _.{obj.__name__}')

    # lazy and other containers: generators, map, zip, range, deque, dict views, ...
    if isinstance(obj, (collections.abc.Iterator, range, collections.deque, collections.abc.KeysView,
                        collections.abc.ValuesView, collections.abc.ItemsView)):
        return list(obj)

    if isinstance(obj, collections.abc.Mapping):    # ChainMap, MappingProxyType, ...
        return dict(obj)

    if isinstance(obj, (bytes, bytearray, memoryview)):
        try:
            return bytes(obj).decode('utf-8')
        except UnicodeDecodeError:
            return repr(obj)    # e.g. "b'\\xff'"

    if isinstance(obj, complex):
        return str(obj)

    modules = sys.modules
    if 'datetime' in modules:
        datetime = modules['datetime']
        if isinstance(obj, (datetime.date, datetime.time)):    # date includes datetime
            return obj.isoformat()
        if isinstance(obj, datetime.timedelta):
            return obj.total_seconds()

    if 'decimal' in modules and isinstance(obj, modules['decimal'].Decimal):
        if not obj.is_finite():
            return None
        return int(obj) if obj == obj.to_integral_value() else float(obj)

    if 'fractions' in modules and isinstance(obj, modules['fractions'].Fraction):
        return obj.numerator if obj.denominator == 1 else float(obj)

    if 'numpy' in modules:
        numpy = modules['numpy']
        if isinstance(obj, numpy.bool_):
            return bool(obj)
        # timedelta64 is a numpy integer, but as a number it would lose its unit
        if isinstance(obj, numpy.integer) and not isinstance(obj, numpy.timedelta64):
            return int(obj)
        if isinstance(obj, numpy.floating):    # float64 is also a Python float
            return float(obj)

    if 'enum' in modules and isinstance(obj, modules['enum'].Enum):
        return obj.value

    if 'dataclasses' in modules:
        dataclasses = modules['dataclasses']
        if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
            return dataclasses.asdict(obj)

    if 'uuid' in modules and isinstance(obj, modules['uuid'].UUID):
        return str(obj)

    if 'pathlib' in modules and isinstance(obj, modules['pathlib'].PurePath):
        return str(obj)

    if 'ipaddress' in modules:
        ipaddress = modules['ipaddress']
        if isinstance(obj, (ipaddress.IPv4Address, ipaddress.IPv6Address, ipaddress.IPv4Network,
                            ipaddress.IPv6Network, ipaddress.IPv4Interface, ipaddress.IPv6Interface)):
            return str(obj)

    # anything else is printed as its repr() string, e.g. "<re.Match object; span=(0, 1), match='a'>"
    return repr(obj)


def _native(value):
    """
    A value JSON can print, converted with _json_default() if needed (e.g. a
    date becomes a string, so -r prints it without quotes).
    """
    while not isinstance(value, _JSON_TYPES) and not isinstance(value, tuple):
        value = _json_default(value)
    return value


class _NeedsPlainOutput(Exception):
    """The first encoding pass cannot safely consume a one-shot iterator."""


def _try_json_default(obj):
    # A later NaN or Infinity can force a retry, even in a sibling value.
    if isinstance(obj, collections.abc.Iterator):
        raise _NeedsPlainOutput
    return _json_default(obj)


def _dumps(obj, **kwargs):
    """
    json.dumps() for all output. NaN and Infinity are not valid JSON: they
    are printed as null. Use _plain for these values and for nested iterators.
    """
    try:
        return json.dumps(obj, ensure_ascii=False, allow_nan=False, default=_try_json_default, **kwargs)
    except _NeedsPlainOutput:
        pass
    except ValueError as e:
        if not str(e).startswith('Out of range float values'):
            raise
    return json.dumps(_plain(obj), ensure_ascii=False, allow_nan=False, default=_json_default, **kwargs)


def _is_null(value):
    """None, or a float JSON prints as null (NaN, Infinity)"""
    return value is None or (isinstance(value, float) and not math.isfinite(value))


def format_response(response):
    """
    Create and print schema or JSON/JSON-Lines/Lines.

    A list or iterator (e.g. a generator) is printed one item at a time,
    as each item is produced, in streaming mode (-S). With -l, an iterator is
    printed the same way; a list keeps the regular -l output.
    """
    is_iterator = isinstance(response, collections.abc.Iterator)
    if opts.stream and (is_iterator or isinstance(response, list)):
        _print_items(response)
    elif opts.lines and not opts.schema and is_iterator:
        _print_items(response)
    else:
        if is_iterator:
            response = list(response)
        _format_single_response(response)


_SURROGATE = re.compile('[\ud800-\udfff]')


def _print(text, **kwargs):
    """
    Print output. A lone surrogate (e.g. from the valid JSON string "\\ud800")
    can't be encoded to UTF-8, so it is printed as its JSON escape instead.
    """
    try:
        print(text, **kwargs)
    except UnicodeEncodeError:
        print(_SURROGATE.sub(lambda m: f'\\u{ord(m.group()):04x}', text), **kwargs)


def _use_color(raw=False):
    return not opts.mono and not raw and (sys.stdout.isatty() or opts.force_color)


def _print_items(items):
    """
    Print each item as soon as it is produced. With -s the paths match the
    schema of the whole list: _ = []; then _[0]..., _[1]...
    """
    if opts.schema:
        schema = Schema()
        if _use_color():
            schema.set_colors()

        def to_text(text):
            return schema.color_output(text) if _use_color() else text

        _print(to_text(schema.create_schema([])), flush=True)
        for i, item in enumerate(items):
            _print(to_text(schema.create_schema(item, path=f'_[{i}]')), flush=True)
        return

    json_out = Json()
    if _use_color(opts.raw):
        json_out.set_colors()

    for item in items:
        output = json_out.create_line(item)
        if output and _use_color(opts.raw):
            output = json_out.color_output(output)
        _print(output, flush=True)


def _format_single_response(response):
    if opts.schema:
        schema = Schema()
        output = schema.create_schema(response)

        if _use_color():
            schema.set_colors()
            output = schema.color_output(output)

    else:
        # -l prints one line per item, so an empty list prints nothing, not a blank line
        if opts.lines:
            native = _native(response)
            if isinstance(native, (list, tuple)) and not native:
                return

        json_out = Json()
        output = json_out.create_json(response)

        if _use_color(opts.raw):
            json_out.set_colors()
            output = json_out.color_output(output)

    _print(output)


def load_json(data):
    try:
        json_dict = json.loads(data)
    except Exception as e:
        try:
            # if json.loads fails, try loading as json lines
            # str.splitlines() also splits on valid JSON string content such as U+2028.
            lines = data.replace('\r', '\n').split('\n') if isinstance(data, str) else data.splitlines()
            json_dict = [json.loads(i.strip()) for i in lines if i.strip()]
        except Exception:
            try:
                json_dict = _load_consecutive_json(data)
            except Exception:
                # raise original JSON exception instead of the later exceptions
                raise e

    return json_dict


def _load_consecutive_json(data):
    """
    A list of the JSON values in data, which can span lines or share one (e.g.
    pretty-printed output from jq). Whitespace is only optional after an object
    or array: otherwise text like 2024-01-02 would load as several numbers.
    """
    if not isinstance(data, str):
        data = data.decode(json.detect_encoding(data))

    decoder = json.JSONDecoder()
    whitespace = re.compile(r'\s*')
    values = []
    position = whitespace.match(data).end()
    while position < len(data):
        value, end = decoder.raw_decode(data, position)
        values.append(value)
        position = whitespace.match(data, end).end()
        if position == end and end < len(data) and not isinstance(value, (dict, list)):
            raise ValueError('JSON values must be separated by whitespace')

    return values


def warning_message(message_lines):
    """
    Prints warning message for non-fatal issues. The first line is prepended with
    'jello:  Warning - ' and subsequent lines are indented. Wraps text as needed
    based on the terminal width.

    Parameters:

        message:   (list) list of string lines

    Returns:

        None - just prints output to STDERR
    """
    columns = shutil.get_terminal_size().columns

    first_wrapper = TextWrapper(width=columns, subsequent_indent=' ' * 12)
    next_wrapper = TextWrapper(width=columns, initial_indent=' ' * 8,
                               subsequent_indent=' ' * 12)

    first_line = message_lines.pop(0)
    first_str = f'jello:  Warning - {first_line}'
    first_str = first_wrapper.fill(first_str)
    print(first_str, file=sys.stderr)

    for line in message_lines:
        if line == '':
            continue
        message = next_wrapper.fill(line)
        print(message, file=sys.stderr)

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8-sig') as f:
        return f.read()


def read_data_nonstreaming(initial_data, stdin, data_files):
    """
    Returns the input as one string: the data argument, STDIN and the -f
    files, joined with newlines. Raises OSError if a file can't be read.
    """
    pieces = []
    if initial_data is not None:
        pieces.append(initial_data)
    if stdin:
        pieces.append(stdin.read())
    for file in data_files:
        pieces.append(read_file(file))
    return '\n'.join(pieces)


class StreamingJsonError(Exception):
    '''
    Wraps exceptions raised while loading and parsing json data.
    Raised from exception so that __cause__ provides the underlying error.

    When streaming data is not deserialized until pulled from an iterator during
    user query execution or output formatting (when using -S to stream the
    output).  One cannot rely on where an exception is caught to
    indicate what went wrong.  This class signifies that an exception occurred
    during reading or deserializing input data even when the exception
    propagates from later function calls.
    '''


class CloseableIterator(collections.abc.Iterator):
    '''
    Iterator that also provides close() method.
    Provides for safe file closing when reading from files within
    iterators/generators, where the scope cannot be controlled to use a context
    manager.
    '''
    closer = None
    it = None

    def __init__(self, closer, it):
        self.closer = closer
        self.it = it

    def close(self):
        self.closer()

    def __iter__(self):
        return self

    def __next__(self):
        return next(self.it)


def _generate_json_from_lines_iter(lines_iter, raw=False):
    """
    Returns iterator of json objects from newline-delimited json input iterable.
    lines_iter is any iterable whose iterator returns strings of individual json
    objects.  For example, a list of strings or a file-like object of ndjson.

    With raw=True (-R) each line is returned as a string instead, without its
    line ending ('\n' or '\r\n'). Blank lines are kept.
    """

    # the set of exceptions file readline() may throw is not documented.
    # separating this apart to isolate exceptions arising from reading an
    # underlying iterator and file.
    it = iter(lines_iter)
    while True:
        try:
            line = next(it)
        except StopIteration:
            return
        except Exception as e:
            raise StreamingJsonError from e

        if raw:
            if line.endswith('\n'):
                line = line[:-1]
            if line.endswith('\r'):
                line = line[:-1]
            yield line
            continue

        stripped = line.strip()
        if not stripped:
            continue

        try:
            value = json.loads(stripped)
        except (ValueError, RecursionError) as e:
            # ValueError includes JSONDecodeError and integers over the
            # int_max_str_digits limit (4300 digits)
            raise StreamingJsonError from e
        yield value


def _split_lines(text):
    """Split text into lines that keep their '\n', the way files are read."""
    lines = text.split('\n')
    last = lines.pop()
    lines = [line + '\n' for line in lines]
    if last:
        lines.append(last)
    return lines


class StreamingJsonInput:
    """
    Iterator and context manager for streaming json from stdin and files.
    """

    # these are "closeable iterators" when backed by a closeable file
    current_iterator = None
    # functions to construct remaining cloaseable iterators
    remaining_iterator_factories = None

    def __init__(self, initial_data, stdin, files, raw=False):
        """
        initial_data.  String from cli.main.
        stdin_or_files.  sys.stdin or data file paths.
        raw.  Provide each line as a string (-R) instead of parsing JSON.
        """
        # set up the iterators
        self.remaining_iterator_factories = collections.deque()
        if initial_data:
            self.remaining_iterator_factories.append(
                lambda: CloseableIterator(
                    lambda: None,
                    # split on '\n' only, like files and STDIN: splitlines()
                    # also splits at characters such as U+2028, which can
                    # appear inside JSON strings and raw text
                    _generate_json_from_lines_iter(_split_lines(initial_data), raw)
                )
            )

        if stdin:
            self.remaining_iterator_factories.append(
                lambda f=stdin: CloseableIterator(
                    # don't close stdin
                    lambda: None,
                    _generate_json_from_lines_iter(f, raw)
                ),
            )

        for file in files:
            def create_file_iterator(f=file):
                # the file must live beyond this function call.
                # StreamingJsonInput closes it as a context manager via
                # CloseableIterator
                # pylint: disable-next=R1732:consider-using-with
                try:
                    opened_file = open(f, 'r', encoding='utf-8-sig')
                except OSError as e:
                    raise StreamingJsonError from e
                return CloseableIterator(
                    lambda f2=opened_file: f2.close(),
                    _generate_json_from_lines_iter(opened_file, raw)
                )
            self.remaining_iterator_factories.append(create_file_iterator)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.current_iterator:
            self.current_iterator.close()

    def __iter__(self):
        return self

    def __next__(self):
        """
        Returns the next json object.
        Raises StreamingJsonException on any deserialization error, with
        __cause__ as the original Exception.
        """
        while True:
            if self.current_iterator is None:
                if not self.remaining_iterator_factories:
                    raise StopIteration
                factory = self.remaining_iterator_factories.popleft()
                self.current_iterator = factory()

            try:
                return next(self.current_iterator)
            except StopIteration:
                self.current_iterator.close()
                self.current_iterator = None


_NESTED_SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda,
                  ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def _top_level_nodes(body):
    """
    Yields every node of the query that runs in the query's own scope: nested
    functions, classes, lambdas and comprehensions are not descended into.
    """
    stack = list(body)
    while stack:
        node = stack.pop()
        yield node
        if not isinstance(node, _NESTED_SCOPES):
            stack.extend(ast.iter_child_nodes(node))


def _needs_function(body):
    """True if the query uses return, yield or yield from outside a nested scope."""
    return any(isinstance(node, (ast.Return, ast.Yield, ast.YieldFrom))
               for node in _top_level_nodes(body))


def _prepare_query_globals(body):
    """Prepare annotated assignments and collect the names the query wrapper declares global."""
    names = set()
    for node in _top_level_nodes(body):
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            names.add(node.id)
        elif isinstance(node, ast.AnnAssign) and node.simple:
            # Python rejects 'x: int' after 'global x'. Use the AST for '(x): int'
            # so the assignment can still read a global, e.g. '_: int = sum(_)'.
            node.simple = 0
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name != '*':
                    names.add((alias.asname or alias.name).split('.')[0])
        elif isinstance(node, ast.ExceptHandler) and node.name:
            names.add(node.name)
        elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
            names.add(node.name)    # match statement captures: case x, case [*x]
        elif isinstance(node, ast.MatchMapping) and node.rest:
            names.add(node.rest)    # case {**x}
    return sorted(names)


def _tail_value(statement):
    """
    The result of a query that ends with a statement instead of an
    expression: the target of a final assignment (x = ..., x += ...,
    d["k"] = ..., x: int = ...), read back after the query runs, so `x += 5`
    gives the new value. None (null) for any other statement (for, if, import,
    del, ...). Returns an expression node.
    """
    target = None
    if isinstance(statement, ast.Assign):
        target = statement.targets[0]
    elif isinstance(statement, ast.AugAssign) or (isinstance(statement, ast.AnnAssign) and statement.value):
        target = statement.target

    if target is None:
        return ast.copy_location(ast.Constant(value=None), statement)

    target = copy.deepcopy(target)
    for node in ast.walk(target):
        if hasattr(node, 'ctx'):
            node.ctx = ast.Load()
    return target


def _parse_query(query):
    """
    Parse the user's query. The whole query may be indented, e.g. to line up
    with the shell script it is in.

    An indented query is parsed as the body of an `if` block, instead of
    removing the indentation from the text, so multi-line strings in the query
    are not changed. This is only tried if the query doesn't parse as it is.
    Line numbers always match the query as the user typed it.
    """
    try:
        return ast.parse(query, mode='exec')
    except SyntaxError:
        # find the first line with code: a line may also have only a backslash
        first = next((line for line in query.split('\n')
                      if line.strip() not in ('', '\\') and not line.strip().startswith('#')), '')
        if not first.startswith((' ', '\t')):
            raise

        try:
            block = ast.parse('if True:\n' + query, mode='exec')
        except SyntaxError as e:
            # don't count the added line, also in messages like "'(' on line 2"
            e.msg = re.sub(r'\bon line (\d+)', lambda m: f'on line {int(m[1]) - 1}', e.msg)
            if e.lineno:
                e.lineno -= 1
            if e.end_lineno:
                e.end_lineno -= 1
            raise e from None

        if len(block.body) > 1 or block.body[0].orelse:
            raise    # a later line is indented less than the first one

    return ast.Module(body=[ast.increment_lineno(node, -1) for node in block.body[0].body],
                      type_ignores=[])


def _compile_query(query):
    """
    Compile the user's query.

    Returns (code, last_expression). A query without top-level return, yield or
    yield from runs as before: `code` is exec'd in the scope and
    `last_expression` is eval'd for the result. If the query ends with an
    expression, `code` is the query without it and `last_expression` is that
    expression. If it ends with a statement, `code` is the whole query and
    `last_expression` comes from _tail_value().

    A query that uses them is wrapped in a function named "_jello_function"
    (`last_expression` is None): exec `code` in the scope, then call the
    function from the scope. The last statement, if an expression, is turned
    into a return statement; another final statement is followed by a return
    of its _tail_value(). If the function is a generator that value is the
    StopIteration value and is discarded. `from module import *` is only
    allowed at module level, so top-level star imports are moved out of the
    function, ahead of it. The function declares every name
    the query assigns as global, so the query sees the scope the same way an
    unwrapped query does (e.g. `_ = _.foo` still works).
    """
    obj = _parse_query(query)
    body = obj.body
    if len(body) < 1:
        raise ValueError('No query found.')

    if not _needs_function(body):
        if isinstance(body[-1], ast.Expr):
            last = ast.Expression(body.pop().value)
        else:
            last = ast.Expression(_tail_value(body[-1]))
        ast.fix_missing_locations(last)
        return (compile(obj, '<string>', mode='exec'),
                compile(last, '<string>', mode='eval'))

    last_statement = body[-1]
    if isinstance(last_statement, ast.Expr):
        body[-1] = ast.Return(value=last_statement.value)
        ast.copy_location(body[-1], last_statement)
    elif not isinstance(last_statement, ast.Return):
        body.append(ast.copy_location(ast.Return(value=_tail_value(last_statement)), last_statement))

    star_imports = [node for node in body
                    if isinstance(node, ast.ImportFrom) and any(alias.name == '*' for alias in node.names)]
    body = [node for node in body if node not in star_imports]

    names = _prepare_query_globals(body)
    if names:
        global_stmt = ast.Global(names=names)
        ast.copy_location(global_stmt, body[0])
        body.insert(0, global_stmt)

    function_fields = dict(
        name='_jello_function',
        args=ast.arguments(posonlyargs=[], args=[], vararg=None, kwonlyargs=[],
                           kw_defaults=[], kwarg=None, defaults=[]),
        body=body,
        decorator_list=[],
        returns=None,
        type_comment=None
    )
    if 'type_params' in ast.FunctionDef._fields:    # Python 3.12+
        function_fields['type_params'] = []
    function_def = ast.FunctionDef(**function_fields)
    ast.copy_location(function_def, body[0])
    module = ast.Module(body=star_imports + [function_def], type_ignores=[])
    ast.fix_missing_locations(module)
    return compile(module, '<string>', mode='exec'), None


def fromjson(text):
    """Parse a JSON string. Dicts in the result, at any depth, have dot notation, like _ has"""
    return to_dotdict(json.loads(text))


def dig(data, *keys, default=None):
    """
    Get a nested value, e.g. dig(_, "a", 0, "b") for _.a[0].b. The result is
    default if a key or list item in the path is missing, or if a value in
    the path is not a dict or list.
    """
    for key in keys:
        if data is None or isinstance(data, (str, bytes, int, float)):
            return default
        try:
            data = data[key]
        except (KeyError, IndexError):
            return default
        except TypeError:
            # a name used on a list. Other errors are mistakes in the query,
            # e.g. using dig() on the iterator in streaming mode
            if isinstance(data, (list, tuple)):
                return default
            raise
    return data


def group_by(items, key):
    """
    Group items into a dict of lists, in the order the groups first appear. key
    is a key name, or a function that gets an item and returns its group. Items
    without the key are in the None group.
    """
    if isinstance(items, (dict, str, bytes)):
        kind = 'dict' if isinstance(items, dict) else 'string'
        raise TypeError(f'group_by() needs a list or iterator of items, not a {kind}')
    groups = DotDict()
    for item in items:
        group = key(item) if callable(key) else dig(item, key)
        if isinstance(group, (dict, list)):
            kind = 'dict' if isinstance(group, dict) else 'list'
            raise TypeError(f'group_by() can only group by single values, e.g. a string or number, not a {kind}')
        groups.setdefault(group, []).append(item)
    return groups


# names that queries and the initialization file can use without an import. The
# modules are all used by jello itself, so they don't add to the startup time.
# exit() is a builtin only if Python loads the site module, which standalone
# binaries may not do
QUERY_HELPERS = {
    'collections': collections,
    'json': json,
    'math': math,
    'os': os,
    're': re,
    'dig': dig,
    'dotdict': to_dotdict,
    'exit': sys.exit,
    'fromjson': fromjson,
    'group_by': group_by
}


def _initialize_config_and_options(_, add_to_scope):
    # read initialization file to set colors, options, and user-defined functions
    jelloconf = ''
    conf_file = ''
    jcnf_dict = {}

    if opts.initialize:
        if sys.platform.startswith('win32'):
            conf_file_dir = os.environ['APPDATA']
        else:
            conf_file_dir = os.environ["HOME"]

        try:
            conf_file = os.path.join(conf_file_dir, '.jelloconf.py')
            jelloconf = read_file(conf_file)
        except FileNotFoundError:
            raise FileNotFoundError(f'-i used and initialization file not found: {conf_file}')

        # run the .jelloconf file as a normal module that can also use the data.
        # The file name is used to tell its errors from errors in the query
        jcnf = types.ModuleType('jcnf')
        jcnf.__dict__.update(QUERY_HELPERS, _=_)
        exec(compile(jelloconf, conf_file, mode='exec'), jcnf.__dict__)
        jcnf_dict = {f: getattr(jcnf, f) for f in dir(jcnf) if not f.startswith('__')}

    warn_options = False
    warn_colors = False

    for option in [opts.compact, opts.raw, opts.lines, opts.nulls, opts.force_color, opts.mono, opts.schema, opts.types]:
        if not isinstance(option, bool) and option is not None:
            opts.compact = opts.raw = opts.lines = opts.nulls = opts.force_color = opts.mono = opts.schema = opts.types = False
            warn_options = True

    for color_config in [opts.keyname_color, opts.keyword_color, opts.number_color, opts.string_color]:
        valid_colors = ['black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'gray', 'brightblack',
                        'brightred', 'brightgreen', 'brightyellow', 'brightblue', 'brightmagenta', 'brightcyan',
                        'white']

        if color_config not in valid_colors and color_config is not None:
            opts.keyname_color = opts.keyword_color = opts.number_color = opts.string_color = None
            warn_colors = True

    if warn_options:
        warning_message([
            f'Options must be set to True or False in {conf_file}',
            'Unsetting all options.'
        ])

    if warn_colors:
        valid_colors_string = ', '.join(valid_colors)
        warning_message([
            f'Colors must be set to one of: {valid_colors_string} in {conf_file}',
            'Unsetting all colors.'
        ])

    # names from the initialization file and add_to_scope replace the ones here
    scope = {'_': _, **QUERY_HELPERS}
    scope.update(jcnf_dict)
    if add_to_scope is not None:
        scope.update(add_to_scope)
    return scope


def _convert_output(output):
    if not isinstance(output, collections.abc.Iterator):
        return _convert_single_output(output)

    def convert_lazily():
        for item in output:
            yield _convert_single_output(item)
    return convert_lazily()


def _plain(value):
    """
    A copy of the output with tuples, sets, and other types JSON can't
    represent converted (see _json_default) and NaN and Infinity as None
    (null), at any depth. Used for schema output and for output that
    contains NaN or Infinity.
    """
    try:
        return _plain_value(value)
    except RecursionError:
        raise ValueError('Circular reference detected, or the output is nested too deeply') from None


def _plain_value(value):
    value = _native(value)
    if isinstance(value, dict):
        return {k: _plain_value(v) for k, v in value.items()}

    if isinstance(value, (list, tuple, set, frozenset)):
        return [_plain_value(v) for v in value]

    if isinstance(value, float) and not math.isfinite(value):
        return None

    return value


def _convert_single_output(output):
    """
    Tuples, sets, ranges, dict views, ... in the result become lists, so -l
    and -S print one line per item, and other types JSON can't represent are
    converted (e.g. a date becomes a string, so -r prints it without
    quotes). Nested values are converted when the output is printed.
    """
    if isinstance(output, collections.abc.Iterator):
        return output

    output = _native(output)
    if isinstance(output, tuple):
        return list(output)

    if isinstance(output, float) and not math.isfinite(output):
        return None

    return output


def pyquery(data, query, add_to_scope=None):
    """Sets options and runs the user's query."""
    output = None

    # read data into '_' variable: every dict, at any depth, becomes a DotDict
    # for dot notation
    if isinstance(data, collections.abc.Iterator):
        _ = (to_dotdict(i) for i in data)
    else:
        _ = to_dotdict(data)

    scope = _initialize_config_and_options(_, add_to_scope)

    # run the query
    code, last_expression = _compile_query(query)
    exec(code, scope)
    if last_expression is None:
        output = scope['_jello_function']()
    else:
        output = eval(last_expression, scope)
    output = _convert_output(output)

    return output


if __name__ == '__main__':
    pass
