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
from keyword import iskeyword
from textwrap import TextWrapper
from jello.dotmap import DotMap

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
    dict_methods = [
        '__class__', '__class_getitem__', '__contains__', '__delattr__',
        '__delitem__', '__dir__', '__eq__', '__format__', '__ge__',
        '__getattribute__', '__getitem__', '__getstate__', '__gt__',
        '__init__', '__init_subclass__', '__ior__', '__iter__', '__le__',
        '__len__', '__lt__', '__ne__', '__new__', '__or__', '__reduce__',
        '__reduce_ex__', '__repr__', '__reversed__', '__ror__', '__setattr__',
        '__setitem__', '__sizeof__', '__str__', '__subclasshook__', 'clear',
        'copy', 'fromkeys', 'get', 'items', 'keys', 'pop', 'popitem',
        'setdefault', 'update', 'values'
    ]
    return name.isidentifier() and not iskeyword(name) and name not in dict_methods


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
        self._schema_gen(data, path=path)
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
            self._schema_line(path, json.dumps(src, ensure_ascii=False), _schema_type(src))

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

            lexer = JsonLexer()
            formatter = Terminal256Formatter(style=JelloStyle)
            return highlight(data, lexer, formatter)[0:-1]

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
        if entry is None:
            return 'null' if opts.nulls else ''

        if isinstance(entry, str):
            if opts.raw:
                # replace \n with \\n so lines with newlines literally print the \n char
                return entry.replace('\n', '\\n')
            return json.dumps(entry, ensure_ascii=False)

        return json.dumps(entry, separators=(',', ':'), ensure_ascii=False)

    def create_json(self, data):
        separators = None
        indent = 2

        if opts.compact or opts.lines:
            separators = (',', ':')
            indent = None

        if isinstance(data, dict):
            return json.dumps(data, separators=separators, indent=indent, ensure_ascii=False)

        if isinstance(data, list):
            if not opts.lines:
                return json.dumps(data, separators=separators, indent=indent, ensure_ascii=False)

            # print lines
            else:
                flat_list = ''
                for entry in data:
                    if entry is None:
                        if opts.nulls:
                            flat_list += 'null\n'
                        else:
                            flat_list += '\n'

                    elif isinstance(entry, str) and opts.raw:
                        # replace \n with \\n here so lines with newlines literally print the \n char
                        flat_list += entry.replace('\n', '\\n') + '\n'

                    else:
                        # raises TypeError for types JSON can't represent, instead of skipping them
                        flat_list += json.dumps(entry, separators=separators, ensure_ascii=False) + '\n'

                return flat_list.rstrip()

        # naked single item return case
        elif data is None:
            if opts.nulls:
                return 'null'
            else:
                return ''

        elif isinstance(data, (bool, int, float)):
            return json.dumps(data, ensure_ascii=False)

        elif isinstance(data, str):
            if opts.raw:
                # replace \n with \\n here so lines with newlines literally print the \n char
                return data.replace('\n', '\\n')
            return json.dumps(data, ensure_ascii=False)

        # only non-serializable types are left. Force an exception from json.dumps()
        else:
            json.dumps(data)
            # this code should not run, but just in case something slips by above
            raise TypeError(f'Object is not JSON serializable')

 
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
            json_dict = [json.loads(i) for i in data.splitlines() if i.strip()]
        except Exception:
            # raise original JSON exception instead of JSON Lines exception
            raise e

    return json_dict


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


def _assigned_names(body):
    """Names the query binds in its own scope (assignments, imports, defs, ...)."""
    names = set()
    for node in _top_level_nodes(body):
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            names.add(node.id)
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
    obj = ast.parse(query, mode='exec')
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

    names = _assigned_names(body)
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


def _initialize_config_and_options(_, add_to_scope):
    # read initialization file to set colors, options, and user-defined functions
    jelloconf = ''
    conf_file = ''
    jcnf_dict = {}

    if opts.initialize:
        pyquery._ = _  # allows the data to be available to the initialization file

        if sys.platform.startswith('win32'):
            conf_file_dir = os.environ['APPDATA']
        else:
            conf_file_dir = os.environ["HOME"]

        try:
            conf_file = os.path.join(conf_file_dir, '.jelloconf.py')
            jelloconf = read_file(conf_file)

            # inject the data into the initialization module
            conf_prepend = 'from jello.lib import pyquery as __q__\n'
            conf_prepend += '_ = __q__._\n'
            jelloconf = conf_prepend + jelloconf

            # create and import the modified .jelloconf file as a normal module
            jcnf = types.ModuleType('jcnf')
            exec(jelloconf, jcnf.__dict__)
            jcnf_dict = {f: getattr(jcnf, f) for f in dir(jcnf) if not f.startswith('__')}

        except FileNotFoundError:
            raise FileNotFoundError(f'-i used and initialization file not found: {conf_file}')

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

    # add any functions in initialization file to the scope
    scope = {'_': _, 'os': os}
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


def _to_plain(value):
    """
    Convert DotMaps anywhere in the output back to plain dicts, also when
    they are nested in dicts, lists or tuples the query built (#75). A DotMap
    keeps its data in an internal dict, so json.dumps() would print it as {}.
    Sets become lists (in the set's own order), since JSON has no set type.
    NaN and Infinity become None (null), since JSON has no such numbers.
    """
    if isinstance(value, DotMap):
        return {k: _to_plain(v) for k, v in value.items()}

    if isinstance(value, dict):
        return {k: _to_plain(v) for k, v in value.items()}

    if isinstance(value, (list, tuple, set, frozenset)):
        return [_to_plain(v) for v in value]

    if isinstance(value, float) and not math.isfinite(value):
        return None

    return value


def _convert_single_output(output):
    # convert output back to normal dict
    if isinstance(output, (dict, list, tuple, set, frozenset)):
        try:
            return _to_plain(output)
        except RecursionError:
            raise ValueError('Circular reference detected, or the output is nested too deeply') from None

    if isinstance(output, float) and not math.isfinite(output):
        return None

    # if DotMap returns a bound function then we know it was a reserved attribute name
    if hasattr(output, '__self__'):
        raise ValueError('Reserved key name. Use bracket notation to access this key.')

    return output


def pyquery(data, query, add_to_scope=None):
    """Sets options and runs the user's query."""
    output = None

    # read data into '_' variable
    # if data is a list of dictionaries, then need to iterate through and convert all dictionaries to DotMap
    if isinstance(data, list):
        _ = [DotMap(i, _dynamic=False, _prevent_method_masking=True) if isinstance(i, dict)
             else i for i in data]

    elif isinstance(data, dict):
        _ = DotMap(data, _dynamic=False, _prevent_method_masking=True)

    elif isinstance(data, collections.abc.Iterator):
        _ = (DotMap(i, _dynamic=False, _prevent_method_masking=True) if isinstance(i, dict)
             else i for i in data)

    else:
        _ = data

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
