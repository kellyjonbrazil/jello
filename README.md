# jello
[![Pypi](https://img.shields.io/pypi/v/jello.svg)](https://pypi.org/project/jello/)

Filter JSON and JSON Lines data with Python syntax

> New to streaming mode? See the [Streaming with Jello](https://blog.kellybrazil.com/2026/12/01/streaming-with-jello-part-1/) tutorial.
>
> Built on `jello`:
> - [Jello Explorer](https://github.com/kellyjonbrazil/jellex) (`jellex`), an interactive TUI that shows your filter results, and any errors, in real time
> - `jello` [web demo](https://jello-web.onrender.com)

`jello` is similar to `jq` in that it processes JSON and JSON Lines data except `jello` uses standard Python dict and list syntax.

JSON or JSON Lines can be piped into `jello` via STDIN or loaded from files. JSON Lines, or several JSON values in a row, are automatically slurped into a list. Once loaded, the data is available as a Python list or dictionary named `_`. Results can be output as JSON, JSON Lines, bash array lines, or a grep-able schema. Large or never-ending JSON Lines input can be processed one line at a time in [streaming mode](#streaming-json-lines) (`-S`).

For more information on the motivations for this project, see my [blog post](https://blog.kellybrazil.com/2020/03/25/jello-the-jq-alternative-for-pythonistas/).

## Install
You can install `jello` with `pip`, from an OS package repository, or by downloading a binary or Windows MSI installer.

### Pip (macOS, Linux, Unix, Windows)
`pip` works on every platform and always has the latest version from [PyPI](https://pypi.org/project/jello/):

```bash
pip3 install jello
```

> Note: `jello` supports the Python versions that are still maintained by the Python project (see [Status of Python versions](https://devguide.python.org/versions/)). Version 2.0.0 and later require Python 3.11 or later. On older Python versions, `pip` installs the last compatible release, `jello` 1.6.1, which needs Python 3.6 or later.

### Packages and Binaries

| OS                    | Command                  |
|-----------------------|--------------------------|
| Debian/Ubuntu Linux   | `apt-get install jello`  |
| Fedora Linux          | `dnf install jello`      |
| Arch Linux            | `pacman -S jello`        |
| macOS                 | `brew install jello`     |

> For more OS packages, see https://repology.org/project/jello/versions.

See [Releases](https://github.com/kellyjonbrazil/jello/releases) on GitHub for MSI packages and binaries.

## Usage
```
cat data.json | jello [OPTIONS] [QUERY | -q <query_file>]

jello [OPTIONS] [QUERY | -q <query_file>] [-f <input_files>]
```
`QUERY` can be almost any valid Python code. It can also be loaded from a file with `-q`. If there is no query, the JSON input is pretty printed.

In the query, `_` is the input data as a Python dict or list. Use dot notation or Python bracket notation to access keys.

A simple query:
```bash
cat data.json | jello _.foo
```
or
```bash
jello _.foo -f data.json
```
or
```bash
jello '_["foo"]' -f data.json
```

A multi-line query can be indented as a whole, for example to line up with the shell script it is in (see [Queries in Shell Scripts](#queries-in-shell-scripts)).

> Note: Keys with the same name as a dict method must use bracket notation, e.g. `_.foo["get"]` instead of `_.foo.get`.

> Security note: A query is Python code, and `jello` runs it with the full power of Python: it can import modules, read and write files, and run other programs. The same goes for the `.jelloconf.py` file. Treat a query like any Python script, and don't run queries from untrusted sources. The input data itself is only parsed as JSON (or read as text with `-R`), never run as code.

### Options
| Short | Long | Description |
|-------|------|-------------|
| `-c` | `--compact` | Compact print JSON output instead of pretty printing |
| `-C` | `--force-color` | Force color output even when using pipes (overrides `-m` and the `NO_COLOR` env variable) |
| `-e` | `--empty` | Empty data (don't process data from STDIN or file): `_` is an empty dict (an empty iterator with `-S`, an empty string with `-R`) |
| `-f` | `--file` | Load input data from JSON file or JSON Lines files (must be the final option, if used) |
| `-i` | `--initialize` | Initialize environment with a custom config file |
| `-l` | `--lines` | Lines output (suitable for bash array assignment). A generator result is printed as it is produced |
| `-m` | `--monochrome` | Monochrome output |
| `-n` | `--nulls` | Print selected `null` values |
| `-q` | `--query-file` | Load query from a file |
| `-r` | `--raw` | Raw output of selected strings (no quotes) |
| `-R` | `--raw-input` | Raw string input (don't auto convert input to dict/list). With `-S`, each line is a string |
| `-s` | `--schema` | Print the JSON schema in grep-able format |
| `-S` | `--stream` | Streaming mode: read JSON Lines one value at a time and print results as JSON Lines as they are produced (see [Streaming JSON Lines](#streaming-json-lines)) |
| `-t` | `--types` | Print type annotations in schema view |
| `-h` | `--help` | Help |
| `-v` | `--version` | Version info |

The file options can also be written as `--query-file=<query_file>` and `--file=<input_file>`. `--file=` takes one file, can be repeated, and does not need to be the final option.

### Query Output
The output is the value of the last line of the query. If the last line is an assignment, such as `x = 5` or `total += 1`, the output is the assigned variable. If it is another statement, such as a `for` loop or an `import`, the output is `null`.

Values that JSON has no type for are converted when they are printed:

| Python value | JSON output |
|--------------|-------------|
| Tuples, sets, ranges, `deque`, dict views (`_.keys()`), generators, `map()`, and other iterators | Array |
| `ChainMap` and other mappings, dataclasses | Object |
| Dates and times | ISO 8601 string |
| `timedelta` | Total seconds |
| `Decimal`, `Fraction`, numpy integers and floats | Number |
| numpy booleans | Boolean |
| `bytes` (UTF-8 text), `complex`, `UUID`, `Path`, IP addresses | String |
| `Enum` | Its value |
| NaN, Infinity | `null` |
| Any other object | Its `repr()` string, e.g. `"<re.Match object; span=(0, 1), match='a'>"` |

### Simple Examples
`jello` pretty prints the JSON if there are no options or query:
```bash
echo '{"foo":"bar","baz":[1,2,3]}' | jello

{
  "foo": "bar",
  "baz": [
    1,
    2,
    3
  ]
}
```

If you prefer compact output, use the `-c` option:
```bash
echo '{"foo":"bar","baz":[1,2,3]}' | jello -c

{"foo":"bar","baz":[1,2,3]}
```

Use the `-l` option to convert lists/arrays into lines:
```bash
echo '{"foo":"bar","baz":[1,2,3]}' | jello -l _.baz

1
2
3
```

The `-l` option also allows you to create [JSON Lines](https://jsonlines.org/):
```bash
echo '[{"foo":"bar","baz":[1,2,3]},{"fiz":"boo","buz":[4,5,6]}]' | jello -l

{"foo":"bar","baz":[1,2,3]}
{"fiz":"boo","buz":[4,5,6]}
```

You can print a grep-able schema by using the `-s` option:
```bash
echo '{"foo":"bar","baz":[1,2,3]}' | jello -s

_ = {};
_.foo = "bar";
_.baz = [];
_.baz[0] = 1;
_.baz[1] = 2;
_.baz[2] = 3;
```

### Assigning Results to a Bash Array

Use the `-l` option to print each item of an array on its own line, so the result can be assigned to a bash array. Add `-r` to remove the quotation marks around strings. `null` values are printed as blank lines unless you use the `-n` option. An empty array prints nothing, so the bash array is empty too.

Bash array (Bash 4+):
```bash
mapfile -t variable < <(cat data.json | jello -rl _.foo)
```

Bash array (older versions of Bash):
```bash
variable=()
while read -r value; do
    variable+=("$value")
done < <(cat data.json | jello -rl _.foo)
```

For a single value, a regular variable is enough:
```bash
variable=$(cat data.json | jello -r _.foo)
```

## Streaming JSON Lines

Normally `jello` reads all of the input before running the query. With the `-S` option, `jello` runs in streaming mode: JSON Lines input from STDIN or `-f` files is read one line at a time, and `_` is an iterator over the input values instead of a list. Each item of a list or iterator result is printed as a line as soon as it is produced, in the same format as `-l`. This keeps memory use low for large files and works with never-ending input like `tail -f`.

Given `hosts.jsonl`:
```
{"name":"web1","status":"up","cpu":12}
{"name":"db1","status":"down","cpu":0}
{"name":"web2","status":"up","cpu":87}
```

With no query, each value is printed back out:
```bash
cat hosts.jsonl | jello -S

{"name":"web1","status":"up","cpu":12}
{"name":"db1","status":"down","cpu":0}
{"name":"web2","status":"up","cpu":87}
```

Since `_` is an iterator, loop over it with a generator expression:
```bash
cat hosts.jsonl | jello -S '(x.name for x in _ if x.status == "up")'

"web1"
"web2"
```

or with a `for` loop that uses `yield` to output each result:
```bash
cat hosts.jsonl | jello -S '
for host in _:
    if host.cpu > 50:
        yield {"name": host.name, "alert": "high cpu"}'

{"name":"web2","alert":"high cpu"}
```

A result that is not a list or iterator is printed once:
```bash
cat hosts.jsonl | jello -S '{"up": sum(1 for x in _ if x.status == "up")}'

{"up":2}
```

Streaming output is always compact (one value per line). The `-r` and `-n` options work as they do with `-l`, and `-s` prints the same schema as it would for the whole list (`_[0]`, `_[1]`, etc.), one item at a time.

With `-R`, each input line is a string instead of being parsed as JSON (without its line ending; blank lines are kept). This turns `jello` into a line-by-line text processor, for example to convert log lines to JSON Lines:
```bash
cat access.log | jello -SR '
for line in _:
    method, path, code = line.split()
    if int(code) >= 400:
        yield {"method": method, "path": path, "code": int(code)}'

{"method":"POST","path":"/login","code":500}
{"method":"GET","path":"/missing","code":404}
```

> Note: Queries written for a dict or list, like `_.name` or `_[0]`, do not work in streaming mode because `_` is an iterator. `jello` prints a hint when this happens.

### Using `yield` and `return` in Queries

Any query, with or without `-S`, can use `yield` to output values one at a time, or `return` to output a value early. Without `-S` or `-l`, the yielded values are printed as a JSON array:
```bash
echo '{"foo":"bar","baz":[1,2,3]}' | jello -c '
for n in _.baz:
    yield n * 10'

[10,20,30]
```

With `-l` they are printed as lines as they are produced:
```bash
echo '{"foo":"bar","baz":[1,2,3]}' | jello -l '
for n in _.baz:
    yield n * 10'

10
20
30
```

## Helper Functions
These functions can be used in any query, and in [`.jelloconf.py`](#advanced-usage):

| Function | Description |
|----------|-------------|
| `dig(data, key, ...)` | [Get a nested value](#values-that-may-be-missing), or `None` if any part of the path is missing |
| `dotdict(data)` | [Add dot notation](#dot-notation-for-your-own-data) to a dict or list created in the query |
| `fromjson(string)` | [Parse a JSON string](#json-inside-strings) |
| `group_by(items, key)` | [Group items](#grouping) into a dict of lists |

The `collections`, `json`, `math`, `os`, and `re` modules can also be used without importing them:
```bash
cat hosts.jsonl | jello -c '[x.name for x in _ if re.search("^web", x.name)]'

["web1","web2"]
```

If you use one of these names for something else in a query or in `.jelloconf.py`, yours is used instead.

### Values That May Be Missing
`_.address.city` is an error if there is no `address`. Use `dig()` to get `None` instead. Give it each step of the path: a name for a dict key, or a number for a list item:

```bash
cat people.json

[
  {"name": "joe", "address": {"city": "Reno"}},
  {"name": "ann"}
]
```
```bash
cat people.json | jello -c '[dig(x, "address", "city") for x in _]'

["Reno",null]
```

To get something other than `None`, add a default, e.g. `dig(x, "address", "city", default="unknown")`.

### Grouping
`group_by()` groups the items of a list or iterator by the value of a key. For example, with [hosts.jsonl](#streaming-json-lines):

```bash
cat hosts.jsonl | jello -c '
{status: [x.name for x in hosts] for status, hosts in group_by(_, "status").items()}'

{"up":["web1","web2"],"down":["db1"]}
```

The groups are in the order they first appear, and each one is a list of the original items. Items without the key are in the `None` group. To group by anything else, use a function, e.g. `group_by(_, lambda x: x.name[:3])`.

> Note: `group_by()` keeps all of the items in memory and returns when the input ends, even with `-S`.

To count items, use `Counter` instead. It only keeps the counts, so it works well with large files in [streaming mode](#streaming-json-lines):

```bash
cat hosts.jsonl | jello -S 'collections.Counter(x.status for x in _)'

{"up":2,"down":1}
```

### Dot Notation for Your Own Data
The data in `_` supports dot notation, but dicts created in the query do not. Use `dotdict()` to add it, e.g. `dotdict(yaml.safe_load(_))` in the [YAML example](#non-json-data-input-yaml-csv-etc) below.

`dotdict()` returns a copy of a dict or list, with dot notation at every level. Convert other types to a list first, e.g. `dotdict(list(csv.DictReader(...)))`.

### JSON Inside Strings
Some JSON has values that are strings containing more JSON. For example, AWS Secrets Manager returns secrets this way:

```bash
cat secret.json

{
  "Name": "prod/db",
  "SecretString": "{\"username\":\"app\",\"host\":\"db.example.com\",\"port\":5432}"
}
```

Use `fromjson()` to parse the string. The result has dot notation, like `_`:

```bash
cat secret.json | jello -r '
db = fromjson(_.SecretString)
f"{db.username}@{db.host}:{db.port}"'

app@db.example.com:5432
```

It also works with `-R`, for example when log lines have JSON after a prefix:

```bash
cat app.log

INFO {"msg":"started","port":8080}
WARN {"msg":"disk almost full","free":"5%"}
```
```bash
cat app.log | jello -SRr '(fromjson(line.split(" ", 1)[1]).msg for line in _)'

started
disk almost full
```

## Non-JSON Data Input (YAML, CSV, etc.)
Use the `-R` (raw string input) option to work with other types of data. For example, to read YAML, load the input string with the `yaml` library:

```bash
$ cat values.yaml

var1: value1
var2: value2
var3: value3

$ jello -Rr '
import yaml
_ = dotdict(yaml.safe_load(_))
_.var2' -f values.yaml

value2
```

## Colors
Set the [`NO_COLOR`](https://no-color.org/) environment variable to any non-empty value to disable color output. The `-C` option forces color output, and overrides both `NO_COLOR` and the `-m` option.

To change the colors, set the `JELLO_COLORS` environment variable (see [Setting Custom Colors](https://github.com/kellyjonbrazil/jello/blob/master/ADVANCED_USAGE.md#setting-custom-colors-via-environment-variable)).

## Advanced Usage
With a `.jelloconf.py` file you can set default options and colors, import modules, and define your own functions for use in queries. See [Advanced Usage](https://github.com/kellyjonbrazil/jello/blob/master/ADVANCED_USAGE.md).

## Examples
### Printing the Grep-able Schema
```bash
jc -a | jello -s

_ = {};
_.name = "jc";
_.version = "1.27.1";
_.description = "JSON Convert";
...
_.parsers = [];
_.parsers[0] = {};
_.parsers[0].name = "acpi";
_.parsers[0].argument = "--acpi";
...
```

### Printing the Grep-able Schema with Type Annotations
This is useful for finding values by type:
```bash
jc dig example.com | jello -st

_ = [];                                                             //   (array)
_[0] = {};                                                          //  (object)
_[0].id = 23819;                                                    //  (number)
_[0].opcode = "QUERY";                                              //  (string)
_[0].status = "NOERROR";                                            //  (string)
_[0].flags = [];                                                    //   (array)
_[0].flags[0] = "qr";                                               //  (string)
...
_[0].question = {};                                                 //  (object)
_[0].question.name = "example.com.";                                //  (string)
_[0].question["class"] = "IN";                                      //  (string)
...
_[0].when_epoch = 1638207671;                                       //  (number)
_[0].when_epoch_utc = null;                                         //    (null)
```

### Printing the Structure of the JSON
```bash
jc dig example.com | jello -st | grep '(object)\|(array)'

_ = [];                                                             //   (array)
_[0] = {};                                                          //  (object)
_[0].flags = [];                                                    //   (array)
_[0].opt_pseudosection = {};                                        //  (object)
_[0].opt_pseudosection.edns = {};                                   //  (object)
_[0].opt_pseudosection.edns.flags = [];                             //   (array)
_[0].question = {};                                                 //  (object)
_[0].answer = [];                                                   //   (array)
_[0].answer[0] = {};                                                //  (object)
```

### Lambda Functions and Math
```bash
echo '{"t1":-30, "t2":-20, "t3":-10, "t4":0}' | jello '
keys = _.keys()
vals = _.values()
cel = list(map(lambda x: (float(5)/9)*(x-32), vals))
dict(zip(keys, cel))'

{
  "t1": -34.44444444444444,
  "t2": -28.88888888888889,
  "t3": -23.333333333333336,
  "t4": -17.77777777777778
}
```

```bash
jc -a | jello 'len([entry for entry in _.parsers if "darwin" in entry.compatible])'

133
```

### For Loops
Output as a JSON array:
```bash
jc -a | jello '
result = []
for entry in _.parsers:
  if "darwin" in entry.compatible:
    result.append(entry.name)
result'

[
  "airport",
  "airport_s",
  "ansible_list_tags",
  "apachectl",
  "arp",
  ...
]
```

Output as a bash array:
```bash
jc -a | jello -rl '
result = []
for entry in _.parsers:
  if "darwin" in entry.compatible:
    result.append(entry.name)
result'

airport
airport_s
ansible_list_tags
apachectl
arp
...
```

### List and Dictionary Comprehension
Output as a JSON array:
```bash
jc -a | jello '[entry.name for entry in _.parsers if "darwin" in entry.compatible]'

[
  "airport",
  "airport_s",
  "ansible_list_tags",
  "apachectl",
  "arp",
  ...
]
```

Output as a bash array:
```bash
jc -a | jello -rl '[entry.name for entry in _.parsers if "darwin" in entry.compatible]'

airport
airport_s
ansible_list_tags
apachectl
arp
...
```

### Queries in Shell Scripts
A multi-line query can be indented to line up with the script it is in. Given the `hosts.jsonl` file from [Streaming JSON Lines](#streaming-json-lines):
```bash
for status in up down; do
    cat hosts.jsonl | STATUS="$status" jello -r '
        status = os.environ["STATUS"]
        names = [x.name for x in _ if x.status == status]
        f"{status}: " + ", ".join(names)
    '
done

up: web1, web2
down: db1
```

> Note: This needs `jello` 2.2.0 or later. In earlier versions, the query must start at the beginning of the line.

### Expressions and Environment Variables
```bash
echo '{"login_name": "joeuser"}' | jello 'os.getenv("LOGNAME") == _.login_name'

true
```

Environment variables are also a safe way to use shell variables in a query. The value can contain quotes or any other characters, because it never becomes part of the query's code. Set the variable in front of `jello`:
```bash
note='Replace the 15" monitor'
echo '{"host":"web1"}' | NOTE="$note" jello '{"host": _.host, "note": os.environ["NOTE"]}'

{
  "host": "web1",
  "note": "Replace the 15\" monitor"
}
```

> Note: Environment variables are always strings. Convert them to compare numbers, e.g. `_.used > int(os.environ["MAX"])`.

### Setting the Exit Code
Use `exit()` to set the exit code of `jello`, for example to test a value in a shell script. Nothing is printed:
```bash
if echo '{"status":"up"}' | jello 'exit(0 if _.status == "up" else 1)'; then
    echo "The server is up"
fi

The server is up
```

> Note: The exit code is also 1 if there is an error, e.g. if the input is not valid JSON. Use another number, such as `exit(3)`, to tell them apart.

### Using 3rd Party Modules
You can import and use your favorite modules to manipulate the data. For example, using `glom`:
```bash
jc -a | jello '
from glom import *
glom(_, ("parsers", ["name"]))'

[
  "acpi",
  "airport",
  "airport_s",
  "amixer",
  ...
]
```

### Advanced JSON Manipulation
This example uses the Twitter dataset from the Programming Historian lesson [Reshaping JSON with jq](https://programminghistorian.org/en/lessons/json-and-jq) ([download](https://programminghistorian.org/assets/json-and-jq/jq_twitter.json)). Under **Grouping and Counting**, the lesson builds this table with an advanced `jq` filter:

> "We can now create a table of users. Let’s create a table with columns for the user id, user name, followers count, and a column of their tweet ids separated by a semicolon."

Here is a simple solution using `jello`:
```bash
cat jq_twitter.json | jello -l '
user_ids = set()
for tweet in _:
    user_ids.add(tweet.user.id)
result = []
for user in user_ids:
    user_profile = dotdict({})
    tweet_ids = []
    for tweet in _:
        if tweet.user.id == user:
            user_profile.user_id = user
            user_profile.user_name = tweet.user.screen_name
            user_profile.user_followers = tweet.user.followers_count
            tweet_ids.append(str(tweet.id))
    user_profile.tweet_ids = ";".join(tweet_ids)
    result.append(user_profile)
result'

...
{"user_id":2696111005,"user_name":"EGEVER142","user_followers":1433,"tweet_ids":"619172303654518784"}
{"user_id":42226593,"user_name":"shirleycolleen","user_followers":2114,"tweet_ids":"619172281294655488;619172179960328192"}
{"user_id":106948003,"user_name":"MrKneeGrow","user_followers":172,"tweet_ids":"501064228627705857"}
{"user_id":18270633,"user_name":"ahhthatswhy","user_followers":559,"tweet_ids":"501064204661850113"}
{"user_id":14331818,"user_name":"edsu","user_followers":4220,"tweet_ids":"615973042443956225;618602288781860864"}
{"user_id":2569107372,"user_name":"SlavinOleg","user_followers":35,"tweet_ids":"501064198973960192;501064202794971136;501064214467731457;501064215759568897;501064220121632768"}
{"user_id":22668719,"user_name":"nodehyena","user_followers":294,"tweet_ids":"501064222772445187"}
...
```

Here is a more compact version that uses `group_by()`, so it only loops over the tweets once. It prints the same users, in the order they first appear:
```bash
cat jq_twitter.json | jello -l '
[{
    "user_id": user,
    "user_name": tweets[-1].user.screen_name,
    "user_followers": tweets[-1].user.followers_count,
    "tweet_ids": ";".join(str(t.id) for t in tweets)
} for user, tweets in group_by(_, lambda t: t.user.id).items()]'
```
