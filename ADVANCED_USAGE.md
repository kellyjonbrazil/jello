# Jello Advanced Usage

## Custom Configuration File

You can use the `-i` option to initialize the `jello` environment with your own configuration file. The configuration file is Python code where you can enable/disable `jello` options, customize your colors, add `import` statements for your favorite modules, and define your own functions.

The file must be named `.jelloconf.py` and must be located in the proper directory based on the OS platform:
- Linux, Unix, macOS: `~/`
- Windows: `%appdata%/`

### Setting Options
To set `jello` options, import the `jello.lib.opts` class and set any of the following to `True` or `False`:
```python
from jello.lib import opts
opts.mono = True            # -m option
opts.compact = True         # -c option
opts.lines = True           # -l option
opts.raw = True             # -r option
opts.force_color = True     # -C option
opts.nulls = True           # -n option
opts.schema = True          # -s option
opts.types = True           # -t option
```
> Note: The `-e`, `-R`, and `-S` options can only be used on the command line, because the input is loaded before the configuration file is read.

### Setting Colors
You can customize the colors by importing the `jello.lib.opts` class and setting the following variables to one of the following string values: `'black'`, `'red'`, `'green'`, `'yellow'`, `'blue'`, `'magenta'`, `'cyan'`, `'gray'`, `'brightblack'`, `'brightred'`, `'brightgreen'`, `'brightyellow'`, `'brightblue'`, `'brightmagenta'`, `'brightcyan'`, or `'white'`.
```python
from jello.lib import opts
opts.keyname_color = 'blue'            # Key names
opts.keyword_color = 'brightblack'     # true, false, null
opts.number_color = 'magenta'          # integers, floats
opts.string_color = 'green'            # strings
```
> Note: Any colors set via the `JELLO_COLORS` environment variable will take precedence over any color values set in the `.jelloconf.py` configuration file

### Importing Modules
To import a module (e.g. `glom`) during initialization, just add the `import` statement to your `.jelloconf.py` file:
```python
from glom import *
```
Then you can use `glom` in your `jello` filters without importing:
```bash
jc -a | jello -i 'glom(_, "parsers.0.name")'

"acpi"
```

### Adding Functions
You can also add functions to your configuration file. For example, you could simplify `glom` use by adding the following function to `.jelloconf.py`:
```python
def g(query):
    import glom
    return glom.glom(_, query)
```

Then you can use the following syntax to filter the JSON data:
```bash
jc -a | jello -i 'g("parsers.1.compatible")'

[
  "darwin"
]
```

Or you can predefine often-used queries by defining them as functions in `.jelloconf.py`:
```python
def darwin_compatible():
    result = []
    for entry in _.parsers:
        if "darwin" in entry.compatible:
            result.append(entry.name)
    return result
```

Then you can use the predefined query like so:
```bash
jc -a | jello -i 'darwin_compatible()'

[
  "airport",
  "airport_s",
  "ansible_list_tags",
  "apachectl",
  ...
]
```

The [helper functions](https://github.com/kellyjonbrazil/jello/blob/master/README.md#helper-functions), such as `dig()` and `group_by()`, can be used here too. Use `dotdict()` on a dict or list a function returns to give it dot notation. No import is needed:
```python
def summary():
    return dotdict({"name": _.name, "parsers": {"count": len(_.parsers)}})
```

```bash
jc -a | jello -i 'summary().parsers.count'

263
```

Tip: Add the following to your `.jelloconf.py` file to print a message to STDERR when the file is used:
```python
import sys
print('Running initialization file', file=sys.stderr)
```

## Setting Custom Colors via Environment Variable
You can also set colors with the `JELLO_COLORS` environment variable. It takes precedence over the colors in the `.jelloconf.py` file. The value is four comma-separated colors:
```
JELLO_COLORS=<keyname_color>,<keyword_color>,<number_color>,<string_color>
```
Use any of the colors listed in [Setting Colors](#setting-colors), or `default`.

For example, to set the default colors:
```
JELLO_COLORS=blue,brightblack,magenta,green
```
To change only one color, use `default` for the others:
```
JELLO_COLORS=default,default,red,default
```
