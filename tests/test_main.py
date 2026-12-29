#!/usr/bin/env python3

import builtins
import os
import re
import subprocess
import sys
import types
import io
import contextlib
import copy
import json
import tempfile
import unittest
from unittest import mock
from unittest.mock import patch
import jello.cli
from jello.lib import opts


THIS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(THIS_DIR)


class MyTests(unittest.TestCase):

    def setUp(self):
        # initialize options
        opts.initialize = None
        opts.version_info = None
        opts.helpme = None
        opts.compact = None
        opts.nulls = None
        opts.empty = None
        opts.raw = None
        opts.lines = None
        opts.force_color = None
        opts.mono = None
        opts.schema = None
        opts.types = None
        opts.keyname_color = None
        opts.keyword_color = None
        opts.number_color = None
        opts.string_color = None
        opts.raw_input = None
        opts.stream = None

        self.jc_a_output = '''{"name": "jc", "version": "1.9.3", "description": "jc cli output JSON conversion tool", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "parser_count": 50, "parsers": [{"name": "airport", "argument": "--airport", "version": "1.0", "description": "airport -I command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["darwin"], "magic_commands": ["airport -I"]}, {"name": "airport_s", "argument": "--airport-s", "version": "1.0", "description": "airport -s command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["darwin"], "magic_commands": ["airport -s"]}, {"name": "arp", "argument": "--arp", "version": "1.2", "description": "arp command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "aix", "freebsd", "darwin"], "magic_commands": ["arp"]}, {"name": "blkid", "argument": "--blkid", "version": "1.0", "description": "blkid command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["blkid"]}, {"name": "crontab", "argument": "--crontab", "version": "1.1", "description": "crontab command and file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"], "magic_commands": ["crontab"]}, {"name": "crontab_u", "argument": "--crontab-u", "version": "1.0", "description": "crontab file parser with user support", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"]}, {"name": "csv", "argument": "--csv", "version": "1.0", "description": "CSV file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "details": "Using the python standard csv library", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"]}, {"name": "df", "argument": "--df", "version": "1.1", "description": "df command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin"], "magic_commands": ["df"]}, {"name": "dig", "argument": "--dig", "version": "1.1", "description": "dig command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "aix", "freebsd", "darwin"], "magic_commands": ["dig"]}, {"name": "du", "argument": "--du", "version": "1.1", "description": "du command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"], "magic_commands": ["du"]}, {"name": "env", "argument": "--env", "version": "1.1", "description": "env command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"], "magic_commands": ["env"]}, {"name": "file", "argument": "--file", "version": "1.1", "description": "file command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "aix", "freebsd", "darwin"], "magic_commands": ["file"]}, {"name": "free", "argument": "--free", "version": "1.0", "description": "free command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["free"]}, {"name": "fstab", "argument": "--fstab", "version": "1.0", "description": "fstab file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"]}, {"name": "group", "argument": "--group", "version": "1.0", "description": "/etc/group file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"]}, {"name": "gshadow", "argument": "--gshadow", "version": "1.0", "description": "/etc/gshadow file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "aix", "freebsd"]}, {"name": "history", "argument": "--history", "version": "1.2", "description": "history command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "details": "Optimizations by https://github.com/philippeitis", "compatible": ["linux", "darwin", "cygwin", "aix", "freebsd"]}, {"name": "hosts", "argument": "--hosts", "version": "1.0", "description": "/etc/hosts file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"]}, {"name": "id", "argument": "--id", "version": "1.0", "description": "id command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"], "magic_commands": ["id"]}, {"name": "ifconfig", "argument": "--ifconfig", "version": "1.5", "description": "ifconfig command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "details": "Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser", "compatible": ["linux", "aix", "freebsd", "darwin"], "magic_commands": ["ifconfig"]}, {"name": "ini", "argument": "--ini", "version": "1.0", "description": "INI file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "details": "Using configparser from the standard library", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"]}, {"name": "iptables", "argument": "--iptables", "version": "1.1", "description": "iptables command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["iptables"]}, {"name": "jobs", "argument": "--jobs", "version": "1.0", "description": "jobs command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "aix", "freebsd"], "magic_commands": ["jobs"]}, {"name": "last", "argument": "--last", "version": "1.0", "description": "last and lastb command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"], "magic_commands": ["last", "lastb"]}, {"name": "ls", "argument": "--ls", "version": "1.3", "description": "ls command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "aix", "freebsd"], "magic_commands": ["ls"]}, {"name": "lsblk", "argument": "--lsblk", "version": "1.3", "description": "lsblk command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["lsblk"]}, {"name": "lsmod", "argument": "--lsmod", "version": "1.1", "description": "lsmod command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["lsmod"]}, {"name": "lsof", "argument": "--lsof", "version": "1.0", "description": "lsof command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["lsof"]}, {"name": "mount", "argument": "--mount", "version": "1.1", "description": "mount command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin"], "magic_commands": ["mount"]}, {"name": "netstat", "argument": "--netstat", "version": "1.2", "description": "netstat command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["netstat"]}, {"name": "ntpq", "argument": "--ntpq", "version": "1.0", "description": "ntpq -p command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["ntpq"]}, {"name": "passwd", "argument": "--passwd", "version": "1.0", "description": "/etc/passwd file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"]}, {"name": "pip_list", "argument": "--pip-list", "version": "1.0", "description": "pip list command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"], "magic_commands": ["pip list", "pip3 list"]}, {"name": "pip_show", "argument": "--pip-show", "version": "1.0", "description": "pip show command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"], "magic_commands": ["pip show", "pip3 show"]}, {"name": "ps", "argument": "--ps", "version": "1.1", "description": "ps command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "aix", "freebsd"], "magic_commands": ["ps"]}, {"name": "route", "argument": "--route", "version": "1.0", "description": "route command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["route"]}, {"name": "shadow", "argument": "--shadow", "version": "1.0", "description": "/etc/shadow file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "aix", "freebsd"]}, {"name": "ss", "argument": "--ss", "version": "1.0", "description": "ss command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["ss"]}, {"name": "stat", "argument": "--stat", "version": "1.0", "description": "stat command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["stat"]}, {"name": "systemctl", "argument": "--systemctl", "version": "1.0", "description": "systemctl command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["systemctl"]}, {"name": "systemctl_lj", "argument": "--systemctl-lj", "version": "1.0", "description": "systemctl list-jobs command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["systemctl list-jobs"]}, {"name": "systemctl_ls", "argument": "--systemctl-ls", "version": "1.0", "description": "systemctl list-sockets command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["systemctl list-sockets"]}, {"name": "systemctl_luf", "argument": "--systemctl-luf", "version": "1.0", "description": "systemctl list-unit-files command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["systemctl list-unit-files"]}, {"name": "timedatectl", "argument": "--timedatectl", "version": "1.0", "description": "timedatectl status command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux"], "magic_commands": ["timedatectl", "timedatectl status"]}, {"name": "uname", "argument": "--uname", "version": "1.1", "description": "uname -a command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin"], "magic_commands": ["uname"]}, {"name": "uptime", "argument": "--uptime", "version": "1.0", "description": "uptime command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "aix", "freebsd"], "magic_commands": ["uptime"]}, {"name": "w", "argument": "--w", "version": "1.0", "description": "w command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "aix", "freebsd"], "magic_commands": ["w"]}, {"name": "who", "argument": "--who", "version": "1.0", "description": "who command parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "compatible": ["linux", "darwin", "cygwin", "aix", "freebsd"], "magic_commands": ["who"]}, {"name": "xml", "argument": "--xml", "version": "1.0", "description": "XML file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "details": "Using the xmltodict library at https://github.com/martinblech/xmltodict", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"]}, {"name": "yaml", "argument": "--yaml", "version": "1.0", "description": "YAML file parser", "author": "Kelly Brazil", "author_email": "kellyjonbrazil@gmail.com", "details": "Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml", "compatible": ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"]}]}'''

        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/twitterdata.jlines'), 'r', encoding='utf-8') as f:
            self.twitterdata = f.read()

        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/twitterdata.json'), 'r', encoding='utf-8') as f:
            self.twitterdata_output = f.read()

        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/twitter-table-output.jlines'), 'r', encoding='utf-8') as f:
            self.twitter_table_output = f.read()

        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/twitter-table-output.schema'), 'r', encoding='utf-8') as f:
            self.twitter_table_output_schema = f.read()

    def test_jc_a(self):
        """
        Test jc -a | jello
        """
        expected = '''\
{
  "name": "jc",
  "version": "1.9.3",
  "description": "jc cli output JSON conversion tool",
  "author": "Kelly Brazil",
  "author_email": "kellyjonbrazil@gmail.com",
  "parser_count": 50,
  "parsers": [
    {
      "name": "airport",
      "argument": "--airport",
      "version": "1.0",
      "description": "airport -I command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "darwin"
      ],
      "magic_commands": [
        "airport -I"
      ]
    },
    {
      "name": "airport_s",
      "argument": "--airport-s",
      "version": "1.0",
      "description": "airport -s command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "darwin"
      ],
      "magic_commands": [
        "airport -s"
      ]
    },
    {
      "name": "arp",
      "argument": "--arp",
      "version": "1.2",
      "description": "arp command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "aix",
        "freebsd",
        "darwin"
      ],
      "magic_commands": [
        "arp"
      ]
    },
    {
      "name": "blkid",
      "argument": "--blkid",
      "version": "1.0",
      "description": "blkid command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "blkid"
      ]
    },
    {
      "name": "crontab",
      "argument": "--crontab",
      "version": "1.1",
      "description": "crontab command and file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "crontab"
      ]
    },
    {
      "name": "crontab_u",
      "argument": "--crontab-u",
      "version": "1.0",
      "description": "crontab file parser with user support",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "csv",
      "argument": "--csv",
      "version": "1.0",
      "description": "CSV file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "details": "Using the python standard csv library",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "df",
      "argument": "--df",
      "version": "1.1",
      "description": "df command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin"
      ],
      "magic_commands": [
        "df"
      ]
    },
    {
      "name": "dig",
      "argument": "--dig",
      "version": "1.1",
      "description": "dig command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "aix",
        "freebsd",
        "darwin"
      ],
      "magic_commands": [
        "dig"
      ]
    },
    {
      "name": "du",
      "argument": "--du",
      "version": "1.1",
      "description": "du command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "du"
      ]
    },
    {
      "name": "env",
      "argument": "--env",
      "version": "1.1",
      "description": "env command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "env"
      ]
    },
    {
      "name": "file",
      "argument": "--file",
      "version": "1.1",
      "description": "file command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "aix",
        "freebsd",
        "darwin"
      ],
      "magic_commands": [
        "file"
      ]
    },
    {
      "name": "free",
      "argument": "--free",
      "version": "1.0",
      "description": "free command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "free"
      ]
    },
    {
      "name": "fstab",
      "argument": "--fstab",
      "version": "1.0",
      "description": "fstab file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ]
    },
    {
      "name": "group",
      "argument": "--group",
      "version": "1.0",
      "description": "/etc/group file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "gshadow",
      "argument": "--gshadow",
      "version": "1.0",
      "description": "/etc/gshadow file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "history",
      "argument": "--history",
      "version": "1.2",
      "description": "history command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "details": "Optimizations by https://github.com/philippeitis",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "hosts",
      "argument": "--hosts",
      "version": "1.0",
      "description": "/etc/hosts file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "id",
      "argument": "--id",
      "version": "1.0",
      "description": "id command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "id"
      ]
    },
    {
      "name": "ifconfig",
      "argument": "--ifconfig",
      "version": "1.5",
      "description": "ifconfig command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "details": "Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser",
      "compatible": [
        "linux",
        "aix",
        "freebsd",
        "darwin"
      ],
      "magic_commands": [
        "ifconfig"
      ]
    },
    {
      "name": "ini",
      "argument": "--ini",
      "version": "1.0",
      "description": "INI file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "details": "Using configparser from the standard library",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "iptables",
      "argument": "--iptables",
      "version": "1.1",
      "description": "iptables command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "iptables"
      ]
    },
    {
      "name": "jobs",
      "argument": "--jobs",
      "version": "1.0",
      "description": "jobs command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "jobs"
      ]
    },
    {
      "name": "last",
      "argument": "--last",
      "version": "1.0",
      "description": "last and lastb command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "last",
        "lastb"
      ]
    },
    {
      "name": "ls",
      "argument": "--ls",
      "version": "1.3",
      "description": "ls command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "ls"
      ]
    },
    {
      "name": "lsblk",
      "argument": "--lsblk",
      "version": "1.3",
      "description": "lsblk command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "lsblk"
      ]
    },
    {
      "name": "lsmod",
      "argument": "--lsmod",
      "version": "1.1",
      "description": "lsmod command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "lsmod"
      ]
    },
    {
      "name": "lsof",
      "argument": "--lsof",
      "version": "1.0",
      "description": "lsof command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "lsof"
      ]
    },
    {
      "name": "mount",
      "argument": "--mount",
      "version": "1.1",
      "description": "mount command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin"
      ],
      "magic_commands": [
        "mount"
      ]
    },
    {
      "name": "netstat",
      "argument": "--netstat",
      "version": "1.2",
      "description": "netstat command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "netstat"
      ]
    },
    {
      "name": "ntpq",
      "argument": "--ntpq",
      "version": "1.0",
      "description": "ntpq -p command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "ntpq"
      ]
    },
    {
      "name": "passwd",
      "argument": "--passwd",
      "version": "1.0",
      "description": "/etc/passwd file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "pip_list",
      "argument": "--pip-list",
      "version": "1.0",
      "description": "pip list command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "pip list",
        "pip3 list"
      ]
    },
    {
      "name": "pip_show",
      "argument": "--pip-show",
      "version": "1.0",
      "description": "pip show command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "pip show",
        "pip3 show"
      ]
    },
    {
      "name": "ps",
      "argument": "--ps",
      "version": "1.1",
      "description": "ps command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "ps"
      ]
    },
    {
      "name": "route",
      "argument": "--route",
      "version": "1.0",
      "description": "route command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "route"
      ]
    },
    {
      "name": "shadow",
      "argument": "--shadow",
      "version": "1.0",
      "description": "/etc/shadow file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "ss",
      "argument": "--ss",
      "version": "1.0",
      "description": "ss command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "ss"
      ]
    },
    {
      "name": "stat",
      "argument": "--stat",
      "version": "1.0",
      "description": "stat command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "stat"
      ]
    },
    {
      "name": "systemctl",
      "argument": "--systemctl",
      "version": "1.0",
      "description": "systemctl command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "systemctl"
      ]
    },
    {
      "name": "systemctl_lj",
      "argument": "--systemctl-lj",
      "version": "1.0",
      "description": "systemctl list-jobs command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "systemctl list-jobs"
      ]
    },
    {
      "name": "systemctl_ls",
      "argument": "--systemctl-ls",
      "version": "1.0",
      "description": "systemctl list-sockets command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "systemctl list-sockets"
      ]
    },
    {
      "name": "systemctl_luf",
      "argument": "--systemctl-luf",
      "version": "1.0",
      "description": "systemctl list-unit-files command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "systemctl list-unit-files"
      ]
    },
    {
      "name": "timedatectl",
      "argument": "--timedatectl",
      "version": "1.0",
      "description": "timedatectl status command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux"
      ],
      "magic_commands": [
        "timedatectl",
        "timedatectl status"
      ]
    },
    {
      "name": "uname",
      "argument": "--uname",
      "version": "1.1",
      "description": "uname -a command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin"
      ],
      "magic_commands": [
        "uname"
      ]
    },
    {
      "name": "uptime",
      "argument": "--uptime",
      "version": "1.0",
      "description": "uptime command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "uptime"
      ]
    },
    {
      "name": "w",
      "argument": "--w",
      "version": "1.0",
      "description": "w command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "w"
      ]
    },
    {
      "name": "who",
      "argument": "--who",
      "version": "1.0",
      "description": "who command parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "aix",
        "freebsd"
      ],
      "magic_commands": [
        "who"
      ]
    },
    {
      "name": "xml",
      "argument": "--xml",
      "version": "1.0",
      "description": "XML file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "details": "Using the xmltodict library at https://github.com/martinblech/xmltodict",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ]
    },
    {
      "name": "yaml",
      "argument": "--yaml",
      "version": "1.0",
      "description": "YAML file parser",
      "author": "Kelly Brazil",
      "author_email": "kellyjonbrazil@gmail.com",
      "details": "Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml",
      "compatible": [
        "linux",
        "darwin",
        "cygwin",
        "win32",
        "aix",
        "freebsd"
      ]
    }
  ]
}
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_s(self):
        """
        Test jc -a | jello -s
        """
        expected = '''\
_ = {};
_.name = "jc";
_.version = "1.9.3";
_.description = "jc cli output JSON conversion tool";
_.author = "Kelly Brazil";
_.author_email = "kellyjonbrazil@gmail.com";
_.parser_count = 50;
_.parsers = [];
_.parsers[0] = {};
_.parsers[0].name = "airport";
_.parsers[0].argument = "--airport";
_.parsers[0].version = "1.0";
_.parsers[0].description = "airport -I command parser";
_.parsers[0].author = "Kelly Brazil";
_.parsers[0].author_email = "kellyjonbrazil@gmail.com";
_.parsers[0].compatible = [];
_.parsers[0].compatible[0] = "darwin";
_.parsers[0].magic_commands = [];
_.parsers[0].magic_commands[0] = "airport -I";
_.parsers[1] = {};
_.parsers[1].name = "airport_s";
_.parsers[1].argument = "--airport-s";
_.parsers[1].version = "1.0";
_.parsers[1].description = "airport -s command parser";
_.parsers[1].author = "Kelly Brazil";
_.parsers[1].author_email = "kellyjonbrazil@gmail.com";
_.parsers[1].compatible = [];
_.parsers[1].compatible[0] = "darwin";
_.parsers[1].magic_commands = [];
_.parsers[1].magic_commands[0] = "airport -s";
_.parsers[2] = {};
_.parsers[2].name = "arp";
_.parsers[2].argument = "--arp";
_.parsers[2].version = "1.2";
_.parsers[2].description = "arp command parser";
_.parsers[2].author = "Kelly Brazil";
_.parsers[2].author_email = "kellyjonbrazil@gmail.com";
_.parsers[2].compatible = [];
_.parsers[2].compatible[0] = "linux";
_.parsers[2].compatible[1] = "aix";
_.parsers[2].compatible[2] = "freebsd";
_.parsers[2].compatible[3] = "darwin";
_.parsers[2].magic_commands = [];
_.parsers[2].magic_commands[0] = "arp";
_.parsers[3] = {};
_.parsers[3].name = "blkid";
_.parsers[3].argument = "--blkid";
_.parsers[3].version = "1.0";
_.parsers[3].description = "blkid command parser";
_.parsers[3].author = "Kelly Brazil";
_.parsers[3].author_email = "kellyjonbrazil@gmail.com";
_.parsers[3].compatible = [];
_.parsers[3].compatible[0] = "linux";
_.parsers[3].magic_commands = [];
_.parsers[3].magic_commands[0] = "blkid";
_.parsers[4] = {};
_.parsers[4].name = "crontab";
_.parsers[4].argument = "--crontab";
_.parsers[4].version = "1.1";
_.parsers[4].description = "crontab command and file parser";
_.parsers[4].author = "Kelly Brazil";
_.parsers[4].author_email = "kellyjonbrazil@gmail.com";
_.parsers[4].compatible = [];
_.parsers[4].compatible[0] = "linux";
_.parsers[4].compatible[1] = "darwin";
_.parsers[4].compatible[2] = "aix";
_.parsers[4].compatible[3] = "freebsd";
_.parsers[4].magic_commands = [];
_.parsers[4].magic_commands[0] = "crontab";
_.parsers[5] = {};
_.parsers[5].name = "crontab_u";
_.parsers[5].argument = "--crontab-u";
_.parsers[5].version = "1.0";
_.parsers[5].description = "crontab file parser with user support";
_.parsers[5].author = "Kelly Brazil";
_.parsers[5].author_email = "kellyjonbrazil@gmail.com";
_.parsers[5].compatible = [];
_.parsers[5].compatible[0] = "linux";
_.parsers[5].compatible[1] = "darwin";
_.parsers[5].compatible[2] = "aix";
_.parsers[5].compatible[3] = "freebsd";
_.parsers[6] = {};
_.parsers[6].name = "csv";
_.parsers[6].argument = "--csv";
_.parsers[6].version = "1.0";
_.parsers[6].description = "CSV file parser";
_.parsers[6].author = "Kelly Brazil";
_.parsers[6].author_email = "kellyjonbrazil@gmail.com";
_.parsers[6].details = "Using the python standard csv library";
_.parsers[6].compatible = [];
_.parsers[6].compatible[0] = "linux";
_.parsers[6].compatible[1] = "darwin";
_.parsers[6].compatible[2] = "cygwin";
_.parsers[6].compatible[3] = "win32";
_.parsers[6].compatible[4] = "aix";
_.parsers[6].compatible[5] = "freebsd";
_.parsers[7] = {};
_.parsers[7].name = "df";
_.parsers[7].argument = "--df";
_.parsers[7].version = "1.1";
_.parsers[7].description = "df command parser";
_.parsers[7].author = "Kelly Brazil";
_.parsers[7].author_email = "kellyjonbrazil@gmail.com";
_.parsers[7].compatible = [];
_.parsers[7].compatible[0] = "linux";
_.parsers[7].compatible[1] = "darwin";
_.parsers[7].magic_commands = [];
_.parsers[7].magic_commands[0] = "df";
_.parsers[8] = {};
_.parsers[8].name = "dig";
_.parsers[8].argument = "--dig";
_.parsers[8].version = "1.1";
_.parsers[8].description = "dig command parser";
_.parsers[8].author = "Kelly Brazil";
_.parsers[8].author_email = "kellyjonbrazil@gmail.com";
_.parsers[8].compatible = [];
_.parsers[8].compatible[0] = "linux";
_.parsers[8].compatible[1] = "aix";
_.parsers[8].compatible[2] = "freebsd";
_.parsers[8].compatible[3] = "darwin";
_.parsers[8].magic_commands = [];
_.parsers[8].magic_commands[0] = "dig";
_.parsers[9] = {};
_.parsers[9].name = "du";
_.parsers[9].argument = "--du";
_.parsers[9].version = "1.1";
_.parsers[9].description = "du command parser";
_.parsers[9].author = "Kelly Brazil";
_.parsers[9].author_email = "kellyjonbrazil@gmail.com";
_.parsers[9].compatible = [];
_.parsers[9].compatible[0] = "linux";
_.parsers[9].compatible[1] = "darwin";
_.parsers[9].compatible[2] = "aix";
_.parsers[9].compatible[3] = "freebsd";
_.parsers[9].magic_commands = [];
_.parsers[9].magic_commands[0] = "du";
_.parsers[10] = {};
_.parsers[10].name = "env";
_.parsers[10].argument = "--env";
_.parsers[10].version = "1.1";
_.parsers[10].description = "env command parser";
_.parsers[10].author = "Kelly Brazil";
_.parsers[10].author_email = "kellyjonbrazil@gmail.com";
_.parsers[10].compatible = [];
_.parsers[10].compatible[0] = "linux";
_.parsers[10].compatible[1] = "darwin";
_.parsers[10].compatible[2] = "cygwin";
_.parsers[10].compatible[3] = "win32";
_.parsers[10].compatible[4] = "aix";
_.parsers[10].compatible[5] = "freebsd";
_.parsers[10].magic_commands = [];
_.parsers[10].magic_commands[0] = "env";
_.parsers[11] = {};
_.parsers[11].name = "file";
_.parsers[11].argument = "--file";
_.parsers[11].version = "1.1";
_.parsers[11].description = "file command parser";
_.parsers[11].author = "Kelly Brazil";
_.parsers[11].author_email = "kellyjonbrazil@gmail.com";
_.parsers[11].compatible = [];
_.parsers[11].compatible[0] = "linux";
_.parsers[11].compatible[1] = "aix";
_.parsers[11].compatible[2] = "freebsd";
_.parsers[11].compatible[3] = "darwin";
_.parsers[11].magic_commands = [];
_.parsers[11].magic_commands[0] = "file";
_.parsers[12] = {};
_.parsers[12].name = "free";
_.parsers[12].argument = "--free";
_.parsers[12].version = "1.0";
_.parsers[12].description = "free command parser";
_.parsers[12].author = "Kelly Brazil";
_.parsers[12].author_email = "kellyjonbrazil@gmail.com";
_.parsers[12].compatible = [];
_.parsers[12].compatible[0] = "linux";
_.parsers[12].magic_commands = [];
_.parsers[12].magic_commands[0] = "free";
_.parsers[13] = {};
_.parsers[13].name = "fstab";
_.parsers[13].argument = "--fstab";
_.parsers[13].version = "1.0";
_.parsers[13].description = "fstab file parser";
_.parsers[13].author = "Kelly Brazil";
_.parsers[13].author_email = "kellyjonbrazil@gmail.com";
_.parsers[13].compatible = [];
_.parsers[13].compatible[0] = "linux";
_.parsers[14] = {};
_.parsers[14].name = "group";
_.parsers[14].argument = "--group";
_.parsers[14].version = "1.0";
_.parsers[14].description = "/etc/group file parser";
_.parsers[14].author = "Kelly Brazil";
_.parsers[14].author_email = "kellyjonbrazil@gmail.com";
_.parsers[14].compatible = [];
_.parsers[14].compatible[0] = "linux";
_.parsers[14].compatible[1] = "darwin";
_.parsers[14].compatible[2] = "aix";
_.parsers[14].compatible[3] = "freebsd";
_.parsers[15] = {};
_.parsers[15].name = "gshadow";
_.parsers[15].argument = "--gshadow";
_.parsers[15].version = "1.0";
_.parsers[15].description = "/etc/gshadow file parser";
_.parsers[15].author = "Kelly Brazil";
_.parsers[15].author_email = "kellyjonbrazil@gmail.com";
_.parsers[15].compatible = [];
_.parsers[15].compatible[0] = "linux";
_.parsers[15].compatible[1] = "aix";
_.parsers[15].compatible[2] = "freebsd";
_.parsers[16] = {};
_.parsers[16].name = "history";
_.parsers[16].argument = "--history";
_.parsers[16].version = "1.2";
_.parsers[16].description = "history command parser";
_.parsers[16].author = "Kelly Brazil";
_.parsers[16].author_email = "kellyjonbrazil@gmail.com";
_.parsers[16].details = "Optimizations by https://github.com/philippeitis";
_.parsers[16].compatible = [];
_.parsers[16].compatible[0] = "linux";
_.parsers[16].compatible[1] = "darwin";
_.parsers[16].compatible[2] = "cygwin";
_.parsers[16].compatible[3] = "aix";
_.parsers[16].compatible[4] = "freebsd";
_.parsers[17] = {};
_.parsers[17].name = "hosts";
_.parsers[17].argument = "--hosts";
_.parsers[17].version = "1.0";
_.parsers[17].description = "/etc/hosts file parser";
_.parsers[17].author = "Kelly Brazil";
_.parsers[17].author_email = "kellyjonbrazil@gmail.com";
_.parsers[17].compatible = [];
_.parsers[17].compatible[0] = "linux";
_.parsers[17].compatible[1] = "darwin";
_.parsers[17].compatible[2] = "cygwin";
_.parsers[17].compatible[3] = "win32";
_.parsers[17].compatible[4] = "aix";
_.parsers[17].compatible[5] = "freebsd";
_.parsers[18] = {};
_.parsers[18].name = "id";
_.parsers[18].argument = "--id";
_.parsers[18].version = "1.0";
_.parsers[18].description = "id command parser";
_.parsers[18].author = "Kelly Brazil";
_.parsers[18].author_email = "kellyjonbrazil@gmail.com";
_.parsers[18].compatible = [];
_.parsers[18].compatible[0] = "linux";
_.parsers[18].compatible[1] = "darwin";
_.parsers[18].compatible[2] = "aix";
_.parsers[18].compatible[3] = "freebsd";
_.parsers[18].magic_commands = [];
_.parsers[18].magic_commands[0] = "id";
_.parsers[19] = {};
_.parsers[19].name = "ifconfig";
_.parsers[19].argument = "--ifconfig";
_.parsers[19].version = "1.5";
_.parsers[19].description = "ifconfig command parser";
_.parsers[19].author = "Kelly Brazil";
_.parsers[19].author_email = "kellyjonbrazil@gmail.com";
_.parsers[19].details = "Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser";
_.parsers[19].compatible = [];
_.parsers[19].compatible[0] = "linux";
_.parsers[19].compatible[1] = "aix";
_.parsers[19].compatible[2] = "freebsd";
_.parsers[19].compatible[3] = "darwin";
_.parsers[19].magic_commands = [];
_.parsers[19].magic_commands[0] = "ifconfig";
_.parsers[20] = {};
_.parsers[20].name = "ini";
_.parsers[20].argument = "--ini";
_.parsers[20].version = "1.0";
_.parsers[20].description = "INI file parser";
_.parsers[20].author = "Kelly Brazil";
_.parsers[20].author_email = "kellyjonbrazil@gmail.com";
_.parsers[20].details = "Using configparser from the standard library";
_.parsers[20].compatible = [];
_.parsers[20].compatible[0] = "linux";
_.parsers[20].compatible[1] = "darwin";
_.parsers[20].compatible[2] = "cygwin";
_.parsers[20].compatible[3] = "win32";
_.parsers[20].compatible[4] = "aix";
_.parsers[20].compatible[5] = "freebsd";
_.parsers[21] = {};
_.parsers[21].name = "iptables";
_.parsers[21].argument = "--iptables";
_.parsers[21].version = "1.1";
_.parsers[21].description = "iptables command parser";
_.parsers[21].author = "Kelly Brazil";
_.parsers[21].author_email = "kellyjonbrazil@gmail.com";
_.parsers[21].compatible = [];
_.parsers[21].compatible[0] = "linux";
_.parsers[21].magic_commands = [];
_.parsers[21].magic_commands[0] = "iptables";
_.parsers[22] = {};
_.parsers[22].name = "jobs";
_.parsers[22].argument = "--jobs";
_.parsers[22].version = "1.0";
_.parsers[22].description = "jobs command parser";
_.parsers[22].author = "Kelly Brazil";
_.parsers[22].author_email = "kellyjonbrazil@gmail.com";
_.parsers[22].compatible = [];
_.parsers[22].compatible[0] = "linux";
_.parsers[22].compatible[1] = "darwin";
_.parsers[22].compatible[2] = "cygwin";
_.parsers[22].compatible[3] = "aix";
_.parsers[22].compatible[4] = "freebsd";
_.parsers[22].magic_commands = [];
_.parsers[22].magic_commands[0] = "jobs";
_.parsers[23] = {};
_.parsers[23].name = "last";
_.parsers[23].argument = "--last";
_.parsers[23].version = "1.0";
_.parsers[23].description = "last and lastb command parser";
_.parsers[23].author = "Kelly Brazil";
_.parsers[23].author_email = "kellyjonbrazil@gmail.com";
_.parsers[23].compatible = [];
_.parsers[23].compatible[0] = "linux";
_.parsers[23].compatible[1] = "darwin";
_.parsers[23].compatible[2] = "aix";
_.parsers[23].compatible[3] = "freebsd";
_.parsers[23].magic_commands = [];
_.parsers[23].magic_commands[0] = "last";
_.parsers[23].magic_commands[1] = "lastb";
_.parsers[24] = {};
_.parsers[24].name = "ls";
_.parsers[24].argument = "--ls";
_.parsers[24].version = "1.3";
_.parsers[24].description = "ls command parser";
_.parsers[24].author = "Kelly Brazil";
_.parsers[24].author_email = "kellyjonbrazil@gmail.com";
_.parsers[24].compatible = [];
_.parsers[24].compatible[0] = "linux";
_.parsers[24].compatible[1] = "darwin";
_.parsers[24].compatible[2] = "cygwin";
_.parsers[24].compatible[3] = "aix";
_.parsers[24].compatible[4] = "freebsd";
_.parsers[24].magic_commands = [];
_.parsers[24].magic_commands[0] = "ls";
_.parsers[25] = {};
_.parsers[25].name = "lsblk";
_.parsers[25].argument = "--lsblk";
_.parsers[25].version = "1.3";
_.parsers[25].description = "lsblk command parser";
_.parsers[25].author = "Kelly Brazil";
_.parsers[25].author_email = "kellyjonbrazil@gmail.com";
_.parsers[25].compatible = [];
_.parsers[25].compatible[0] = "linux";
_.parsers[25].magic_commands = [];
_.parsers[25].magic_commands[0] = "lsblk";
_.parsers[26] = {};
_.parsers[26].name = "lsmod";
_.parsers[26].argument = "--lsmod";
_.parsers[26].version = "1.1";
_.parsers[26].description = "lsmod command parser";
_.parsers[26].author = "Kelly Brazil";
_.parsers[26].author_email = "kellyjonbrazil@gmail.com";
_.parsers[26].compatible = [];
_.parsers[26].compatible[0] = "linux";
_.parsers[26].magic_commands = [];
_.parsers[26].magic_commands[0] = "lsmod";
_.parsers[27] = {};
_.parsers[27].name = "lsof";
_.parsers[27].argument = "--lsof";
_.parsers[27].version = "1.0";
_.parsers[27].description = "lsof command parser";
_.parsers[27].author = "Kelly Brazil";
_.parsers[27].author_email = "kellyjonbrazil@gmail.com";
_.parsers[27].compatible = [];
_.parsers[27].compatible[0] = "linux";
_.parsers[27].magic_commands = [];
_.parsers[27].magic_commands[0] = "lsof";
_.parsers[28] = {};
_.parsers[28].name = "mount";
_.parsers[28].argument = "--mount";
_.parsers[28].version = "1.1";
_.parsers[28].description = "mount command parser";
_.parsers[28].author = "Kelly Brazil";
_.parsers[28].author_email = "kellyjonbrazil@gmail.com";
_.parsers[28].compatible = [];
_.parsers[28].compatible[0] = "linux";
_.parsers[28].compatible[1] = "darwin";
_.parsers[28].magic_commands = [];
_.parsers[28].magic_commands[0] = "mount";
_.parsers[29] = {};
_.parsers[29].name = "netstat";
_.parsers[29].argument = "--netstat";
_.parsers[29].version = "1.2";
_.parsers[29].description = "netstat command parser";
_.parsers[29].author = "Kelly Brazil";
_.parsers[29].author_email = "kellyjonbrazil@gmail.com";
_.parsers[29].compatible = [];
_.parsers[29].compatible[0] = "linux";
_.parsers[29].magic_commands = [];
_.parsers[29].magic_commands[0] = "netstat";
_.parsers[30] = {};
_.parsers[30].name = "ntpq";
_.parsers[30].argument = "--ntpq";
_.parsers[30].version = "1.0";
_.parsers[30].description = "ntpq -p command parser";
_.parsers[30].author = "Kelly Brazil";
_.parsers[30].author_email = "kellyjonbrazil@gmail.com";
_.parsers[30].compatible = [];
_.parsers[30].compatible[0] = "linux";
_.parsers[30].magic_commands = [];
_.parsers[30].magic_commands[0] = "ntpq";
_.parsers[31] = {};
_.parsers[31].name = "passwd";
_.parsers[31].argument = "--passwd";
_.parsers[31].version = "1.0";
_.parsers[31].description = "/etc/passwd file parser";
_.parsers[31].author = "Kelly Brazil";
_.parsers[31].author_email = "kellyjonbrazil@gmail.com";
_.parsers[31].compatible = [];
_.parsers[31].compatible[0] = "linux";
_.parsers[31].compatible[1] = "darwin";
_.parsers[31].compatible[2] = "aix";
_.parsers[31].compatible[3] = "freebsd";
_.parsers[32] = {};
_.parsers[32].name = "pip_list";
_.parsers[32].argument = "--pip-list";
_.parsers[32].version = "1.0";
_.parsers[32].description = "pip list command parser";
_.parsers[32].author = "Kelly Brazil";
_.parsers[32].author_email = "kellyjonbrazil@gmail.com";
_.parsers[32].compatible = [];
_.parsers[32].compatible[0] = "linux";
_.parsers[32].compatible[1] = "darwin";
_.parsers[32].compatible[2] = "cygwin";
_.parsers[32].compatible[3] = "win32";
_.parsers[32].compatible[4] = "aix";
_.parsers[32].compatible[5] = "freebsd";
_.parsers[32].magic_commands = [];
_.parsers[32].magic_commands[0] = "pip list";
_.parsers[32].magic_commands[1] = "pip3 list";
_.parsers[33] = {};
_.parsers[33].name = "pip_show";
_.parsers[33].argument = "--pip-show";
_.parsers[33].version = "1.0";
_.parsers[33].description = "pip show command parser";
_.parsers[33].author = "Kelly Brazil";
_.parsers[33].author_email = "kellyjonbrazil@gmail.com";
_.parsers[33].compatible = [];
_.parsers[33].compatible[0] = "linux";
_.parsers[33].compatible[1] = "darwin";
_.parsers[33].compatible[2] = "cygwin";
_.parsers[33].compatible[3] = "win32";
_.parsers[33].compatible[4] = "aix";
_.parsers[33].compatible[5] = "freebsd";
_.parsers[33].magic_commands = [];
_.parsers[33].magic_commands[0] = "pip show";
_.parsers[33].magic_commands[1] = "pip3 show";
_.parsers[34] = {};
_.parsers[34].name = "ps";
_.parsers[34].argument = "--ps";
_.parsers[34].version = "1.1";
_.parsers[34].description = "ps command parser";
_.parsers[34].author = "Kelly Brazil";
_.parsers[34].author_email = "kellyjonbrazil@gmail.com";
_.parsers[34].compatible = [];
_.parsers[34].compatible[0] = "linux";
_.parsers[34].compatible[1] = "darwin";
_.parsers[34].compatible[2] = "cygwin";
_.parsers[34].compatible[3] = "aix";
_.parsers[34].compatible[4] = "freebsd";
_.parsers[34].magic_commands = [];
_.parsers[34].magic_commands[0] = "ps";
_.parsers[35] = {};
_.parsers[35].name = "route";
_.parsers[35].argument = "--route";
_.parsers[35].version = "1.0";
_.parsers[35].description = "route command parser";
_.parsers[35].author = "Kelly Brazil";
_.parsers[35].author_email = "kellyjonbrazil@gmail.com";
_.parsers[35].compatible = [];
_.parsers[35].compatible[0] = "linux";
_.parsers[35].magic_commands = [];
_.parsers[35].magic_commands[0] = "route";
_.parsers[36] = {};
_.parsers[36].name = "shadow";
_.parsers[36].argument = "--shadow";
_.parsers[36].version = "1.0";
_.parsers[36].description = "/etc/shadow file parser";
_.parsers[36].author = "Kelly Brazil";
_.parsers[36].author_email = "kellyjonbrazil@gmail.com";
_.parsers[36].compatible = [];
_.parsers[36].compatible[0] = "linux";
_.parsers[36].compatible[1] = "darwin";
_.parsers[36].compatible[2] = "aix";
_.parsers[36].compatible[3] = "freebsd";
_.parsers[37] = {};
_.parsers[37].name = "ss";
_.parsers[37].argument = "--ss";
_.parsers[37].version = "1.0";
_.parsers[37].description = "ss command parser";
_.parsers[37].author = "Kelly Brazil";
_.parsers[37].author_email = "kellyjonbrazil@gmail.com";
_.parsers[37].compatible = [];
_.parsers[37].compatible[0] = "linux";
_.parsers[37].magic_commands = [];
_.parsers[37].magic_commands[0] = "ss";
_.parsers[38] = {};
_.parsers[38].name = "stat";
_.parsers[38].argument = "--stat";
_.parsers[38].version = "1.0";
_.parsers[38].description = "stat command parser";
_.parsers[38].author = "Kelly Brazil";
_.parsers[38].author_email = "kellyjonbrazil@gmail.com";
_.parsers[38].compatible = [];
_.parsers[38].compatible[0] = "linux";
_.parsers[38].magic_commands = [];
_.parsers[38].magic_commands[0] = "stat";
_.parsers[39] = {};
_.parsers[39].name = "systemctl";
_.parsers[39].argument = "--systemctl";
_.parsers[39].version = "1.0";
_.parsers[39].description = "systemctl command parser";
_.parsers[39].author = "Kelly Brazil";
_.parsers[39].author_email = "kellyjonbrazil@gmail.com";
_.parsers[39].compatible = [];
_.parsers[39].compatible[0] = "linux";
_.parsers[39].magic_commands = [];
_.parsers[39].magic_commands[0] = "systemctl";
_.parsers[40] = {};
_.parsers[40].name = "systemctl_lj";
_.parsers[40].argument = "--systemctl-lj";
_.parsers[40].version = "1.0";
_.parsers[40].description = "systemctl list-jobs command parser";
_.parsers[40].author = "Kelly Brazil";
_.parsers[40].author_email = "kellyjonbrazil@gmail.com";
_.parsers[40].compatible = [];
_.parsers[40].compatible[0] = "linux";
_.parsers[40].magic_commands = [];
_.parsers[40].magic_commands[0] = "systemctl list-jobs";
_.parsers[41] = {};
_.parsers[41].name = "systemctl_ls";
_.parsers[41].argument = "--systemctl-ls";
_.parsers[41].version = "1.0";
_.parsers[41].description = "systemctl list-sockets command parser";
_.parsers[41].author = "Kelly Brazil";
_.parsers[41].author_email = "kellyjonbrazil@gmail.com";
_.parsers[41].compatible = [];
_.parsers[41].compatible[0] = "linux";
_.parsers[41].magic_commands = [];
_.parsers[41].magic_commands[0] = "systemctl list-sockets";
_.parsers[42] = {};
_.parsers[42].name = "systemctl_luf";
_.parsers[42].argument = "--systemctl-luf";
_.parsers[42].version = "1.0";
_.parsers[42].description = "systemctl list-unit-files command parser";
_.parsers[42].author = "Kelly Brazil";
_.parsers[42].author_email = "kellyjonbrazil@gmail.com";
_.parsers[42].compatible = [];
_.parsers[42].compatible[0] = "linux";
_.parsers[42].magic_commands = [];
_.parsers[42].magic_commands[0] = "systemctl list-unit-files";
_.parsers[43] = {};
_.parsers[43].name = "timedatectl";
_.parsers[43].argument = "--timedatectl";
_.parsers[43].version = "1.0";
_.parsers[43].description = "timedatectl status command parser";
_.parsers[43].author = "Kelly Brazil";
_.parsers[43].author_email = "kellyjonbrazil@gmail.com";
_.parsers[43].compatible = [];
_.parsers[43].compatible[0] = "linux";
_.parsers[43].magic_commands = [];
_.parsers[43].magic_commands[0] = "timedatectl";
_.parsers[43].magic_commands[1] = "timedatectl status";
_.parsers[44] = {};
_.parsers[44].name = "uname";
_.parsers[44].argument = "--uname";
_.parsers[44].version = "1.1";
_.parsers[44].description = "uname -a command parser";
_.parsers[44].author = "Kelly Brazil";
_.parsers[44].author_email = "kellyjonbrazil@gmail.com";
_.parsers[44].compatible = [];
_.parsers[44].compatible[0] = "linux";
_.parsers[44].compatible[1] = "darwin";
_.parsers[44].magic_commands = [];
_.parsers[44].magic_commands[0] = "uname";
_.parsers[45] = {};
_.parsers[45].name = "uptime";
_.parsers[45].argument = "--uptime";
_.parsers[45].version = "1.0";
_.parsers[45].description = "uptime command parser";
_.parsers[45].author = "Kelly Brazil";
_.parsers[45].author_email = "kellyjonbrazil@gmail.com";
_.parsers[45].compatible = [];
_.parsers[45].compatible[0] = "linux";
_.parsers[45].compatible[1] = "darwin";
_.parsers[45].compatible[2] = "cygwin";
_.parsers[45].compatible[3] = "aix";
_.parsers[45].compatible[4] = "freebsd";
_.parsers[45].magic_commands = [];
_.parsers[45].magic_commands[0] = "uptime";
_.parsers[46] = {};
_.parsers[46].name = "w";
_.parsers[46].argument = "--w";
_.parsers[46].version = "1.0";
_.parsers[46].description = "w command parser";
_.parsers[46].author = "Kelly Brazil";
_.parsers[46].author_email = "kellyjonbrazil@gmail.com";
_.parsers[46].compatible = [];
_.parsers[46].compatible[0] = "linux";
_.parsers[46].compatible[1] = "darwin";
_.parsers[46].compatible[2] = "cygwin";
_.parsers[46].compatible[3] = "aix";
_.parsers[46].compatible[4] = "freebsd";
_.parsers[46].magic_commands = [];
_.parsers[46].magic_commands[0] = "w";
_.parsers[47] = {};
_.parsers[47].name = "who";
_.parsers[47].argument = "--who";
_.parsers[47].version = "1.0";
_.parsers[47].description = "who command parser";
_.parsers[47].author = "Kelly Brazil";
_.parsers[47].author_email = "kellyjonbrazil@gmail.com";
_.parsers[47].compatible = [];
_.parsers[47].compatible[0] = "linux";
_.parsers[47].compatible[1] = "darwin";
_.parsers[47].compatible[2] = "cygwin";
_.parsers[47].compatible[3] = "aix";
_.parsers[47].compatible[4] = "freebsd";
_.parsers[47].magic_commands = [];
_.parsers[47].magic_commands[0] = "who";
_.parsers[48] = {};
_.parsers[48].name = "xml";
_.parsers[48].argument = "--xml";
_.parsers[48].version = "1.0";
_.parsers[48].description = "XML file parser";
_.parsers[48].author = "Kelly Brazil";
_.parsers[48].author_email = "kellyjonbrazil@gmail.com";
_.parsers[48].details = "Using the xmltodict library at https://github.com/martinblech/xmltodict";
_.parsers[48].compatible = [];
_.parsers[48].compatible[0] = "linux";
_.parsers[48].compatible[1] = "darwin";
_.parsers[48].compatible[2] = "cygwin";
_.parsers[48].compatible[3] = "win32";
_.parsers[48].compatible[4] = "aix";
_.parsers[48].compatible[5] = "freebsd";
_.parsers[49] = {};
_.parsers[49].name = "yaml";
_.parsers[49].argument = "--yaml";
_.parsers[49].version = "1.0";
_.parsers[49].description = "YAML file parser";
_.parsers[49].author = "Kelly Brazil";
_.parsers[49].author_email = "kellyjonbrazil@gmail.com";
_.parsers[49].details = "Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml";
_.parsers[49].compatible = [];
_.parsers[49].compatible[0] = "linux";
_.parsers[49].compatible[1] = "darwin";
_.parsers[49].compatible[2] = "cygwin";
_.parsers[49].compatible[3] = "win32";
_.parsers[49].compatible[4] = "aix";
_.parsers[49].compatible[5] = "freebsd";
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-s']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_parsers(self):
        """
        Test jc -a | jello '_["parsers"]'
        """
        expected = '''\
[
  {
    "name": "airport",
    "argument": "--airport",
    "version": "1.0",
    "description": "airport -I command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "darwin"
    ],
    "magic_commands": [
      "airport -I"
    ]
  },
  {
    "name": "airport_s",
    "argument": "--airport-s",
    "version": "1.0",
    "description": "airport -s command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "darwin"
    ],
    "magic_commands": [
      "airport -s"
    ]
  },
  {
    "name": "arp",
    "argument": "--arp",
    "version": "1.2",
    "description": "arp command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "aix",
      "freebsd",
      "darwin"
    ],
    "magic_commands": [
      "arp"
    ]
  },
  {
    "name": "blkid",
    "argument": "--blkid",
    "version": "1.0",
    "description": "blkid command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "blkid"
    ]
  },
  {
    "name": "crontab",
    "argument": "--crontab",
    "version": "1.1",
    "description": "crontab command and file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "crontab"
    ]
  },
  {
    "name": "crontab_u",
    "argument": "--crontab-u",
    "version": "1.0",
    "description": "crontab file parser with user support",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "csv",
    "argument": "--csv",
    "version": "1.0",
    "description": "CSV file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "details": "Using the python standard csv library",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "df",
    "argument": "--df",
    "version": "1.1",
    "description": "df command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin"
    ],
    "magic_commands": [
      "df"
    ]
  },
  {
    "name": "dig",
    "argument": "--dig",
    "version": "1.1",
    "description": "dig command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "aix",
      "freebsd",
      "darwin"
    ],
    "magic_commands": [
      "dig"
    ]
  },
  {
    "name": "du",
    "argument": "--du",
    "version": "1.1",
    "description": "du command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "du"
    ]
  },
  {
    "name": "env",
    "argument": "--env",
    "version": "1.1",
    "description": "env command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "env"
    ]
  },
  {
    "name": "file",
    "argument": "--file",
    "version": "1.1",
    "description": "file command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "aix",
      "freebsd",
      "darwin"
    ],
    "magic_commands": [
      "file"
    ]
  },
  {
    "name": "free",
    "argument": "--free",
    "version": "1.0",
    "description": "free command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "free"
    ]
  },
  {
    "name": "fstab",
    "argument": "--fstab",
    "version": "1.0",
    "description": "fstab file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ]
  },
  {
    "name": "group",
    "argument": "--group",
    "version": "1.0",
    "description": "/etc/group file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "gshadow",
    "argument": "--gshadow",
    "version": "1.0",
    "description": "/etc/gshadow file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "history",
    "argument": "--history",
    "version": "1.2",
    "description": "history command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "details": "Optimizations by https://github.com/philippeitis",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "hosts",
    "argument": "--hosts",
    "version": "1.0",
    "description": "/etc/hosts file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "id",
    "argument": "--id",
    "version": "1.0",
    "description": "id command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "id"
    ]
  },
  {
    "name": "ifconfig",
    "argument": "--ifconfig",
    "version": "1.5",
    "description": "ifconfig command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "details": "Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser",
    "compatible": [
      "linux",
      "aix",
      "freebsd",
      "darwin"
    ],
    "magic_commands": [
      "ifconfig"
    ]
  },
  {
    "name": "ini",
    "argument": "--ini",
    "version": "1.0",
    "description": "INI file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "details": "Using configparser from the standard library",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "iptables",
    "argument": "--iptables",
    "version": "1.1",
    "description": "iptables command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "iptables"
    ]
  },
  {
    "name": "jobs",
    "argument": "--jobs",
    "version": "1.0",
    "description": "jobs command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "jobs"
    ]
  },
  {
    "name": "last",
    "argument": "--last",
    "version": "1.0",
    "description": "last and lastb command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "last",
      "lastb"
    ]
  },
  {
    "name": "ls",
    "argument": "--ls",
    "version": "1.3",
    "description": "ls command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "ls"
    ]
  },
  {
    "name": "lsblk",
    "argument": "--lsblk",
    "version": "1.3",
    "description": "lsblk command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "lsblk"
    ]
  },
  {
    "name": "lsmod",
    "argument": "--lsmod",
    "version": "1.1",
    "description": "lsmod command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "lsmod"
    ]
  },
  {
    "name": "lsof",
    "argument": "--lsof",
    "version": "1.0",
    "description": "lsof command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "lsof"
    ]
  },
  {
    "name": "mount",
    "argument": "--mount",
    "version": "1.1",
    "description": "mount command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin"
    ],
    "magic_commands": [
      "mount"
    ]
  },
  {
    "name": "netstat",
    "argument": "--netstat",
    "version": "1.2",
    "description": "netstat command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "netstat"
    ]
  },
  {
    "name": "ntpq",
    "argument": "--ntpq",
    "version": "1.0",
    "description": "ntpq -p command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "ntpq"
    ]
  },
  {
    "name": "passwd",
    "argument": "--passwd",
    "version": "1.0",
    "description": "/etc/passwd file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "pip_list",
    "argument": "--pip-list",
    "version": "1.0",
    "description": "pip list command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "pip list",
      "pip3 list"
    ]
  },
  {
    "name": "pip_show",
    "argument": "--pip-show",
    "version": "1.0",
    "description": "pip show command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "pip show",
      "pip3 show"
    ]
  },
  {
    "name": "ps",
    "argument": "--ps",
    "version": "1.1",
    "description": "ps command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "ps"
    ]
  },
  {
    "name": "route",
    "argument": "--route",
    "version": "1.0",
    "description": "route command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "route"
    ]
  },
  {
    "name": "shadow",
    "argument": "--shadow",
    "version": "1.0",
    "description": "/etc/shadow file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "ss",
    "argument": "--ss",
    "version": "1.0",
    "description": "ss command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "ss"
    ]
  },
  {
    "name": "stat",
    "argument": "--stat",
    "version": "1.0",
    "description": "stat command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "stat"
    ]
  },
  {
    "name": "systemctl",
    "argument": "--systemctl",
    "version": "1.0",
    "description": "systemctl command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "systemctl"
    ]
  },
  {
    "name": "systemctl_lj",
    "argument": "--systemctl-lj",
    "version": "1.0",
    "description": "systemctl list-jobs command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "systemctl list-jobs"
    ]
  },
  {
    "name": "systemctl_ls",
    "argument": "--systemctl-ls",
    "version": "1.0",
    "description": "systemctl list-sockets command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "systemctl list-sockets"
    ]
  },
  {
    "name": "systemctl_luf",
    "argument": "--systemctl-luf",
    "version": "1.0",
    "description": "systemctl list-unit-files command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "systemctl list-unit-files"
    ]
  },
  {
    "name": "timedatectl",
    "argument": "--timedatectl",
    "version": "1.0",
    "description": "timedatectl status command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux"
    ],
    "magic_commands": [
      "timedatectl",
      "timedatectl status"
    ]
  },
  {
    "name": "uname",
    "argument": "--uname",
    "version": "1.1",
    "description": "uname -a command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin"
    ],
    "magic_commands": [
      "uname"
    ]
  },
  {
    "name": "uptime",
    "argument": "--uptime",
    "version": "1.0",
    "description": "uptime command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "uptime"
    ]
  },
  {
    "name": "w",
    "argument": "--w",
    "version": "1.0",
    "description": "w command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "w"
    ]
  },
  {
    "name": "who",
    "argument": "--who",
    "version": "1.0",
    "description": "who command parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "aix",
      "freebsd"
    ],
    "magic_commands": [
      "who"
    ]
  },
  {
    "name": "xml",
    "argument": "--xml",
    "version": "1.0",
    "description": "XML file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "details": "Using the xmltodict library at https://github.com/martinblech/xmltodict",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ]
  },
  {
    "name": "yaml",
    "argument": "--yaml",
    "version": "1.0",
    "description": "YAML file parser",
    "author": "Kelly Brazil",
    "author_email": "kellyjonbrazil@gmail.com",
    "details": "Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml",
    "compatible": [
      "linux",
      "darwin",
      "cygwin",
      "win32",
      "aix",
      "freebsd"
    ]
  }
]
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_["parsers"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_s_parsers_dot(self):
        """
        Test jc -a | jello -s '_.parsers'
        """
        expected = '''\
_ = [];
_[0] = {};
_[0].name = "airport";
_[0].argument = "--airport";
_[0].version = "1.0";
_[0].description = "airport -I command parser";
_[0].author = "Kelly Brazil";
_[0].author_email = "kellyjonbrazil@gmail.com";
_[0].compatible = [];
_[0].compatible[0] = "darwin";
_[0].magic_commands = [];
_[0].magic_commands[0] = "airport -I";
_[1] = {};
_[1].name = "airport_s";
_[1].argument = "--airport-s";
_[1].version = "1.0";
_[1].description = "airport -s command parser";
_[1].author = "Kelly Brazil";
_[1].author_email = "kellyjonbrazil@gmail.com";
_[1].compatible = [];
_[1].compatible[0] = "darwin";
_[1].magic_commands = [];
_[1].magic_commands[0] = "airport -s";
_[2] = {};
_[2].name = "arp";
_[2].argument = "--arp";
_[2].version = "1.2";
_[2].description = "arp command parser";
_[2].author = "Kelly Brazil";
_[2].author_email = "kellyjonbrazil@gmail.com";
_[2].compatible = [];
_[2].compatible[0] = "linux";
_[2].compatible[1] = "aix";
_[2].compatible[2] = "freebsd";
_[2].compatible[3] = "darwin";
_[2].magic_commands = [];
_[2].magic_commands[0] = "arp";
_[3] = {};
_[3].name = "blkid";
_[3].argument = "--blkid";
_[3].version = "1.0";
_[3].description = "blkid command parser";
_[3].author = "Kelly Brazil";
_[3].author_email = "kellyjonbrazil@gmail.com";
_[3].compatible = [];
_[3].compatible[0] = "linux";
_[3].magic_commands = [];
_[3].magic_commands[0] = "blkid";
_[4] = {};
_[4].name = "crontab";
_[4].argument = "--crontab";
_[4].version = "1.1";
_[4].description = "crontab command and file parser";
_[4].author = "Kelly Brazil";
_[4].author_email = "kellyjonbrazil@gmail.com";
_[4].compatible = [];
_[4].compatible[0] = "linux";
_[4].compatible[1] = "darwin";
_[4].compatible[2] = "aix";
_[4].compatible[3] = "freebsd";
_[4].magic_commands = [];
_[4].magic_commands[0] = "crontab";
_[5] = {};
_[5].name = "crontab_u";
_[5].argument = "--crontab-u";
_[5].version = "1.0";
_[5].description = "crontab file parser with user support";
_[5].author = "Kelly Brazil";
_[5].author_email = "kellyjonbrazil@gmail.com";
_[5].compatible = [];
_[5].compatible[0] = "linux";
_[5].compatible[1] = "darwin";
_[5].compatible[2] = "aix";
_[5].compatible[3] = "freebsd";
_[6] = {};
_[6].name = "csv";
_[6].argument = "--csv";
_[6].version = "1.0";
_[6].description = "CSV file parser";
_[6].author = "Kelly Brazil";
_[6].author_email = "kellyjonbrazil@gmail.com";
_[6].details = "Using the python standard csv library";
_[6].compatible = [];
_[6].compatible[0] = "linux";
_[6].compatible[1] = "darwin";
_[6].compatible[2] = "cygwin";
_[6].compatible[3] = "win32";
_[6].compatible[4] = "aix";
_[6].compatible[5] = "freebsd";
_[7] = {};
_[7].name = "df";
_[7].argument = "--df";
_[7].version = "1.1";
_[7].description = "df command parser";
_[7].author = "Kelly Brazil";
_[7].author_email = "kellyjonbrazil@gmail.com";
_[7].compatible = [];
_[7].compatible[0] = "linux";
_[7].compatible[1] = "darwin";
_[7].magic_commands = [];
_[7].magic_commands[0] = "df";
_[8] = {};
_[8].name = "dig";
_[8].argument = "--dig";
_[8].version = "1.1";
_[8].description = "dig command parser";
_[8].author = "Kelly Brazil";
_[8].author_email = "kellyjonbrazil@gmail.com";
_[8].compatible = [];
_[8].compatible[0] = "linux";
_[8].compatible[1] = "aix";
_[8].compatible[2] = "freebsd";
_[8].compatible[3] = "darwin";
_[8].magic_commands = [];
_[8].magic_commands[0] = "dig";
_[9] = {};
_[9].name = "du";
_[9].argument = "--du";
_[9].version = "1.1";
_[9].description = "du command parser";
_[9].author = "Kelly Brazil";
_[9].author_email = "kellyjonbrazil@gmail.com";
_[9].compatible = [];
_[9].compatible[0] = "linux";
_[9].compatible[1] = "darwin";
_[9].compatible[2] = "aix";
_[9].compatible[3] = "freebsd";
_[9].magic_commands = [];
_[9].magic_commands[0] = "du";
_[10] = {};
_[10].name = "env";
_[10].argument = "--env";
_[10].version = "1.1";
_[10].description = "env command parser";
_[10].author = "Kelly Brazil";
_[10].author_email = "kellyjonbrazil@gmail.com";
_[10].compatible = [];
_[10].compatible[0] = "linux";
_[10].compatible[1] = "darwin";
_[10].compatible[2] = "cygwin";
_[10].compatible[3] = "win32";
_[10].compatible[4] = "aix";
_[10].compatible[5] = "freebsd";
_[10].magic_commands = [];
_[10].magic_commands[0] = "env";
_[11] = {};
_[11].name = "file";
_[11].argument = "--file";
_[11].version = "1.1";
_[11].description = "file command parser";
_[11].author = "Kelly Brazil";
_[11].author_email = "kellyjonbrazil@gmail.com";
_[11].compatible = [];
_[11].compatible[0] = "linux";
_[11].compatible[1] = "aix";
_[11].compatible[2] = "freebsd";
_[11].compatible[3] = "darwin";
_[11].magic_commands = [];
_[11].magic_commands[0] = "file";
_[12] = {};
_[12].name = "free";
_[12].argument = "--free";
_[12].version = "1.0";
_[12].description = "free command parser";
_[12].author = "Kelly Brazil";
_[12].author_email = "kellyjonbrazil@gmail.com";
_[12].compatible = [];
_[12].compatible[0] = "linux";
_[12].magic_commands = [];
_[12].magic_commands[0] = "free";
_[13] = {};
_[13].name = "fstab";
_[13].argument = "--fstab";
_[13].version = "1.0";
_[13].description = "fstab file parser";
_[13].author = "Kelly Brazil";
_[13].author_email = "kellyjonbrazil@gmail.com";
_[13].compatible = [];
_[13].compatible[0] = "linux";
_[14] = {};
_[14].name = "group";
_[14].argument = "--group";
_[14].version = "1.0";
_[14].description = "/etc/group file parser";
_[14].author = "Kelly Brazil";
_[14].author_email = "kellyjonbrazil@gmail.com";
_[14].compatible = [];
_[14].compatible[0] = "linux";
_[14].compatible[1] = "darwin";
_[14].compatible[2] = "aix";
_[14].compatible[3] = "freebsd";
_[15] = {};
_[15].name = "gshadow";
_[15].argument = "--gshadow";
_[15].version = "1.0";
_[15].description = "/etc/gshadow file parser";
_[15].author = "Kelly Brazil";
_[15].author_email = "kellyjonbrazil@gmail.com";
_[15].compatible = [];
_[15].compatible[0] = "linux";
_[15].compatible[1] = "aix";
_[15].compatible[2] = "freebsd";
_[16] = {};
_[16].name = "history";
_[16].argument = "--history";
_[16].version = "1.2";
_[16].description = "history command parser";
_[16].author = "Kelly Brazil";
_[16].author_email = "kellyjonbrazil@gmail.com";
_[16].details = "Optimizations by https://github.com/philippeitis";
_[16].compatible = [];
_[16].compatible[0] = "linux";
_[16].compatible[1] = "darwin";
_[16].compatible[2] = "cygwin";
_[16].compatible[3] = "aix";
_[16].compatible[4] = "freebsd";
_[17] = {};
_[17].name = "hosts";
_[17].argument = "--hosts";
_[17].version = "1.0";
_[17].description = "/etc/hosts file parser";
_[17].author = "Kelly Brazil";
_[17].author_email = "kellyjonbrazil@gmail.com";
_[17].compatible = [];
_[17].compatible[0] = "linux";
_[17].compatible[1] = "darwin";
_[17].compatible[2] = "cygwin";
_[17].compatible[3] = "win32";
_[17].compatible[4] = "aix";
_[17].compatible[5] = "freebsd";
_[18] = {};
_[18].name = "id";
_[18].argument = "--id";
_[18].version = "1.0";
_[18].description = "id command parser";
_[18].author = "Kelly Brazil";
_[18].author_email = "kellyjonbrazil@gmail.com";
_[18].compatible = [];
_[18].compatible[0] = "linux";
_[18].compatible[1] = "darwin";
_[18].compatible[2] = "aix";
_[18].compatible[3] = "freebsd";
_[18].magic_commands = [];
_[18].magic_commands[0] = "id";
_[19] = {};
_[19].name = "ifconfig";
_[19].argument = "--ifconfig";
_[19].version = "1.5";
_[19].description = "ifconfig command parser";
_[19].author = "Kelly Brazil";
_[19].author_email = "kellyjonbrazil@gmail.com";
_[19].details = "Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser";
_[19].compatible = [];
_[19].compatible[0] = "linux";
_[19].compatible[1] = "aix";
_[19].compatible[2] = "freebsd";
_[19].compatible[3] = "darwin";
_[19].magic_commands = [];
_[19].magic_commands[0] = "ifconfig";
_[20] = {};
_[20].name = "ini";
_[20].argument = "--ini";
_[20].version = "1.0";
_[20].description = "INI file parser";
_[20].author = "Kelly Brazil";
_[20].author_email = "kellyjonbrazil@gmail.com";
_[20].details = "Using configparser from the standard library";
_[20].compatible = [];
_[20].compatible[0] = "linux";
_[20].compatible[1] = "darwin";
_[20].compatible[2] = "cygwin";
_[20].compatible[3] = "win32";
_[20].compatible[4] = "aix";
_[20].compatible[5] = "freebsd";
_[21] = {};
_[21].name = "iptables";
_[21].argument = "--iptables";
_[21].version = "1.1";
_[21].description = "iptables command parser";
_[21].author = "Kelly Brazil";
_[21].author_email = "kellyjonbrazil@gmail.com";
_[21].compatible = [];
_[21].compatible[0] = "linux";
_[21].magic_commands = [];
_[21].magic_commands[0] = "iptables";
_[22] = {};
_[22].name = "jobs";
_[22].argument = "--jobs";
_[22].version = "1.0";
_[22].description = "jobs command parser";
_[22].author = "Kelly Brazil";
_[22].author_email = "kellyjonbrazil@gmail.com";
_[22].compatible = [];
_[22].compatible[0] = "linux";
_[22].compatible[1] = "darwin";
_[22].compatible[2] = "cygwin";
_[22].compatible[3] = "aix";
_[22].compatible[4] = "freebsd";
_[22].magic_commands = [];
_[22].magic_commands[0] = "jobs";
_[23] = {};
_[23].name = "last";
_[23].argument = "--last";
_[23].version = "1.0";
_[23].description = "last and lastb command parser";
_[23].author = "Kelly Brazil";
_[23].author_email = "kellyjonbrazil@gmail.com";
_[23].compatible = [];
_[23].compatible[0] = "linux";
_[23].compatible[1] = "darwin";
_[23].compatible[2] = "aix";
_[23].compatible[3] = "freebsd";
_[23].magic_commands = [];
_[23].magic_commands[0] = "last";
_[23].magic_commands[1] = "lastb";
_[24] = {};
_[24].name = "ls";
_[24].argument = "--ls";
_[24].version = "1.3";
_[24].description = "ls command parser";
_[24].author = "Kelly Brazil";
_[24].author_email = "kellyjonbrazil@gmail.com";
_[24].compatible = [];
_[24].compatible[0] = "linux";
_[24].compatible[1] = "darwin";
_[24].compatible[2] = "cygwin";
_[24].compatible[3] = "aix";
_[24].compatible[4] = "freebsd";
_[24].magic_commands = [];
_[24].magic_commands[0] = "ls";
_[25] = {};
_[25].name = "lsblk";
_[25].argument = "--lsblk";
_[25].version = "1.3";
_[25].description = "lsblk command parser";
_[25].author = "Kelly Brazil";
_[25].author_email = "kellyjonbrazil@gmail.com";
_[25].compatible = [];
_[25].compatible[0] = "linux";
_[25].magic_commands = [];
_[25].magic_commands[0] = "lsblk";
_[26] = {};
_[26].name = "lsmod";
_[26].argument = "--lsmod";
_[26].version = "1.1";
_[26].description = "lsmod command parser";
_[26].author = "Kelly Brazil";
_[26].author_email = "kellyjonbrazil@gmail.com";
_[26].compatible = [];
_[26].compatible[0] = "linux";
_[26].magic_commands = [];
_[26].magic_commands[0] = "lsmod";
_[27] = {};
_[27].name = "lsof";
_[27].argument = "--lsof";
_[27].version = "1.0";
_[27].description = "lsof command parser";
_[27].author = "Kelly Brazil";
_[27].author_email = "kellyjonbrazil@gmail.com";
_[27].compatible = [];
_[27].compatible[0] = "linux";
_[27].magic_commands = [];
_[27].magic_commands[0] = "lsof";
_[28] = {};
_[28].name = "mount";
_[28].argument = "--mount";
_[28].version = "1.1";
_[28].description = "mount command parser";
_[28].author = "Kelly Brazil";
_[28].author_email = "kellyjonbrazil@gmail.com";
_[28].compatible = [];
_[28].compatible[0] = "linux";
_[28].compatible[1] = "darwin";
_[28].magic_commands = [];
_[28].magic_commands[0] = "mount";
_[29] = {};
_[29].name = "netstat";
_[29].argument = "--netstat";
_[29].version = "1.2";
_[29].description = "netstat command parser";
_[29].author = "Kelly Brazil";
_[29].author_email = "kellyjonbrazil@gmail.com";
_[29].compatible = [];
_[29].compatible[0] = "linux";
_[29].magic_commands = [];
_[29].magic_commands[0] = "netstat";
_[30] = {};
_[30].name = "ntpq";
_[30].argument = "--ntpq";
_[30].version = "1.0";
_[30].description = "ntpq -p command parser";
_[30].author = "Kelly Brazil";
_[30].author_email = "kellyjonbrazil@gmail.com";
_[30].compatible = [];
_[30].compatible[0] = "linux";
_[30].magic_commands = [];
_[30].magic_commands[0] = "ntpq";
_[31] = {};
_[31].name = "passwd";
_[31].argument = "--passwd";
_[31].version = "1.0";
_[31].description = "/etc/passwd file parser";
_[31].author = "Kelly Brazil";
_[31].author_email = "kellyjonbrazil@gmail.com";
_[31].compatible = [];
_[31].compatible[0] = "linux";
_[31].compatible[1] = "darwin";
_[31].compatible[2] = "aix";
_[31].compatible[3] = "freebsd";
_[32] = {};
_[32].name = "pip_list";
_[32].argument = "--pip-list";
_[32].version = "1.0";
_[32].description = "pip list command parser";
_[32].author = "Kelly Brazil";
_[32].author_email = "kellyjonbrazil@gmail.com";
_[32].compatible = [];
_[32].compatible[0] = "linux";
_[32].compatible[1] = "darwin";
_[32].compatible[2] = "cygwin";
_[32].compatible[3] = "win32";
_[32].compatible[4] = "aix";
_[32].compatible[5] = "freebsd";
_[32].magic_commands = [];
_[32].magic_commands[0] = "pip list";
_[32].magic_commands[1] = "pip3 list";
_[33] = {};
_[33].name = "pip_show";
_[33].argument = "--pip-show";
_[33].version = "1.0";
_[33].description = "pip show command parser";
_[33].author = "Kelly Brazil";
_[33].author_email = "kellyjonbrazil@gmail.com";
_[33].compatible = [];
_[33].compatible[0] = "linux";
_[33].compatible[1] = "darwin";
_[33].compatible[2] = "cygwin";
_[33].compatible[3] = "win32";
_[33].compatible[4] = "aix";
_[33].compatible[5] = "freebsd";
_[33].magic_commands = [];
_[33].magic_commands[0] = "pip show";
_[33].magic_commands[1] = "pip3 show";
_[34] = {};
_[34].name = "ps";
_[34].argument = "--ps";
_[34].version = "1.1";
_[34].description = "ps command parser";
_[34].author = "Kelly Brazil";
_[34].author_email = "kellyjonbrazil@gmail.com";
_[34].compatible = [];
_[34].compatible[0] = "linux";
_[34].compatible[1] = "darwin";
_[34].compatible[2] = "cygwin";
_[34].compatible[3] = "aix";
_[34].compatible[4] = "freebsd";
_[34].magic_commands = [];
_[34].magic_commands[0] = "ps";
_[35] = {};
_[35].name = "route";
_[35].argument = "--route";
_[35].version = "1.0";
_[35].description = "route command parser";
_[35].author = "Kelly Brazil";
_[35].author_email = "kellyjonbrazil@gmail.com";
_[35].compatible = [];
_[35].compatible[0] = "linux";
_[35].magic_commands = [];
_[35].magic_commands[0] = "route";
_[36] = {};
_[36].name = "shadow";
_[36].argument = "--shadow";
_[36].version = "1.0";
_[36].description = "/etc/shadow file parser";
_[36].author = "Kelly Brazil";
_[36].author_email = "kellyjonbrazil@gmail.com";
_[36].compatible = [];
_[36].compatible[0] = "linux";
_[36].compatible[1] = "darwin";
_[36].compatible[2] = "aix";
_[36].compatible[3] = "freebsd";
_[37] = {};
_[37].name = "ss";
_[37].argument = "--ss";
_[37].version = "1.0";
_[37].description = "ss command parser";
_[37].author = "Kelly Brazil";
_[37].author_email = "kellyjonbrazil@gmail.com";
_[37].compatible = [];
_[37].compatible[0] = "linux";
_[37].magic_commands = [];
_[37].magic_commands[0] = "ss";
_[38] = {};
_[38].name = "stat";
_[38].argument = "--stat";
_[38].version = "1.0";
_[38].description = "stat command parser";
_[38].author = "Kelly Brazil";
_[38].author_email = "kellyjonbrazil@gmail.com";
_[38].compatible = [];
_[38].compatible[0] = "linux";
_[38].magic_commands = [];
_[38].magic_commands[0] = "stat";
_[39] = {};
_[39].name = "systemctl";
_[39].argument = "--systemctl";
_[39].version = "1.0";
_[39].description = "systemctl command parser";
_[39].author = "Kelly Brazil";
_[39].author_email = "kellyjonbrazil@gmail.com";
_[39].compatible = [];
_[39].compatible[0] = "linux";
_[39].magic_commands = [];
_[39].magic_commands[0] = "systemctl";
_[40] = {};
_[40].name = "systemctl_lj";
_[40].argument = "--systemctl-lj";
_[40].version = "1.0";
_[40].description = "systemctl list-jobs command parser";
_[40].author = "Kelly Brazil";
_[40].author_email = "kellyjonbrazil@gmail.com";
_[40].compatible = [];
_[40].compatible[0] = "linux";
_[40].magic_commands = [];
_[40].magic_commands[0] = "systemctl list-jobs";
_[41] = {};
_[41].name = "systemctl_ls";
_[41].argument = "--systemctl-ls";
_[41].version = "1.0";
_[41].description = "systemctl list-sockets command parser";
_[41].author = "Kelly Brazil";
_[41].author_email = "kellyjonbrazil@gmail.com";
_[41].compatible = [];
_[41].compatible[0] = "linux";
_[41].magic_commands = [];
_[41].magic_commands[0] = "systemctl list-sockets";
_[42] = {};
_[42].name = "systemctl_luf";
_[42].argument = "--systemctl-luf";
_[42].version = "1.0";
_[42].description = "systemctl list-unit-files command parser";
_[42].author = "Kelly Brazil";
_[42].author_email = "kellyjonbrazil@gmail.com";
_[42].compatible = [];
_[42].compatible[0] = "linux";
_[42].magic_commands = [];
_[42].magic_commands[0] = "systemctl list-unit-files";
_[43] = {};
_[43].name = "timedatectl";
_[43].argument = "--timedatectl";
_[43].version = "1.0";
_[43].description = "timedatectl status command parser";
_[43].author = "Kelly Brazil";
_[43].author_email = "kellyjonbrazil@gmail.com";
_[43].compatible = [];
_[43].compatible[0] = "linux";
_[43].magic_commands = [];
_[43].magic_commands[0] = "timedatectl";
_[43].magic_commands[1] = "timedatectl status";
_[44] = {};
_[44].name = "uname";
_[44].argument = "--uname";
_[44].version = "1.1";
_[44].description = "uname -a command parser";
_[44].author = "Kelly Brazil";
_[44].author_email = "kellyjonbrazil@gmail.com";
_[44].compatible = [];
_[44].compatible[0] = "linux";
_[44].compatible[1] = "darwin";
_[44].magic_commands = [];
_[44].magic_commands[0] = "uname";
_[45] = {};
_[45].name = "uptime";
_[45].argument = "--uptime";
_[45].version = "1.0";
_[45].description = "uptime command parser";
_[45].author = "Kelly Brazil";
_[45].author_email = "kellyjonbrazil@gmail.com";
_[45].compatible = [];
_[45].compatible[0] = "linux";
_[45].compatible[1] = "darwin";
_[45].compatible[2] = "cygwin";
_[45].compatible[3] = "aix";
_[45].compatible[4] = "freebsd";
_[45].magic_commands = [];
_[45].magic_commands[0] = "uptime";
_[46] = {};
_[46].name = "w";
_[46].argument = "--w";
_[46].version = "1.0";
_[46].description = "w command parser";
_[46].author = "Kelly Brazil";
_[46].author_email = "kellyjonbrazil@gmail.com";
_[46].compatible = [];
_[46].compatible[0] = "linux";
_[46].compatible[1] = "darwin";
_[46].compatible[2] = "cygwin";
_[46].compatible[3] = "aix";
_[46].compatible[4] = "freebsd";
_[46].magic_commands = [];
_[46].magic_commands[0] = "w";
_[47] = {};
_[47].name = "who";
_[47].argument = "--who";
_[47].version = "1.0";
_[47].description = "who command parser";
_[47].author = "Kelly Brazil";
_[47].author_email = "kellyjonbrazil@gmail.com";
_[47].compatible = [];
_[47].compatible[0] = "linux";
_[47].compatible[1] = "darwin";
_[47].compatible[2] = "cygwin";
_[47].compatible[3] = "aix";
_[47].compatible[4] = "freebsd";
_[47].magic_commands = [];
_[47].magic_commands[0] = "who";
_[48] = {};
_[48].name = "xml";
_[48].argument = "--xml";
_[48].version = "1.0";
_[48].description = "XML file parser";
_[48].author = "Kelly Brazil";
_[48].author_email = "kellyjonbrazil@gmail.com";
_[48].details = "Using the xmltodict library at https://github.com/martinblech/xmltodict";
_[48].compatible = [];
_[48].compatible[0] = "linux";
_[48].compatible[1] = "darwin";
_[48].compatible[2] = "cygwin";
_[48].compatible[3] = "win32";
_[48].compatible[4] = "aix";
_[48].compatible[5] = "freebsd";
_[49] = {};
_[49].name = "yaml";
_[49].argument = "--yaml";
_[49].version = "1.0";
_[49].description = "YAML file parser";
_[49].author = "Kelly Brazil";
_[49].author_email = "kellyjonbrazil@gmail.com";
_[49].details = "Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml";
_[49].compatible = [];
_[49].compatible[0] = "linux";
_[49].compatible[1] = "darwin";
_[49].compatible[2] = "cygwin";
_[49].compatible[3] = "win32";
_[49].compatible[4] = "aix";
_[49].compatible[5] = "freebsd";
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-s', '_.parsers']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_c_parsers(self):
        """
        Test jc -a | jello -c '_["parsers"]'
        """
        expected = '''[{"name":"airport","argument":"--airport","version":"1.0","description":"airport -I command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -I"]},{"name":"airport_s","argument":"--airport-s","version":"1.0","description":"airport -s command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -s"]},{"name":"arp","argument":"--arp","version":"1.2","description":"arp command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["arp"]},{"name":"blkid","argument":"--blkid","version":"1.0","description":"blkid command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["blkid"]},{"name":"crontab","argument":"--crontab","version":"1.1","description":"crontab command and file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["crontab"]},{"name":"crontab_u","argument":"--crontab-u","version":"1.0","description":"crontab file parser with user support","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"csv","argument":"--csv","version":"1.0","description":"CSV file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the python standard csv library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"df","argument":"--df","version":"1.1","description":"df command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["df"]},{"name":"dig","argument":"--dig","version":"1.1","description":"dig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["dig"]},{"name":"du","argument":"--du","version":"1.1","description":"du command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["du"]},{"name":"env","argument":"--env","version":"1.1","description":"env command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["env"]},{"name":"file","argument":"--file","version":"1.1","description":"file command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["file"]},{"name":"free","argument":"--free","version":"1.0","description":"free command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["free"]},{"name":"fstab","argument":"--fstab","version":"1.0","description":"fstab file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"]},{"name":"group","argument":"--group","version":"1.0","description":"/etc/group file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"gshadow","argument":"--gshadow","version":"1.0","description":"/etc/gshadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd"]},{"name":"history","argument":"--history","version":"1.2","description":"history command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Optimizations by https://github.com/philippeitis","compatible":["linux","darwin","cygwin","aix","freebsd"]},{"name":"hosts","argument":"--hosts","version":"1.0","description":"/etc/hosts file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"id","argument":"--id","version":"1.0","description":"id command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["id"]},{"name":"ifconfig","argument":"--ifconfig","version":"1.5","description":"ifconfig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["ifconfig"]},{"name":"ini","argument":"--ini","version":"1.0","description":"INI file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using configparser from the standard library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"iptables","argument":"--iptables","version":"1.1","description":"iptables command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["iptables"]},{"name":"jobs","argument":"--jobs","version":"1.0","description":"jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["jobs"]},{"name":"last","argument":"--last","version":"1.0","description":"last and lastb command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["last","lastb"]},{"name":"ls","argument":"--ls","version":"1.3","description":"ls command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ls"]},{"name":"lsblk","argument":"--lsblk","version":"1.3","description":"lsblk command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsblk"]},{"name":"lsmod","argument":"--lsmod","version":"1.1","description":"lsmod command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsmod"]},{"name":"lsof","argument":"--lsof","version":"1.0","description":"lsof command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsof"]},{"name":"mount","argument":"--mount","version":"1.1","description":"mount command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["mount"]},{"name":"netstat","argument":"--netstat","version":"1.2","description":"netstat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["netstat"]},{"name":"ntpq","argument":"--ntpq","version":"1.0","description":"ntpq -p command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ntpq"]},{"name":"passwd","argument":"--passwd","version":"1.0","description":"/etc/passwd file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"pip_list","argument":"--pip-list","version":"1.0","description":"pip list command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip list","pip3 list"]},{"name":"pip_show","argument":"--pip-show","version":"1.0","description":"pip show command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip show","pip3 show"]},{"name":"ps","argument":"--ps","version":"1.1","description":"ps command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ps"]},{"name":"route","argument":"--route","version":"1.0","description":"route command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["route"]},{"name":"shadow","argument":"--shadow","version":"1.0","description":"/etc/shadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"ss","argument":"--ss","version":"1.0","description":"ss command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ss"]},{"name":"stat","argument":"--stat","version":"1.0","description":"stat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["stat"]},{"name":"systemctl","argument":"--systemctl","version":"1.0","description":"systemctl command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl"]},{"name":"systemctl_lj","argument":"--systemctl-lj","version":"1.0","description":"systemctl list-jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-jobs"]},{"name":"systemctl_ls","argument":"--systemctl-ls","version":"1.0","description":"systemctl list-sockets command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-sockets"]},{"name":"systemctl_luf","argument":"--systemctl-luf","version":"1.0","description":"systemctl list-unit-files command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-unit-files"]},{"name":"timedatectl","argument":"--timedatectl","version":"1.0","description":"timedatectl status command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["timedatectl","timedatectl status"]},{"name":"uname","argument":"--uname","version":"1.1","description":"uname -a command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["uname"]},{"name":"uptime","argument":"--uptime","version":"1.0","description":"uptime command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["uptime"]},{"name":"w","argument":"--w","version":"1.0","description":"w command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["w"]},{"name":"who","argument":"--who","version":"1.0","description":"who command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["who"]},{"name":"xml","argument":"--xml","version":"1.0","description":"XML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the xmltodict library at https://github.com/martinblech/xmltodict","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"yaml","argument":"--yaml","version":"1.0","description":"YAML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}]
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-c', '_["parsers"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_c_parsers_dot(self):
        """
        Test jc -a | jello -c _.parsers
        """
        expected = '''[{"name":"airport","argument":"--airport","version":"1.0","description":"airport -I command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -I"]},{"name":"airport_s","argument":"--airport-s","version":"1.0","description":"airport -s command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -s"]},{"name":"arp","argument":"--arp","version":"1.2","description":"arp command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["arp"]},{"name":"blkid","argument":"--blkid","version":"1.0","description":"blkid command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["blkid"]},{"name":"crontab","argument":"--crontab","version":"1.1","description":"crontab command and file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["crontab"]},{"name":"crontab_u","argument":"--crontab-u","version":"1.0","description":"crontab file parser with user support","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"csv","argument":"--csv","version":"1.0","description":"CSV file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the python standard csv library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"df","argument":"--df","version":"1.1","description":"df command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["df"]},{"name":"dig","argument":"--dig","version":"1.1","description":"dig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["dig"]},{"name":"du","argument":"--du","version":"1.1","description":"du command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["du"]},{"name":"env","argument":"--env","version":"1.1","description":"env command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["env"]},{"name":"file","argument":"--file","version":"1.1","description":"file command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["file"]},{"name":"free","argument":"--free","version":"1.0","description":"free command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["free"]},{"name":"fstab","argument":"--fstab","version":"1.0","description":"fstab file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"]},{"name":"group","argument":"--group","version":"1.0","description":"/etc/group file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"gshadow","argument":"--gshadow","version":"1.0","description":"/etc/gshadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd"]},{"name":"history","argument":"--history","version":"1.2","description":"history command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Optimizations by https://github.com/philippeitis","compatible":["linux","darwin","cygwin","aix","freebsd"]},{"name":"hosts","argument":"--hosts","version":"1.0","description":"/etc/hosts file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"id","argument":"--id","version":"1.0","description":"id command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["id"]},{"name":"ifconfig","argument":"--ifconfig","version":"1.5","description":"ifconfig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["ifconfig"]},{"name":"ini","argument":"--ini","version":"1.0","description":"INI file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using configparser from the standard library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"iptables","argument":"--iptables","version":"1.1","description":"iptables command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["iptables"]},{"name":"jobs","argument":"--jobs","version":"1.0","description":"jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["jobs"]},{"name":"last","argument":"--last","version":"1.0","description":"last and lastb command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["last","lastb"]},{"name":"ls","argument":"--ls","version":"1.3","description":"ls command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ls"]},{"name":"lsblk","argument":"--lsblk","version":"1.3","description":"lsblk command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsblk"]},{"name":"lsmod","argument":"--lsmod","version":"1.1","description":"lsmod command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsmod"]},{"name":"lsof","argument":"--lsof","version":"1.0","description":"lsof command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsof"]},{"name":"mount","argument":"--mount","version":"1.1","description":"mount command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["mount"]},{"name":"netstat","argument":"--netstat","version":"1.2","description":"netstat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["netstat"]},{"name":"ntpq","argument":"--ntpq","version":"1.0","description":"ntpq -p command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ntpq"]},{"name":"passwd","argument":"--passwd","version":"1.0","description":"/etc/passwd file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"pip_list","argument":"--pip-list","version":"1.0","description":"pip list command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip list","pip3 list"]},{"name":"pip_show","argument":"--pip-show","version":"1.0","description":"pip show command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip show","pip3 show"]},{"name":"ps","argument":"--ps","version":"1.1","description":"ps command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ps"]},{"name":"route","argument":"--route","version":"1.0","description":"route command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["route"]},{"name":"shadow","argument":"--shadow","version":"1.0","description":"/etc/shadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]},{"name":"ss","argument":"--ss","version":"1.0","description":"ss command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ss"]},{"name":"stat","argument":"--stat","version":"1.0","description":"stat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["stat"]},{"name":"systemctl","argument":"--systemctl","version":"1.0","description":"systemctl command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl"]},{"name":"systemctl_lj","argument":"--systemctl-lj","version":"1.0","description":"systemctl list-jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-jobs"]},{"name":"systemctl_ls","argument":"--systemctl-ls","version":"1.0","description":"systemctl list-sockets command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-sockets"]},{"name":"systemctl_luf","argument":"--systemctl-luf","version":"1.0","description":"systemctl list-unit-files command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-unit-files"]},{"name":"timedatectl","argument":"--timedatectl","version":"1.0","description":"timedatectl status command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["timedatectl","timedatectl status"]},{"name":"uname","argument":"--uname","version":"1.1","description":"uname -a command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["uname"]},{"name":"uptime","argument":"--uptime","version":"1.0","description":"uptime command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["uptime"]},{"name":"w","argument":"--w","version":"1.0","description":"w command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["w"]},{"name":"who","argument":"--who","version":"1.0","description":"who command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["who"]},{"name":"xml","argument":"--xml","version":"1.0","description":"XML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the xmltodict library at https://github.com/martinblech/xmltodict","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]},{"name":"yaml","argument":"--yaml","version":"1.0","description":"YAML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}]
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-c', '_.parsers']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_l_parsers(self):
        """
        Test jc -a | jello -l '_["parsers"]'
        """
        expected = '''\
{"name":"airport","argument":"--airport","version":"1.0","description":"airport -I command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -I"]}
{"name":"airport_s","argument":"--airport-s","version":"1.0","description":"airport -s command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -s"]}
{"name":"arp","argument":"--arp","version":"1.2","description":"arp command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["arp"]}
{"name":"blkid","argument":"--blkid","version":"1.0","description":"blkid command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["blkid"]}
{"name":"crontab","argument":"--crontab","version":"1.1","description":"crontab command and file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["crontab"]}
{"name":"crontab_u","argument":"--crontab-u","version":"1.0","description":"crontab file parser with user support","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"csv","argument":"--csv","version":"1.0","description":"CSV file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the python standard csv library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"df","argument":"--df","version":"1.1","description":"df command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["df"]}
{"name":"dig","argument":"--dig","version":"1.1","description":"dig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["dig"]}
{"name":"du","argument":"--du","version":"1.1","description":"du command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["du"]}
{"name":"env","argument":"--env","version":"1.1","description":"env command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["env"]}
{"name":"file","argument":"--file","version":"1.1","description":"file command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["file"]}
{"name":"free","argument":"--free","version":"1.0","description":"free command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["free"]}
{"name":"fstab","argument":"--fstab","version":"1.0","description":"fstab file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"]}
{"name":"group","argument":"--group","version":"1.0","description":"/etc/group file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"gshadow","argument":"--gshadow","version":"1.0","description":"/etc/gshadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd"]}
{"name":"history","argument":"--history","version":"1.2","description":"history command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Optimizations by https://github.com/philippeitis","compatible":["linux","darwin","cygwin","aix","freebsd"]}
{"name":"hosts","argument":"--hosts","version":"1.0","description":"/etc/hosts file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"id","argument":"--id","version":"1.0","description":"id command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["id"]}
{"name":"ifconfig","argument":"--ifconfig","version":"1.5","description":"ifconfig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["ifconfig"]}
{"name":"ini","argument":"--ini","version":"1.0","description":"INI file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using configparser from the standard library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"iptables","argument":"--iptables","version":"1.1","description":"iptables command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["iptables"]}
{"name":"jobs","argument":"--jobs","version":"1.0","description":"jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["jobs"]}
{"name":"last","argument":"--last","version":"1.0","description":"last and lastb command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["last","lastb"]}
{"name":"ls","argument":"--ls","version":"1.3","description":"ls command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ls"]}
{"name":"lsblk","argument":"--lsblk","version":"1.3","description":"lsblk command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsblk"]}
{"name":"lsmod","argument":"--lsmod","version":"1.1","description":"lsmod command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsmod"]}
{"name":"lsof","argument":"--lsof","version":"1.0","description":"lsof command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsof"]}
{"name":"mount","argument":"--mount","version":"1.1","description":"mount command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["mount"]}
{"name":"netstat","argument":"--netstat","version":"1.2","description":"netstat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["netstat"]}
{"name":"ntpq","argument":"--ntpq","version":"1.0","description":"ntpq -p command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ntpq"]}
{"name":"passwd","argument":"--passwd","version":"1.0","description":"/etc/passwd file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"pip_list","argument":"--pip-list","version":"1.0","description":"pip list command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip list","pip3 list"]}
{"name":"pip_show","argument":"--pip-show","version":"1.0","description":"pip show command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip show","pip3 show"]}
{"name":"ps","argument":"--ps","version":"1.1","description":"ps command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ps"]}
{"name":"route","argument":"--route","version":"1.0","description":"route command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["route"]}
{"name":"shadow","argument":"--shadow","version":"1.0","description":"/etc/shadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"ss","argument":"--ss","version":"1.0","description":"ss command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ss"]}
{"name":"stat","argument":"--stat","version":"1.0","description":"stat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["stat"]}
{"name":"systemctl","argument":"--systemctl","version":"1.0","description":"systemctl command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl"]}
{"name":"systemctl_lj","argument":"--systemctl-lj","version":"1.0","description":"systemctl list-jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-jobs"]}
{"name":"systemctl_ls","argument":"--systemctl-ls","version":"1.0","description":"systemctl list-sockets command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-sockets"]}
{"name":"systemctl_luf","argument":"--systemctl-luf","version":"1.0","description":"systemctl list-unit-files command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-unit-files"]}
{"name":"timedatectl","argument":"--timedatectl","version":"1.0","description":"timedatectl status command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["timedatectl","timedatectl status"]}
{"name":"uname","argument":"--uname","version":"1.1","description":"uname -a command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["uname"]}
{"name":"uptime","argument":"--uptime","version":"1.0","description":"uptime command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["uptime"]}
{"name":"w","argument":"--w","version":"1.0","description":"w command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["w"]}
{"name":"who","argument":"--who","version":"1.0","description":"who command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["who"]}
{"name":"xml","argument":"--xml","version":"1.0","description":"XML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the xmltodict library at https://github.com/martinblech/xmltodict","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"yaml","argument":"--yaml","version":"1.0","description":"YAML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', '_["parsers"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_l_parsers_dot(self):
        """
        Test jc -a | jello -l _.parsers
        """
        expected = '''\
{"name":"airport","argument":"--airport","version":"1.0","description":"airport -I command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -I"]}
{"name":"airport_s","argument":"--airport-s","version":"1.0","description":"airport -s command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["darwin"],"magic_commands":["airport -s"]}
{"name":"arp","argument":"--arp","version":"1.2","description":"arp command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["arp"]}
{"name":"blkid","argument":"--blkid","version":"1.0","description":"blkid command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["blkid"]}
{"name":"crontab","argument":"--crontab","version":"1.1","description":"crontab command and file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["crontab"]}
{"name":"crontab_u","argument":"--crontab-u","version":"1.0","description":"crontab file parser with user support","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"csv","argument":"--csv","version":"1.0","description":"CSV file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the python standard csv library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"df","argument":"--df","version":"1.1","description":"df command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["df"]}
{"name":"dig","argument":"--dig","version":"1.1","description":"dig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["dig"]}
{"name":"du","argument":"--du","version":"1.1","description":"du command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["du"]}
{"name":"env","argument":"--env","version":"1.1","description":"env command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["env"]}
{"name":"file","argument":"--file","version":"1.1","description":"file command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["file"]}
{"name":"free","argument":"--free","version":"1.0","description":"free command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["free"]}
{"name":"fstab","argument":"--fstab","version":"1.0","description":"fstab file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"]}
{"name":"group","argument":"--group","version":"1.0","description":"/etc/group file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"gshadow","argument":"--gshadow","version":"1.0","description":"/etc/gshadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","aix","freebsd"]}
{"name":"history","argument":"--history","version":"1.2","description":"history command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Optimizations by https://github.com/philippeitis","compatible":["linux","darwin","cygwin","aix","freebsd"]}
{"name":"hosts","argument":"--hosts","version":"1.0","description":"/etc/hosts file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"id","argument":"--id","version":"1.0","description":"id command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["id"]}
{"name":"ifconfig","argument":"--ifconfig","version":"1.5","description":"ifconfig command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using ifconfig-parser package from https://github.com/KnightWhoSayNi/ifconfig-parser","compatible":["linux","aix","freebsd","darwin"],"magic_commands":["ifconfig"]}
{"name":"ini","argument":"--ini","version":"1.0","description":"INI file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using configparser from the standard library","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"iptables","argument":"--iptables","version":"1.1","description":"iptables command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["iptables"]}
{"name":"jobs","argument":"--jobs","version":"1.0","description":"jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["jobs"]}
{"name":"last","argument":"--last","version":"1.0","description":"last and lastb command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"],"magic_commands":["last","lastb"]}
{"name":"ls","argument":"--ls","version":"1.3","description":"ls command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ls"]}
{"name":"lsblk","argument":"--lsblk","version":"1.3","description":"lsblk command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsblk"]}
{"name":"lsmod","argument":"--lsmod","version":"1.1","description":"lsmod command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsmod"]}
{"name":"lsof","argument":"--lsof","version":"1.0","description":"lsof command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["lsof"]}
{"name":"mount","argument":"--mount","version":"1.1","description":"mount command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["mount"]}
{"name":"netstat","argument":"--netstat","version":"1.2","description":"netstat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["netstat"]}
{"name":"ntpq","argument":"--ntpq","version":"1.0","description":"ntpq -p command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ntpq"]}
{"name":"passwd","argument":"--passwd","version":"1.0","description":"/etc/passwd file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"pip_list","argument":"--pip-list","version":"1.0","description":"pip list command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip list","pip3 list"]}
{"name":"pip_show","argument":"--pip-show","version":"1.0","description":"pip show command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","win32","aix","freebsd"],"magic_commands":["pip show","pip3 show"]}
{"name":"ps","argument":"--ps","version":"1.1","description":"ps command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["ps"]}
{"name":"route","argument":"--route","version":"1.0","description":"route command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["route"]}
{"name":"shadow","argument":"--shadow","version":"1.0","description":"/etc/shadow file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","aix","freebsd"]}
{"name":"ss","argument":"--ss","version":"1.0","description":"ss command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["ss"]}
{"name":"stat","argument":"--stat","version":"1.0","description":"stat command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["stat"]}
{"name":"systemctl","argument":"--systemctl","version":"1.0","description":"systemctl command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl"]}
{"name":"systemctl_lj","argument":"--systemctl-lj","version":"1.0","description":"systemctl list-jobs command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-jobs"]}
{"name":"systemctl_ls","argument":"--systemctl-ls","version":"1.0","description":"systemctl list-sockets command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-sockets"]}
{"name":"systemctl_luf","argument":"--systemctl-luf","version":"1.0","description":"systemctl list-unit-files command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["systemctl list-unit-files"]}
{"name":"timedatectl","argument":"--timedatectl","version":"1.0","description":"timedatectl status command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux"],"magic_commands":["timedatectl","timedatectl status"]}
{"name":"uname","argument":"--uname","version":"1.1","description":"uname -a command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin"],"magic_commands":["uname"]}
{"name":"uptime","argument":"--uptime","version":"1.0","description":"uptime command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["uptime"]}
{"name":"w","argument":"--w","version":"1.0","description":"w command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["w"]}
{"name":"who","argument":"--who","version":"1.0","description":"who command parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","compatible":["linux","darwin","cygwin","aix","freebsd"],"magic_commands":["who"]}
{"name":"xml","argument":"--xml","version":"1.0","description":"XML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the xmltodict library at https://github.com/martinblech/xmltodict","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
{"name":"yaml","argument":"--yaml","version":"1.0","description":"YAML file parser","author":"Kelly Brazil","author_email":"kellyjonbrazil@gmail.com","details":"Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml","compatible":["linux","darwin","cygwin","win32","aix","freebsd"]}
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', '_.parsers']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_parsers_18(self):
        """
        Test jc -a | jello '_["parsers"][18]'
        """
        expected = '''\
{
  "name": "id",
  "argument": "--id",
  "version": "1.0",
  "description": "id command parser",
  "author": "Kelly Brazil",
  "author_email": "kellyjonbrazil@gmail.com",
  "compatible": [
    "linux",
    "darwin",
    "aix",
    "freebsd"
  ],
  "magic_commands": [
    "id"
  ]
}
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_["parsers"][18]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_parsers_18_dot(self):
        """
        Test jc -a | jello _.parsers[18]
        """
        expected = '''\
{
  "name": "id",
  "argument": "--id",
  "version": "1.0",
  "description": "id command parser",
  "author": "Kelly Brazil",
  "author_email": "kellyjonbrazil@gmail.com",
  "compatible": [
    "linux",
    "darwin",
    "aix",
    "freebsd"
  ],
  "magic_commands": [
    "id"
  ]
}
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_.parsers[18]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_s_parsers_18_dot(self):
        """
        Test jc -a | jello -s _.parsers[18]
        """
        expected = '''\
_ = {};
_.name = "id";
_.argument = "--id";
_.version = "1.0";
_.description = "id command parser";
_.author = "Kelly Brazil";
_.author_email = "kellyjonbrazil@gmail.com";
_.compatible = [];
_.compatible[0] = "linux";
_.compatible[1] = "darwin";
_.compatible[2] = "aix";
_.compatible[3] = "freebsd";
_.magic_commands = [];
_.magic_commands[0] = "id";
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-s', '_.parsers[18]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_parsers_18_name(self):
        """
        Test jc -a | jello '_["parsers"][18]["name"]'
        """
        expected = '"id"\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_["parsers"][18]["name"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_parsers_18_name_dot(self):
        """
        Test jc -a | jello _.parsers[18].name
        """
        expected = '"id"\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_.parsers[18].name']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_l_parsers_18_name(self):
        """
        Test jc -a | jello -l '_["parsers"][18]["name"]'
        """
        expected = '"id"\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', '_["parsers"][18]["name"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_l_parsers_18_name_dot(self):
        """
        Test jc -a | jello -l _.parsers[18].name
        """
        expected = '"id"\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', '_.parsers[18].name']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_r_parsers_18_name(self):
        """
        Test jc -a | jello -r '_["parsers"][18]["name"]'
        """
        expected = 'id\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-r', '_["parsers"][18]["name"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_r_parsers_18_name_dot(self):
        """
        Test jc -a | jello -r _.parsers[18].name
        """
        expected = 'id\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-r', '_.parsers[18].name']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_parsers_18_compatible(self):
        """
        Test jc -a | jello '_["parsers"][18]["compatible"]'
        """
        expected = '''\
[
  "linux",
  "darwin",
  "aix",
  "freebsd"
]
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_["parsers"][18]["compatible"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_parsers_18_compatible_dot(self):
        """
        Test jc -a | jello _.parsers[18].compatible
        """
        expected = '''\
[
  "linux",
  "darwin",
  "aix",
  "freebsd"
]
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_.parsers[18].compatible']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_s_parsers_18_compatible_dot(self):
        """
        Test jc -a | jello -s _.parsers[18].compatible
        """
        expected = '''\
_ = [];
_[0] = "linux";
_[1] = "darwin";
_[2] = "aix";
_[3] = "freebsd";
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-s', '_.parsers[18].compatible']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_c_parsers_18_compatible(self):
        """
        Test jc -a | jello -c '_["parsers"][18]["compatible"]'
        """
        expected = '["linux","darwin","aix","freebsd"]\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-c', '_["parsers"][18]["compatible"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_c_parsers_18_compatible_dot(self):
        """
        Test jc -a | jello -c _.parsers[18].compatible
        """
        expected = '["linux","darwin","aix","freebsd"]\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-c', '_.parsers[18].compatible']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_l_parsers_18_compatible(self):
        """
        Test jc -a | jello -l '_["parsers"][18]["compatible"]'
        """
        expected = '''\
"linux"
"darwin"
"aix"
"freebsd"
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', '_["parsers"][18]["compatible"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_l_parsers_18_compatible_dot(self):
        """
        Test jc -a | jello -l _.parsers[18].compatible
        """
        expected = '''\
"linux"
"darwin"
"aix"
"freebsd"
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', '_.parsers[18].compatible']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_lr_parsers_18_compatible(self):
        """
        Test jc -a | jello -lr '_["parsers"][18]["compatible"]'
        """
        expected = '''\
linux
darwin
aix
freebsd
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-lr', '_["parsers"][18]["compatible"]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_lr_parsers_18_compatible_dot(self):
        """
        Test jc -a | jello -lr _.parsers[18].compatible
        """
        expected = '''\
linux
darwin
aix
freebsd
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-lr', '_.parsers[18].compatible']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_c_list_comprehension(self):
        """
        Test jc -a | jello -c '[entry["name"] for entry in _["parsers"] if "darwin" in entry["compatible"]]'
        """
        expected = '["airport","airport_s","arp","crontab","crontab_u","csv","df","dig","du","env","file","group","history","hosts","id","ifconfig","ini","jobs","last","ls","mount","passwd","pip_list","pip_show","ps","shadow","uname","uptime","w","who","xml","yaml"]\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-c', '[entry["name"] for entry in _["parsers"] if "darwin" in entry["compatible"]]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_jc_a_c_list_comprehension_dot(self):
        """
        Test jc -a | jello -c '[entry.name for entry in _.parsers if "darwin" in entry.compatible]'
        """
        expected = '["airport","airport_s","arp","crontab","crontab_u","csv","df","dig","du","env","file","group","history","hosts","id","ifconfig","ini","jobs","last","ls","mount","passwd","pip_list","pip_show","ps","shadow","uname","uptime","w","who","xml","yaml"]\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-c', '[entry.name for entry in _.parsers if "darwin" in entry.compatible]']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.jc_a_output)
        self.assertEqual(f.getvalue(), expected)

    def test_twitter_jlines_to_json(self):
        """
        Test cat twitterdata.jlines | jello
        """
        expected = self.twitterdata_output

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.twitterdata)
        self.assertEqual(f.getvalue(), expected)

    def test_twitter_lines_table(self):
        """
        Test cat twitterdata.jlines | jello -l '\
                                      user_ids = set()
                                      result = []
                                      for tweet in _:
                                          user_ids.add(tweet["user"]["id"])
                                      for user in user_ids:
                                          user_profile = {}
                                          tweet_ids = []
                                          for tweet in _:
                                              if tweet["user"]["id"] == user:
                                                  user_profile.update({
                                                      "user_id": user,
                                                      "user_name": tweet["user"]["screen_name"],
                                                      "user_followers": tweet["user"]["followers_count"]})
                                                  tweet_ids.append(str(tweet["id"]))
                                          user_profile["tweet_ids"] = ";".join(tweet_ids)
                                          result.append(user_profile)
                                      result'
        """
        query = '''\
user_ids = set()
result = []
for tweet in _:
    user_ids.add(tweet["user"]["id"])
for user in sorted(user_ids):
    user_profile = {}
    tweet_ids = []
    for tweet in _:
        if tweet["user"]["id"] == user:
            user_profile.update({
                "user_id": user,
                "user_name": tweet["user"]["screen_name"],
                "user_followers": tweet["user"]["followers_count"]})
            tweet_ids.append(str(tweet["id"]))
    user_profile["tweet_ids"] = ";".join(tweet_ids)
    result.append(user_profile)
result
'''
        expected = self.twitter_table_output

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', query]
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.twitterdata)
        self.assertEqual(f.getvalue(), expected)

    def test_twitter_lines_table_schema(self):
        """
        Test cat twitterdata.jlines | jello -s '\
                                      user_ids = set()
                                      result = []
                                      for tweet in _:
                                          user_ids.add(tweet["user"]["id"])
                                      for user in sorted(user_ids):
                                          user_profile = {}
                                          tweet_ids = []
                                          for tweet in _:
                                              if tweet["user"]["id"] == user:
                                                  user_profile.update({
                                                      "user_id": user,
                                                      "user_name": tweet["user"]["screen_name"],
                                                      "user_followers": tweet["user"]["followers_count"]})
                                                  tweet_ids.append(str(tweet["id"]))
                                          user_profile["tweet_ids"] = ";".join(tweet_ids)
                                          result.append(user_profile)
                                      result'
        """
        query = '''\
user_ids = set()
result = []
for tweet in _:
    user_ids.add(tweet["user"]["id"])
for user in sorted(user_ids):
    user_profile = {}
    tweet_ids = []
    for tweet in _:
        if tweet["user"]["id"] == user:
            user_profile.update({
                "user_id": user,
                "user_name": tweet["user"]["screen_name"],
                "user_followers": tweet["user"]["followers_count"]})
            tweet_ids.append(str(tweet["id"]))
    user_profile["tweet_ids"] = ";".join(tweet_ids)
    result.append(user_profile)
result
'''
        expected = self.twitter_table_output_schema

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-s', query]
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.twitterdata)
        self.assertEqual(f.getvalue(), expected)

    def test_twitter_lines_table_dot(self):
        """
        Test cat twitterdata.jlines | jello -l '\
                                      user_ids = set()
                                      result = []
                                      for tweet in _:
                                          user_ids.add(tweet.user.id)
                                      for user in user_ids:
                                          user_profile = {}
                                          tweet_ids = []
                                          for tweet in _:
                                              if tweet.user.id == user:
                                                  user_profile.update({
                                                      "user_id": user,
                                                      "user_name": tweet.user.screen_name,
                                                      "user_followers": tweet.user.followers_count})
                                                  tweet_ids.append(str(tweet.id))
                                          user_profile.tweet_ids = ";".join(tweet_ids)
                                          result.append(user_profile)
                                      result'
        """
        query = '''\
user_ids = set()
result = []
for tweet in _:
  user_ids.add(tweet.user.id)
for user in sorted(user_ids):
  user_profile = {}
  tweet_ids = []
  for tweet in _:
      if tweet.user.id == user:
          user_profile.update({
              "user_id": user,
              "user_name": tweet.user.screen_name,
              "user_followers": tweet.user.followers_count})
          tweet_ids.append(str(tweet.id))
  user_profile["tweet_ids"] = ";".join(tweet_ids)
  result.append(user_profile)
result
'''
        expected = self.twitter_table_output

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-l', query]
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=self.twitterdata)
        self.assertEqual(f.getvalue(), expected)


    def test_scope_with_comprehension(self):
        """
        fix for https://github.com/kellyjonbrazil/jello/issues/46
        """
        sample = '''\
        {
          "foods": [
            { "name": "carrot" },
            { "name": "banana" }
          ],
          "people": [
            { "name": "alice", "likes": "apples" },
            { "name": "bob", "likes": "banana" },
            { "name": "carrol", "likes": "carrot" },
            { "name": "dave", "likes": "donuts" }
          ]
        }'''
        query = '''\
foods = set(f.name for f in _.foods)
[p.name for p in _.people if p.likes not in foods]'''
        expected = '''[
  "alice",
  "dave"
]
'''

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', query]
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)
        self.assertEqual(f.getvalue(), expected)

    def test_scope_with_comprehension2(self):
        """
        fix for https://github.com/kellyjonbrazil/jello/issues/46
        """
        sample = '''\
        {
          "foods": [
            { "name": "carrot" },
            { "name": "banana" }
          ],
          "people": [
            { "name": "alice", "likes": "apples" },
            { "name": "bob", "likes": "banana" },
            { "name": "carrol", "likes": "carrot" },
            { "name": "dave", "likes": "donuts" }
          ]
        }'''
        query = '''\
[p.name for p in _.people if p.likes not in (f.name for f in _.foods)]'''
        expected = '''[
  "alice",
  "dave"
]
'''

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', query]
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)
        self.assertEqual(f.getvalue(), expected)


    def test_yield(self):
        sample = '''[1, 2, 3, 4]'''
        query = '''\
for i in _:
  yield i
'''
        expected = '''[
  1,
  2,
  3,
  4
]
'''

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', query]
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)
        self.assertEqual(f.getvalue(), expected)


    def test_yield_from(self):
        sample = '''[[1, 2], [3, 4]]'''
        query = '''\
for l in _:
  yield from l
'''
        expected = '''[
  1,
  2,
  3,
  4
]
'''

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', query]
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)
        self.assertEqual(f.getvalue(), expected)


    def test_initialization_file(self):

        # patch read_file function to mock initialization file
        old_read_file = copy.copy(jello.lib.read_file)
        jello.lib.read_file = lambda x: 'init_var = "test"'

        sample = '''{"a": "hello world"}'''
        expected = '"test"\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-i', 'init_var']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)

        jello.lib.read_file = old_read_file
        self.assertEqual(f.getvalue(), expected)


    def test_query_file(self):

        # patch read_file function to mock initialization file
        old_read_file = copy.copy(jello.cli.read_file)
        jello.cli.read_file = lambda x: 'init_var = "test"\ninit_var'

        sample = '''{"a": "hello world"}'''
        expected = '"test"\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-q', 'myqueryfile']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)

        jello.cli.read_file = old_read_file
        self.assertEqual(f.getvalue(), expected)


    def test_data_file(self):

        # patch read_file function to mock initialization file
        old_read_file = copy.copy(jello.cli.read_file)
        jello.lib.read_file = lambda x: '''{"a": "hello world"}'''

        sample = ''
        expected = '"hello world"\n'

        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '_.a', '-f', 'mydatafile']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)

        jello.lib.read_file = old_read_file
        self.assertEqual(f.getvalue(), expected)


    def test_empty_data_option(self):
        sample = ''
        expected = '''\
{
  "a": "test"
}
'''
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            testargs = ['jello', '-e', '{"a": "test"}']
            with patch.object(sys, 'argv', testargs):
                _ = jello.cli.main(data=sample)

        self.assertEqual(f.getvalue(), expected)


    def test_lines_generator(self):
        """
        Test that -l prints each item of a generator result on its own line
        """
        query = 'yield {"k":1,"v":10}\nyield {"k":2,"v":20}'
        expected = '{"k":1,"v":10}\n{"k":2,"v":20}\n'
        self.assertEqual(expected, self._run(['-l', query], ''))

    def test_lines_iterator(self):
        query = '''\
class MyIterator:
  def __init__(self):
    self.vals = [{"k":1,"v":10},{"k":2,"v":20}]
    self.index = 0

  def __iter__(self):
    return self

  def __next__(self):
    if self.index >= len(self.vals):
      raise StopIteration
    val = self.vals[self.index]
    self.index += 1
    return val

MyIterator()
'''
        expected = '{"k":1,"v":10}\n{"k":2,"v":20}\n'
        self.assertEqual(expected, self._run(['-l', query], ''))

    def test_generator_without_lines(self):
        """
        Test that a generator result without -l or -S is printed as a JSON array
        """
        query = 'yield 1\nyield 2'
        self.assertEqual('[1,2]\n', self._run(['-c', query], ''))

    def test_stream(self):
        """
        Test that -S reads JSON Lines one at a time and prints them the same way
        """
        sample = '{"k":1,"v":10}\n{"k":2,"v":20}\n'
        self.assertEqual(sample, self._run(['-S'], sample))

    def test_stream_query(self):
        sample = '{"k":1,"v":10}\n{"k":2,"v":20}\n'
        query = 'for x in _:\n    if x.k > 1:\n        yield x.v'
        self.assertEqual('20\n', self._run(['-S', query], sample))

    def test_stream_list_result(self):
        sample = '{"k":1}\n{"k":2}\n'
        self.assertEqual('1\n2\n', self._run(['-S', '[x.k for x in _]'], sample))

    def test_stream_dict_and_scalar_result(self):
        """
        Test that -S prints a result that is not a list or iterator once, as a line
        """
        sample = '{"k":1}\n{"k":2}\n'
        self.assertEqual('{"n":3}\n', self._run(['-S', '{"n": sum(x.k for x in _)}'], sample))
        self.assertEqual('3\n', self._run(['-S', 'sum(x.k for x in _)'], sample))

    def test_stream_nulls_and_lists(self):
        """
        Test that -S prints items like -l: null as an empty line unless -n,
        a list item as one compact line
        """
        sample = '[null, [1, 2], "q"]\n'
        query = 'yield from next(_)'
        self.assertEqual('\n[1,2]\n"q"\n', self._run(['-S', query], sample))
        self.assertEqual('null\n[1,2]\n"q"\n', self._run(['-Sn', query], sample))

    def test_stream_strings_are_json(self):
        """
        Test that -S output strings are valid JSON, and raw with -r
        """
        sample = '{"s": "x\\"y\\tz\\\\"}\n'
        self.assertEqual('"x\\"y\\tz\\\\"\n', self._run(['-S', '(x.s for x in _)'], sample))
        self.assertEqual('x"y\tz\\\n', self._run(['-Sr', '(x.s for x in _)'], sample))

    def test_stream_schema(self):
        """
        Test that -S -s prints the same schema as -s for the whole list
        """
        sample = '{"a":1,"b":[true]}\n{"a":2}\n'
        self.assertEqual(self._run(['-s'], sample), self._run(['-Ss'], sample))
        self.assertEqual(self._run(['-st'], sample), self._run(['-Sst'], sample))

    def test_stream_raw_input(self):
        """
        Test that -S -R provides each line as a string, without its line
        ending, keeping blank lines and lines that look like JSON
        """
        sample = 'alpha\r\n\n{"a": 1}\nlast'
        expected = '"alpha"\n""\n"{\\"a\\": 1}"\n"last"\n'
        self.assertEqual(expected, self._run(['-SR'], sample))

    def test_stream_raw_input_query(self):
        sample = 'GET /a 200\nPOST /b 500\n'
        query = 'for line in _:\n    m, p, c = line.split()\n    yield {"method": m, "code": int(c)}'
        expected = '{"method":"GET","code":200}\n{"method":"POST","code":500}\n'
        self.assertEqual(expected, self._run(['-SR', query], sample))

    def test_stream_raw_input_raw_output(self):
        sample = 'say "hi"\n'
        self.assertEqual('say "hi"\n', self._run(['-SRr'], sample))

    def test_stream_line_separator_in_string(self):
        """
        Test that input is split at newlines only, not at characters like
        U+2028 that str.splitlines() also splits at
        """
        sample = '{"a": "x\u2028y"}\n'
        self.assertEqual('{"a":"x\u2028y"}\n', self._run(['-S'], sample))
        self.assertEqual('"x\u2028y"\n', self._run(['-SR', '(line[7:-2] for line in _)'], sample))

    def _files(self, *contents):
        """Write each string to a temporary file and return the paths."""
        tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(tmpdir.cleanup)
        paths = []
        for i, content in enumerate(contents):
            path = os.path.join(tmpdir.name, f'data{i}.json')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            paths.append(path)
        return paths

    def test_data_files_all_read(self):
        """
        Test that every argument after -f is a data file, with and without -S
        """
        paths = self._files('{"f":1}\n', '{"g":2}\n{"g":3}\n')
        self.assertEqual('[{"f":1},{"g":2},{"g":3}]\n', self._run(['-c', '-f'] + paths, None))
        self.assertEqual('{"f":1}\n{"g":2}\n{"g":3}\n', self._run(['-S', '-f'] + paths, None))

    def test_data_files_replace_stdin(self):
        """
        Test that -f files replace STDIN, which is not read
        """
        paths = self._files('{"f":1}\n')
        stdin = mock.Mock()
        stdin.isatty.return_value = False
        with patch.object(sys, 'stdin', stdin):
            self.assertEqual('{"f":1}\n', self._run(['-c', '-f'] + paths, None))
            self.assertEqual('{"f":1}\n', self._run(['-S', '-f'] + paths, None))
        # a Mock can't be iterated, so streaming from it would have failed too
        stdin.read.assert_not_called()

    def test_raw_data_file(self):
        """
        Test that -R with -f has no extra leading newline
        """
        paths = self._files('not json\n')
        self.assertEqual('"not json"\n', self._run(['-R', '-f'] + paths, None))

    def test_missing_data_file(self):
        for args in (['-f'], ['-S', '-f']):
            f_err = io.StringIO()
            with contextlib.redirect_stderr(f_err), self.assertRaises(SystemExit):
                self._run(args + ['/nonexistent/jello-test.json'], None)
            self.assertIn('jello:  Issue reading data file:', f_err.getvalue())

    def test_stream_error_hides_iterators(self):
        """
        Test that error details don't show the repr of streaming input or results
        """
        f_err = io.StringIO()
        with contextlib.redirect_stderr(f_err), self.assertRaises(SystemExit):
            self._run(['-S', '(1/0 for x in _)'], '{"a":1}\n')
        self.assertIn('ZeroDivisionError', f_err.getvalue())
        self.assertNotIn('object at 0x', f_err.getvalue())

    def test_stream_hint(self):
        """
        Test that a query written for a dict gets a hint in streaming mode
        """
        f_err = io.StringIO()
        with contextlib.redirect_stderr(f_err), self.assertRaises(SystemExit):
            self._run(['-S', '_.a'], '{"a":1}\n')
        self.assertIn("'generator' object has no attribute 'a'", f_err.getvalue())
        self.assertIn('Hint:', f_err.getvalue())

    def _run(self, args, data):
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            with patch.object(sys, 'argv', ['jello'] + args):
                jello.cli.main(data=data)
        return f.getvalue()

    def test_reassign_underscore(self):
        """
        Test that the query can still reassign _ (e.g. _ = yaml.safe_load(_) in the README)
        """
        self.assertEqual('1\n', self._run(['_ = _.foo\n_.bar'], '{"foo": {"bar": 1}}'))

    def test_reassign_underscore_in_generator(self):
        """
        Test that a query using yield can also reassign _
        """
        query = '_ = _.foo\nfor x in _:\n    yield x * 10'
        self.assertEqual('[10,20]\n', self._run(['-c', query], '{"foo": [1, 2]}'))

    def test_import_star(self):
        """
        Test that a query without yield or return can still use import *
        """
        self.assertEqual('2.0\n', self._run(['from math import *\nsqrt(_.a)'], '{"a": 4}'))

    def test_match_captures_in_generator(self):
        """
        Test that names bound by match/case can be used in a query with yield
        """
        query = ('match _.p:\n    case [first, *rest]:\n        pass\n'
                 'match _.toDict():\n    case {"p": p, **others}:\n        pass\n'
                 'yield [first, rest, others]')
        self.assertEqual('[[1,[2,3],{"q":4}]]\n', self._run(['-c', query], '{"p": [1, 2, 3], "q": 4}'))

    def test_nested_input_in_output(self):
        """
        Test that input objects placed inside a new dict, list or tuple keep
        their values (#75: '{"Array": _}' printed {"Array":[{},{}]})
        """
        sample = '[{"k1":1},{"k2":2}]'
        self.assertEqual('{"Array":[{"k1":1},{"k2":2}]}\n', self._run(['-c', '{"Array":_}'], sample))
        self.assertEqual('{"Array":[{"k1":1},{"k2":2}]}\n', self._run(['-c', 'dict(Array=_)'], sample))
        self.assertEqual('[[{"k1":1},{"k2":2}],{"k1":1}]\n', self._run(['-c', '[_, _[0]]'], sample))
        self.assertEqual('{"x":[{"b":1},[{"b":1}]]}\n', self._run(['-c', '{"x": (_.a, [_.a])}'], '{"a":{"b":1}}'))
        self.assertEqual('{"Array":[{"k1":1},{"k2":2}]}\n', self._run(['-l', '{"Array":_}'], sample))

    def test_nested_input_in_stream_output(self):
        sample = '{"a":{"b":1}}\n{"a":{"b":2}}\n'
        self.assertEqual('{"x":{"b":1}}\n{"x":{"b":2}}\n', self._run(['-S', '({"x": o.a} for o in _)'], sample))

    def test_set_output(self):
        """
        Test that sets are printed as JSON arrays, also when nested
        """
        sample = '[{"a":"x"},{"a":"y"},{"a":"x"}]'
        self.assertEqual('["x"]\n', self._run(['-c', '{o.a for o in _ if o.a == "x"}'], sample))
        self.assertEqual('[["x","y"]]\n', self._run(['-c', '[sorted(set(o.a for o in _))]'], sample))
        self.assertEqual('[["x"]]\n', self._run(['-c', '[set(o.a for o in _ if o.a == "x")]'], sample))
        self.assertEqual('[[1,"x"]]\n', self._run(['-c', '{(1, o.a) for o in _ if o.a == "x"}'], sample))
        self.assertEqual('{"s":["x"]}\n', self._run(['-c', '{"s": frozenset(["x"])}'], sample))

    def test_set_output_lines(self):
        sample = '[{"a":"x"},{"a":"x"}]'
        self.assertEqual('"x"\n', self._run(['-l', '{o.a for o in _}'], sample))

    def test_set_output_stream(self):
        self.assertEqual('"x"\n', self._run(['-S', '{o.a for o in _}'], '{"a":"x"}\n{"a":"x"}\n'))

    def test_set_output_schema(self):
        sample = '[{"a":"x"},{"a":"x"}]'
        self.assertEqual('_ = [];\n_[0] = "x";\n', self._run(['-s', '{o.a for o in _}'], sample))

    def _run_error(self, args, data):
        """Run jello where it should fail. Returns its error message."""
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err), \
             patch.object(sys, 'argv', ['jello'] + args), self.assertRaises(SystemExit):
            jello.cli.main(data=data)
        return err.getvalue()

    def test_exit_code(self):
        """
        Test that exit() sets the exit code and prints nothing, also when
        Python does not provide it as a builtin (python -S)
        """
        for query, code in (('exit(3)', 3), ('exit(0 if _.ok else 1)', 0), ('if _.ok:\n    exit(4)\n_', 4)):
            with self.subTest(query=query):
                out = io.StringIO()
                with patch.dict('builtins.__dict__'):
                    vars(builtins).pop('exit', None)
                    with contextlib.redirect_stdout(out), patch.object(sys, 'argv', ['jello', query]), \
                         self.assertRaises(SystemExit) as cm:
                        jello.cli.main(data='{"ok": true}')
                self.assertEqual(cm.exception.code, code)
                self.assertEqual(out.getvalue(), '')

    def test_lines_keep_whitespace_at_the_end(self):
        """
        Test that -l prints one line per item: blank lines (null values) and
        spaces at the end are not removed
        """
        self.assertEqual('\n1\n\n\n', self._run(['-l'], '[null, 1, null, null]'))

    def test_lines_raw_keep_whitespace_at_the_end(self):
        self.assertEqual('\na\nb  \n', self._run(['-lr'], '["", "a", "b  "]'))

    def test_lines_color_keep_blank_lines(self):
        output = self._run(['-lC'], '[null, null, 1, null]')
        self.assertEqual('\n\n1\n\n', re.sub('\x1b\\[[0-9;]*m', '', output))

    def test_error_messages_wrapped(self):
        """
        Test that one-line error messages fit in the terminal. File names are
        not split, so they can still be copied
        """
        name = '/nope/' + 'long-name-' * 8 + '.json'
        with patch.dict(os.environ, {'COLUMNS': '80'}):
            for args in (['-f', 'nope.json'], ['-q', 'nope.py'], ['--nope'], ['-f', name]):
                with self.subTest(args=args):
                    lines = self._run_error(args, None).splitlines()
                    self.assertTrue(all(len(line) <= 80 or line.strip() == f"'{name}'" for line in lines), lines)

    def test_string_output_escaped(self):
        """
        Test that string results are valid JSON: quotes, backslashes and
        control characters are escaped, the same way in every mode
        """
        query = '"a\\"b\\\\c\\td\\x00"'
        expected = '"a\\"b\\\\c\\td\\u0000"\n'
        self.assertEqual(expected, self._run([query], '{}'))

    def test_string_output_escaped_lines(self):
        self.assertEqual('"a\\"b"\n"t\\tx"\n', self._run(['-l', '["a\\"b", "t\\tx"]'], '{}'))

    def test_string_output_escaped_stream(self):
        self.assertEqual('"a\\"b"\n', self._run(['-S', 'next(_)'], '"a\\"b"\n'))
        self.assertEqual('"a\\"b"\n', self._run(['-S', '_'], '"a\\"b"\n'))

    def test_string_output_raw(self):
        """
        Test that -r still prints strings as they are, with newlines as \n
        """
        self.assertEqual('a"b\\nc\td\n', self._run(['-r', '"a\\"b\\nc\\td"'], '{}'))

    def test_string_output_raw_lines(self):
        self.assertEqual('a"b\nn\\nl\n', self._run(['-lr', '["a\\"b", "n\\nl"]'], '{}'))

    def test_lines_unserializable(self):
        """
        Test that -l prints a value JSON can't represent (as its repr())
        instead of skipping it
        """
        lines = self._run(['-l', '[object(), 2, 3]'], '{}').splitlines()
        self.assertEqual(3, len(lines))
        self.assertTrue(lines[0].startswith('"<object object at 0x'), lines)

    def test_nan_infinity_output(self):
        """
        Test that NaN and Infinity are printed as null, since they are not valid JSON
        """
        query = '[float("nan"), float("inf"), {"x": -float("inf")}, (float("nan"),)]'
        self.assertEqual('[null,null,{"x":null},[null]]\n', self._run(['-c', query], '{}'))

    def test_nan_in_nested_iterator(self):
        query = '{"values": (x for x in [1, float("nan"), 3])}'
        self.assertEqual('{"values":[1,null,3]}\n', self._run(['-c', query], '{}'))

    def test_infinity_after_nested_iterator(self):
        query = '[map(int, ["1", "2"]), float("inf")]'
        self.assertEqual('[[1,2],null]\n', self._run(['-c', query], '{}'))

    def test_nan_infinity_single(self):
        self.assertEqual('null\n', self._run(['-n', 'float("nan")'], '{}'))

    def test_nan_infinity_input(self):
        self.assertEqual('[null,null,1.5]\n', self._run(['-c'], '[1e400, NaN, 1.5]'))

    def test_nan_infinity_stream(self):
        self.assertEqual('{"a":null}\n', self._run(['-S'], '{"a":1e400}\n'))

    def test_nan_infinity_schema(self):
        self.assertEqual('_ = {};\n_.a = null;\n', self._run(['-s'], '{"a":-Infinity}'))

    def test_lone_surrogate(self):
        """
        Test that a lone surrogate (valid in JSON) is printed as its JSON
        escape, since it can't be encoded to UTF-8
        """
        for args, expected in ((['_'], '"\\ud800x"'), (['-r', '_'], '\\ud800x'),
                               (['-S', '_'], '"\\ud800x"'), (['-s'], '_ = "\\ud800x";')):
            result = subprocess.run([sys.executable, '-m', 'jello'] + args, input=b'"\\ud800x"',
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=REPO)
            self.assertEqual(expected, result.stdout.decode('utf-8').strip(), (args, result.stderr))

    def test_huge_int_output(self):
        """
        Test that an integer over 4300 digits gives an error message, not a traceback
        """
        self.assertIn('Exceeds the limit (4300 digits)', self._run_error(['10**5000'], '{}'))
        self.assertIn('Exceeds the limit (4300 digits)', self._run_error(['[10**5000]'], '{}'))

    def test_huge_int_input(self):
        error = self._run_error([], '1' * 5000)
        self.assertTrue(error.startswith('jello:  JSON Load Exception:  ValueError'), error)

    def test_huge_int_input_stream(self):
        error = self._run_error(['-S'], '1' * 5000 + '\n')
        self.assertTrue(error.startswith('jello:  JSON Load Exception:  ValueError'), error)

    # Where the recursion limit is hit depends on the Python build: from 3.14 the
    # C JSON parser is limited by the stack size, so on some platforms the input
    # loads and the error comes from the query or the output instead.
    DEEP_ERROR = (r'^jello:  (JSON Load|Query|Output) Exception:  '
                  r'(RecursionError|ValueError\s+.*nested too deeply)')

    def test_deep_input(self):
        """
        Test that input nested too deeply gives an error message, not a traceback
        """
        error = self._run_error([], '[' * 100000 + ']' * 100000)
        self.assertRegex(error, self.DEEP_ERROR)

    def test_deep_input_stream(self):
        error = self._run_error(['-S'], '[' * 100000 + ']' * 100000 + '\n')
        self.assertRegex(error, self.DEEP_ERROR)

    def test_circular_output(self):
        error = self._run_error(['a = []\na.append(a)\na'], '{}')
        self.assertIn('Circular reference detected', error)

    def test_schema_keys(self):
        """
        Test that schema keys are shown the way JSON prints them: non-string
        keys as strings and special characters escaped
        """
        query = '{1: "a", None: 2, "a\\"b": 3, 1.5: 4, "ok": 5}'
        expected = '_ = {};\n_["1"] = "a";\n_.null = 2;\n_["a\\"b"] = 3;\n_["1.5"] = 4;\n_.ok = 5;\n'
        self.assertEqual(expected, self._run(['-s', query], '{}'))

    def test_schema_bad_key(self):
        self.assertIn('keys must be str, int, float, bool or None, not tuple',
                      self._run_error(['-s', '{(1, 2): 1}'], '{}'))

    def test_schema_number_types(self):
        """
        Test that -st labels negative numbers and exponents as numbers
        """
        output = self._run(['-st', '[-3, 2e-07, 1e+20, "12"]'], '{}').splitlines()
        self.assertEqual(['(array)', '(number)', '(number)', '(number)', '(string)'],
                         [line.split('//')[1].strip() for line in output])

    def test_tail_augmented_assignment(self):
        """
        Test that a query ending with an assignment runs it and outputs the
        variable (x += 5 printed 5, the right-hand side, without running it)
        """
        self.assertEqual('6\n', self._run(['x = 1\nx += 5'], '{}'))

    def test_tail_assignment(self):
        self.assertEqual('5\n', self._run(['x = 5'], '{}'))
        self.assertEqual('7\n', self._run(['a = b = 7'], '{}'))
        self.assertEqual('3\n', self._run(['x: int = 3'], '{}'))
        self.assertEqual('[1,2,3]\n', self._run(['-c', 'x, *y = 1, 2, 3'], '{}'))

    def test_tail_assignment_target(self):
        """
        Test that a final item or attribute assignment outputs the assigned value
        """
        self.assertEqual('1\n', self._run(['d = {}\nd["k"] = 1'], '{}'))
        self.assertEqual('2\n', self._run(['_.a = 2'], '{"a": 1}'))

    def test_tail_statement(self):
        """
        Test that a query ending with another statement runs it and outputs null
        """
        self.assertEqual('0\n1\n\n', self._run(['for i in range(2):\n    print(i)'], '{}'))
        self.assertEqual('null\n', self._run(['-n', 'import os'], '{}'))
        self.assertEqual('null\n', self._run(['-n', 'x: int'], '{}'))
        self.assertEqual('{}\n', self._run(['-c', 'del _.a\n_'], '{"a": 1}'))

    def test_tail_statement_runs(self):
        """
        Test that the final statement runs: the query's own exception is raised
        """
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err), \
             patch.object(sys, 'argv', ['jello', 'x = 1\nraise ValueError("custom")']), \
             self.assertRaises(SystemExit):
            jello.cli.main(data='{}')
        self.assertIn('ValueError', err.getvalue())
        self.assertIn('custom', err.getvalue())

    def test_tail_statement_function(self):
        """
        Test a final statement in a query that uses return or yield
        """
        self.assertEqual('5\n', self._run(['if _.a > 9:\n    return 0\nx = 5'], '{"a": 1}'))
        self.assertEqual('[0,1]\n', self._run(['-c', 'for i in range(2):\n    yield i\ntotal = 5'], '{}'))

    def test_star_import_in_function(self):
        """
        Test that `from module import *` works in a query that uses yield
        """
        query = 'from string import *\nyield ascii_lowercase[:3]'
        self.assertEqual('"abc"\n', self._run(['-l', query], '{}'))

    def test_input_json_dumps(self):
        """
        Test that input objects work with json.dumps() in a query (it printed {})
        """
        self.assertEqual('"{\\"a\\": {\\"b\\": 1}}"\n', self._run(['import json\njson.dumps(_)'], '{"a": {"b": 1}}'))

    def test_dot_notation_nested_lists(self):
        """
        Test dot notation on dicts inside nested lists
        """
        self.assertEqual('1\n', self._run(['_.a[0][0].b'], '{"a": [[{"b": 1}]]}'))
        self.assertEqual('1\n', self._run(['_[0][0].b'], '[[{"b": 1}]]'))

    def test_dot_notation_nested_lists_stream(self):
        self.assertEqual('1\n2\n', self._run(['-S', '(x[0].b for x in _)'], '[{"b": 1}]\n[{"b": 2}]\n'))

    def test_input_str(self):
        self.assertEqual('"{\'y\': 2}"\n', self._run(['str(_.x)'], '{"x": {"y": 2}}'))

    def test_input_former_dotmap_methods(self):
        """
        Test that keys named like DotMap's own methods work with dot notation
        """
        self.assertEqual('["e","n"]\n', self._run(['-c', '[_.empty, _.next]'], '{"empty": "e", "next": "n"}'))

    def test_reserved_key_nested(self):
        """
        Test that the reserved key name hint is shown for a nested dict method
        """
        error = self._run_error(['{"x": _.items}'], '{"items": 1}')
        self.assertIn('Reserved key name', error)
        self.assertIn('_["items"]', error)

    def test_function_output(self):
        """
        Test that a function result is not reported as a reserved key name
        """
        self.assertEqual('"<built-in function len>"\n', self._run(['len'], '{}'))

    def test_missing_key(self):
        self.assertIn("'nope' is not a key", self._run_error(['_.nope'], '{}'))
        self.assertEqual('0\n', self._run(['getattr(_, "nope", 0)'], '{}'))

    def test_match_mapping_input(self):
        query = 'match _:\n    case {"x": {"y": y}}:\n        pass\ny'
        self.assertEqual('2\n', self._run([query], '{"x": {"y": 2}}'))

    def test_output_datetime(self):
        """
        Test that dates and times are printed as ISO 8601 strings, and a
        timedelta as seconds
        """
        query = ('import datetime\n[datetime.datetime(2026, 12, 2, 10, 30), datetime.date(2026, 1, 1), '
                 'datetime.time(9, 5), datetime.timedelta(hours=1, seconds=1)]')
        self.assertEqual('["2026-12-02T10:30:00","2026-01-01","09:05:00",3601.0]\n', self._run(['-c', query], '{}'))

    def test_output_numbers(self):
        """
        Test Decimal and Fraction as JSON numbers, and complex as a string
        """
        query = ('from decimal import Decimal\nfrom fractions import Fraction\n'
                 '[Decimal("1.10"), Decimal("3"), Decimal("NaN"), Fraction(1, 4), Fraction(4, 2), 1+2j]')
        self.assertEqual('[1.1,3,null,0.25,2,"(1+2j)"]\n', self._run(['-c', query], '{}'))

    def test_output_numpy_scalars(self):
        """
        Test numpy scalars as JSON numbers and booleans, with a stand-in for
        numpy, which is not a requirement. As in numpy, timedelta64 is an
        integer type: it is not converted, since it would lose its unit
        """
        numpy = types.ModuleType('numpy')
        exec('class _Scalar:\n'
             '    def __init__(self, value): self.value = value\n'
             '    def __repr__(self): return f"np.{type(self).__name__}({self.value})"\n'
             'class bool_(_Scalar):\n    def __bool__(self): return self.value\n'
             'class integer(_Scalar):\n    def __int__(self): return self.value\n'
             'class floating(_Scalar):\n    def __float__(self): return self.value\n'
             'class timedelta64(integer): pass\n', numpy.__dict__)
        values = ('[np.integer(3), np.floating(0.5), np.floating(float("nan")), np.bool_(True), '
                  'np.bool_(False), np.timedelta64(5)]')
        tests = (
            (['-c'], values, '[3,0.5,null,true,false,"np.timedelta64(5)"]\n'),
            (['-l'], 'np.integer(3)', '3\n'),
            (['-r'], 'np.bool_(False)', 'false\n'),
            (['-s'], 'np.integer(3)', '_ = 3;\n'),
        )
        with patch.dict(sys.modules, numpy=numpy):
            for args, query, expected in tests:
                with self.subTest(args=args):
                    self._reset_opts()
                    self.assertEqual(expected, self._run([*args, f'import numpy as np\n{query}'], '{}'))

    def test_output_bytes(self):
        self.assertEqual('["ab","cd"]\n', self._run(['-c', '[b"ab", bytearray(b"cd")]'], '{}'))
        self.assertEqual('"b\'\\\\xff\'"\n', self._run(['b"\\xff"'], '{}'))

    def test_output_containers(self):
        """
        Test lazy and other containers, at the top level and nested
        """
        query = ('import collections\n'
                 '[range(2), {"m": map(str, [1, 2])}, {"g": (i for i in range(2))}, zip([1], [2]), '
                 'collections.deque([3]), collections.ChainMap({"a": 1}), _.keys(), _.items()]')
        expected = '[[0,1],{"m":["1","2"]},{"g":[0,1]},[[1,2]],[3],{"a":1},["x"],[["x",1]]]\n'
        self.assertEqual(expected, self._run(['-c', query], '{"x": 1}'))

    def test_output_container_lines(self):
        """
        Test that -l prints one line per item of a range or dict view
        """
        self.assertEqual('0\n1\n', self._run(['-l', 'range(2)'], '{}'))

    def test_output_container_lines_keys(self):
        self.assertEqual('"x"\n"y"\n', self._run(['-l', '_.keys()'], '{"x": 1, "y": 2}'))

    def test_output_objects(self):
        """
        Test Enum, UUID, Path, IP addresses and dataclasses
        """
        query = ('import enum, uuid, pathlib, ipaddress, dataclasses\n'
                 'class Color(enum.Enum):\n    RED = "r"\n'
                 '@dataclasses.dataclass\nclass Point:\n    x: int\n    y: list\n'
                 '[Color.RED, uuid.UUID(int=1), pathlib.PurePosixPath("/tmp/x"), '
                 'ipaddress.ip_address("10.0.0.1"), ipaddress.ip_network("10.0.0.0/8"), Point(1, [2])]')
        expected = '["r","00000000-0000-0000-0000-000000000001","/tmp/x","10.0.0.1","10.0.0.0/8",{"x":1,"y":[2]}]\n'
        self.assertEqual(expected, self._run(['-c', query], '{}'))

    def test_output_raw_converted(self):
        """
        Test that -r prints converted values without quotes
        """
        self.assertEqual('2026-12-02\n', self._run(['-r', 'import datetime\ndatetime.date(2026, 12, 2)'], '{}'))

    def test_output_raw_lines_converted(self):
        query = 'import datetime\n[datetime.date(2026, 12, 2), b"x"]'
        self.assertEqual('2026-12-02\nx\n', self._run(['-lr', query], '{}'))

    def test_output_schema_converted(self):
        query = 'from decimal import Decimal\nimport datetime\n{"d": Decimal("1.5"), "t": datetime.date(2026, 1, 1)}'
        output = self._run(['-st', query], '{}').splitlines()
        self.assertEqual(['(object)', '(number)', '(string)'], [line.split('//')[1].strip() for line in output])

    def test_output_repr(self):
        """
        Test that other objects are printed as their repr() string, also nested and with -r
        """
        query = 'import re\n{"m": re.match("a", "a")}'
        self.assertEqual('{"m":"<re.Match object; span=(0, 1), match=\'a\'>"}\n', self._run(['-c', query], '{}'))

    def test_output_repr_raw(self):
        query = 'import re\nre.match("a", "a")'
        self.assertEqual("<re.Match object; span=(0, 1), match='a'>\n", self._run(['-r', query], '{}'))

    def test_empty_data(self):
        """
        Test that -e makes _ an empty dict (2.0.0 made it the string "{}")
        """
        self.assertEqual('{}\n', self._run(['-e', '_'], None))
        self.assertEqual('{"x":1}\n', self._run(['-ec', '_.x = 1\n_'], None))

    def test_empty_data_raw(self):
        self.assertEqual('""\n', self._run(['-eR', '_'], None))

    def test_empty_data_stream(self):
        """
        Test that -e with -S makes _ an empty iterator
        """
        self.assertEqual('', self._run(['-eS', '_'], None))
        self.assertEqual('0\n1\n', self._run(['-eS', 'for i in range(2):\n    yield i'], None))

    def test_return_early(self):
        query = 'if _.a > 1:\n    return "big"\n"small"'
        self.assertEqual('"big"\n', self._run([query], '{"a": 4}'))

    def test_indented_query(self):
        """
        Test that a whole query can be indented, e.g. inside a shell script
        """
        for query in ('\n    {\n        "a": _.a\n    }\n',
                      '\n    {\n  "a": _.a\n}',
                      '    x = _.a\n    {"a": x}',
                      '\n\tx = _.a\n\t{"a": x}\n',
                      '\n# comment\n    x = _.a\n# comment\n\n    {"a": x}\n  ',
                      '\r\n    x = _.a\r\n    {"a": x}\r\n',
                      '\n    if _.a:\n        return {"a": _.a}\n    0',
                      '\n    from math import *\n    return {"a": floor(_.a)}'):
            with self.subTest(query=query):
                self.assertEqual('{"a":1}\n', self._run(['-c', query], '{"a": 1}'))

    def test_indented_query_after_backslash(self):
        """
        Test an indented query that starts with a backslash and a newline
        """
        self.assertEqual('3\n', self._run(['\\\n    x = _.a\n    x + 2'], '{"a": 1}'))

    def test_indented_query_stream(self):
        query = '\n    for x in _:\n        yield x.a\n'
        self.assertEqual('1\n2\n', self._run(['-S', query], '{"a": 1}\n{"a": 2}\n'))

    def test_indented_query_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'query.py')
            with open(path, 'w', encoding='utf-8') as f:
                f.write('    x = _.a\n    x + 1\n')
            self.assertEqual('2\n', self._run(['-q', path], '{"a": 1}'))

    def test_indented_query_multiline_string(self):
        """
        Test that the text of a multi-line string is not changed
        """
        query = '\n    x = """\n    a\nb\n  """\n    x'
        self.assertEqual('"\\n    a\\nb\\n  "\n', self._run([query], '{}'))

    def test_indented_query_error_lines(self):
        """
        Test that errors in an indented query have the user's line numbers
        """
        error = self._run_error(['\n    x = 1\n    x.foo'], '{}')
        self.assertIn('Jello query, line 3\n', error)

        error = self._run_error(['\n    x = 1\n    y = = 2'], '{}')
        self.assertIn('line 3)', error)

        error = self._run_error(['\n    x = 1\n    for i in _:\n    i'], '{}')
        self.assertIn("after 'for' statement on line 3", ' '.join(error.split()))
        self.assertIn('line 4)', error)

    def test_uneven_indentation(self):
        """
        Test that lines that don't line up are still an error
        """
        for query in ('x = 1\n    x', '    x = 1\nx', '    x = 1\n  x', '\\\n    x = 1\nx',
                      '    x = 1\nelse:\n    x', '\n\tx = 1\n        x'):
            with self.subTest(query=query):
                self.assertRegex(self._run_error([query], '{}'), 'IndentationError|TabError|SyntaxError')

    def test_dotdict(self):
        """
        Test that dotdict() gives dicts created in the query dot notation
        """
        query = 'import json\nd = dotdict(json.loads(_.a))\nd.b.c[0].d'
        self.assertEqual('1\n', self._run([query], '{"a": "{\\"b\\": {\\"c\\": [{\\"d\\": 1}]}}"}'))
        self.assertEqual('2\n', self._run(['dotdict([{"a": {"b": 2}}])[0].a.b'], '{}'))

    def test_dotdict_raw_input(self):
        query = 'import json\n_ = dotdict(json.loads(_))\n_.a.b'
        self.assertEqual('1\n', self._run(['-R', query], '{"a": {"b": 1}}'))

    def test_dotdict_stream(self):
        query = 'for x in _:\n    y = dotdict({"a": {"b": x.a}})\n    yield y.a.b'
        self.assertEqual('1\n2\n', self._run(['-S', query], '{"a": 1}\n{"a": 2}\n'))

    def test_dotdict_name_replaced(self):
        """
        Test that a query, or add_to_scope, can use the name for something else
        """
        self.assertEqual('5\n', self._run(['dotdict = _.a\ndotdict'], '{"a": 5}'))
        self.assertEqual('5\n', self._run(['dotdict = _.a\nreturn dotdict'], '{"a": 5}'))
        self.assertEqual(42, jello.lib.pyquery({}, 'dotdict', add_to_scope={'dotdict': 42}))

    def _run_conf(self, conf, args, data):
        """Run jello -i with the text of a .jelloconf.py file"""
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, '.jelloconf.py'), 'w', encoding='utf-8') as f:
                f.write(conf)
            with patch.dict(os.environ, {'HOME': folder, 'APPDATA': folder}):
                return self._run(['-i'] + args, data)

    def test_fromjson(self):
        """
        Test that fromjson() parses a JSON string, with dot notation at any depth
        """
        data = json.dumps({'a': json.dumps({'b': {'c': [{'d': 5}]}})})
        self.assertEqual('5\n', self._run(['fromjson(_.a).b.c[0].d'], data))

    def test_fromjson_other_values(self):
        self.assertEqual('[1,"x",null,[2]]\n', self._run(
            ['-c', '[fromjson(x) for x in _]'], json.dumps(['1', '"x"', 'null', '[2]'])))

    def test_fromjson_nested_string(self):
        """
        Test that JSON in a string inside the result is not parsed
        """
        data = json.dumps({'a': json.dumps({'b': '{"c": 1}'})})
        self.assertEqual('{"c": 1}\n', self._run(['-r', 'fromjson(_.a).b'], data))

    def test_fromjson_stream_raw_input(self):
        data = 'INFO {"msg": "one"}\nWARN {"msg": "two"}\n'
        query = '(fromjson(line.split(" ", 1)[1]).msg for line in _)'
        self.assertEqual('one\ntwo\n', self._run(['-SRr', query], data))

    def test_fromjson_invalid(self):
        with self.assertRaises(json.JSONDecodeError):
            jello.lib.pyquery({'a': 'hello'}, 'fromjson(_["a"])')
        with self.assertRaises(TypeError):
            jello.lib.pyquery({'a': {}}, 'fromjson(_["a"])')

    def test_fromjson_name_replaced(self):
        self.assertEqual('5\n', self._run(['fromjson = _.a\nfromjson'], '{"a": 5}'))
        self.assertEqual(42, jello.lib.pyquery({}, 'fromjson', add_to_scope={'fromjson': 42}))

    def test_fromjson_conf(self):
        conf = 'def helper(x):\n    return fromjson(x).b\n'
        self.assertEqual('1\n', self._run_conf(conf, ['helper(_.a)'], json.dumps({'a': '{"b": 1}'})))

    def test_fromjson_conf_replaced(self):
        conf = 'def fromjson(x):\n    return "mine"\n'
        self.assertEqual('"mine"\n', self._run_conf(conf, ['fromjson(_)'], '{}'))

    def test_modules_without_import(self):
        query = ('[re.sub("a", "b", _.x), math.floor(1.5), json.loads("[1]"), '
                 'collections.Counter(_.x), os.path.basename("/a/b")]')
        self.assertEqual('["bb",1,[1],{"a":2},"b"]\n', self._run(['-c', query], '{"x": "aa"}'))

    def test_modules_imported_or_replaced(self):
        self.assertEqual('3\n', self._run(['import re\nre = 3\nre'], '{}'))
        self.assertEqual('1\n', self._run(['from math import floor\nfloor(1.5)'], '{}'))
        self.assertEqual(42, jello.lib.pyquery({}, 're', add_to_scope={'re': 42}))

    def test_dig(self):
        data = {'a': [{'b': 1}, {'b': None}], 's': 'text', 'n': 5}
        for path, expected in (
                (('a', 0, 'b'), 1),
                (('a', -1), {'b': None}),
                ((), data),
                (('x',), 'missing'),
                (('x', 'y', 0), 'missing'),
                (('a', 5, 'b'), 'missing'),
                (('a', 'b'), 'missing'),
                (('a', 1, 'b', 'c'), 'missing'),
                (('s', 0), 'missing'),
                (('n', 'b'), 'missing'),
                # null in the data is a value, as with dict.get()
                (('a', 1, 'b'), None)):
            with self.subTest(path=path):
                self.assertEqual(expected, jello.lib.dig(data, *path, default='missing'))
        self.assertIsNone(jello.lib.dig(data, 'x', 'y'))

    def test_dig_query(self):
        data = '[{"name":"joe","address":{"city":"Reno"}},{"name":"ann"}]'
        self.assertEqual('["Reno",null]\n', self._run(['-c', '[dig(x, "address", "city") for x in _]'], data))

    def test_dig_iterator(self):
        """
        Test that dig() on an iterator is an error, not a missing value
        """
        with self.assertRaises(TypeError):
            jello.lib.dig(iter([1]), 0)

    def test_group_by(self):
        data = '[{"n":1,"s":"up"},{"n":2,"s":"down"},{"n":3,"s":"up"}]'
        expected = '{"up":[{"n":1,"s":"up"},{"n":3,"s":"up"}],"down":[{"n":2,"s":"down"}]}\n'
        self.assertEqual(expected, self._run(['-c', 'group_by(_, "s")'], data))
        self.assertEqual(expected, self._run(['-c', 'group_by(_, lambda x: x.s)'], data))
        self.assertEqual('3\n', self._run(['group_by(_, "s").up[1].n'], data))
        self.assertEqual('{}\n', self._run(['group_by(_, "s")'], '[]'))

    def test_group_by_missing_key(self):
        self.assertEqual('{"1":[{"a":1}],"null":[{},5,{"a":null}]}\n',
                         self._run(['-c', 'group_by(_, "a")'], '[{"a":1},{},5,{"a":null}]'))

    def test_group_by_stream(self):
        query = '{k: len(v) for k, v in group_by(_, "a").items()}'
        self.assertEqual('{"1":2,"2":1}\n', self._run(['-S', query], '{"a":1}\n{"a":2}\n{"a":1}\n'))

    def test_group_by_not_a_list(self):
        for items in ({'a': 1}, 'text'):
            with self.subTest(items=items), self.assertRaisesRegex(TypeError, 'needs a list or iterator'):
                jello.lib.group_by(items, 'a')

    def test_group_by_not_a_single_value(self):
        for value in ({'b': 1}, [1]):
            with self.subTest(value=value), self.assertRaisesRegex(TypeError, 'single values'):
                jello.lib.group_by([{'a': value}], 'a')

    def test_helpers_replaced(self):
        for name in ('dig', 'group_by'):
            with self.subTest(name=name):
                self.assertEqual('5\n', self._run([f'{name} = _.a\n{name}'], '{"a": 5}'))

    def test_helpers_conf(self):
        conf = 'def helper():\n    return [dig(_, "a", "b"), len(group_by([_.a], "b")), re.sub("x", "y", "x")]\n'
        self.assertEqual('[1,1,"y"]\n', self._run_conf(conf, ['-c', 'helper()'], '{"a": {"b": 1}}'))

    def test_helpers_conf_replaced(self):
        conf = 'def dig(x):\n    return "mine"\n'
        self.assertEqual('"mine"\n', self._run_conf(conf, ['dig(_)'], '{}'))

    def _run_conf_error(self, conf, query, data='{"a": 1}'):
        """Run jello -i with a .jelloconf.py file where it should fail. Returns its error message."""
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, '.jelloconf.py'), 'w', encoding='utf-8') as f:
                f.write(conf)
            with patch.dict(os.environ, {'HOME': folder, 'APPDATA': folder}):
                return self._run_error(['-i', query], data)

    def test_conf_error(self):
        """
        Test that an error in .jelloconf.py shows its own line, not a line of the query
        """
        error = self._run_conf_error('x = 1\n\nimport no_such_module\n', '_')
        self.assertIn('.jelloconf.py, line 3\n          import no_such_module\n', error)
        self.assertIn("No module named 'no_such_module'", error)

    def test_conf_error_in_function(self):
        for query in ('f()', '1\n2\n3\nf()'):
            with self.subTest(query=query):
                error = self._run_conf_error('def f():\n    return 1 / 0\n', query)
                self.assertIn('.jelloconf.py, line 2\n          return 1 / 0\n', error)
                self.assertNotIn('Jello query, line', error)

    def test_conf_error_missing_key(self):
        error = self._run_conf_error('x = 1\ny = _.nope\n', '_')
        self.assertIn('.jelloconf.py, line 2\n          y = _.nope\n', error)

    def test_conf_error_syntax(self):
        self.assertIn('(.jelloconf.py, line 2)', self._run_conf_error('x = 1\ndef f(:\n', '_'))

    def test_conf_error_file_not_found(self):
        """
        Test that a missing file opened by .jelloconf.py isn't reported as a missing .jelloconf.py
        """
        error = self._run_conf_error('open("no_such_file")\n', '_')
        self.assertIn('no_such_file', error)
        self.assertNotIn('initialization file not found', error)

    def test_conf_missing(self):
        with tempfile.TemporaryDirectory() as folder, \
             patch.dict(os.environ, {'HOME': folder, 'APPDATA': folder}):
            self.assertIn('initialization file not found', self._run_error(['-i', '_'], '{}'))

    def test_conf_query_error(self):
        error = self._run_conf_error('def f(x):\n    return x\n', 'f(1)\n1 / 0')
        self.assertIn('Jello query, line 2\n          1 / 0\n', error)
        self.assertNotIn('.jelloconf.py', error)

    def test_conf_changes_data(self):
        self.assertEqual('5\n', self._run_conf('_ = _.a\n', ['_ + 4'], '{"a": 1}'))

    def test_dotdict_conf(self):
        """
        Test that .jelloconf.py can use dotdict() without importing it
        """
        conf = 'def helper(x):\n    return dotdict({"a": {"b": x}})\n'
        self.assertEqual('1\n', self._run_conf(conf, ['helper(_.x).a.b'], '{"x": 1}'))

    def test_dotdict_conf_replaced(self):
        conf = 'def dotdict(x):\n    return "mine"\n'
        self.assertEqual('"mine"\n', self._run_conf(conf, ['dotdict(_)'], '{}'))

    def _reset_opts(self):
        for name in list(vars(opts)):
            if not name.startswith('__'):
                setattr(opts, name, None)

    def test_long_options(self):
        """
        Test that each long option does the same as its short option
        """
        data = '{"a": "x", "b": null}\n{"a": "y", "b": [1, 2]}\n'
        for name, letter in jello.cli.LONG_OPTIONS.items():
            if letter in 'fqhvi':   # tested below
                continue
            for extra in ([], ['-l', '[None, "a"]'], ['-s'], ['-c', '-l', 'str(type(_))']):
                with self.subTest(name=name, extra=extra):
                    self._reset_opts()
                    expected = self._run([f'-{letter}'] + extra, data)
                    self._reset_opts()
                    self.assertEqual(expected, self._run([f'--{name}'] + extra, data))

    def test_long_options_are_applied(self):
        self.assertEqual('{"a":1}\n', self._run(['--compact'], '{"a": 1}'))
        self.assertTrue(opts.compact)
        self._run(['--force-color', '--nulls', '--raw', '--lines', '--types'], '{"a": 1}')
        for name in ('force_color', 'nulls', 'raw', 'lines', 'types'):
            self.assertTrue(getattr(opts, name), name)

    def test_long_options_complete(self):
        """
        Test that the help text lists every option with its long name
        """
        out = io.StringIO()
        with contextlib.redirect_stdout(out), patch.object(sys, 'argv', ['jello', '--help']), \
             self.assertRaises(SystemExit):
            jello.cli.main(data='{}')
        for name, letter in jello.cli.LONG_OPTIONS.items():
            self.assertRegex(out.getvalue(), rf'(?m)^ +-{letter}, --{name} ')
        self.assertEqual(16, len(set(jello.cli.LONG_OPTIONS.values())))

    def test_help_fits_80_columns(self):
        """
        Test that no line of the help text wraps in an 80 column terminal
        """
        out = io.StringIO()
        with contextlib.redirect_stdout(out), patch.object(sys, 'argv', ['jello', '-h']), \
             self.assertRaises(SystemExit):
            jello.cli.main(data='{}')
        self.assertEqual([], [line for line in out.getvalue().splitlines() if len(line) > 80])

    def test_long_option_version(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), patch.object(sys, 'argv', ['jello', '--version']), \
             self.assertRaises(SystemExit):
            jello.cli.main(data='{}')
        self.assertIn(jello.__version__, out.getvalue())

    def test_long_option_initialize(self):
        conf = 'def helper():\n    return "conf"\n'
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, '.jelloconf.py'), 'w', encoding='utf-8') as f:
                f.write(conf)
            with patch.dict(os.environ, {'HOME': folder, 'APPDATA': folder}):
                self.assertEqual('"conf"\n', self._run(['--initialize', 'helper()'], '{}'))

    def test_long_file_options(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = {}
            for name, text in (('q', '[x.a for x in _]'), ('1', '{"a": 1}\n'), ('2', '{"a": 2}\n')):
                paths[name] = os.path.join(folder, name)
                with open(paths[name], 'w', encoding='utf-8') as f:
                    f.write(text)
            q, one, two = paths['q'], paths['1'], paths['2']
            for args in (['-c', '--query-file', q, '--file', one, two],
                         ['-c', f'--query-file={q}', '-f', one, two],
                         [f'--file={one}', f'--file={two}', f'--query-file={q}', '--compact'],
                         [f'--file={one}', '-c', '[x.a for x in _]', '-f', two]):
                with self.subTest(args=args):
                    self._reset_opts()
                    self.assertEqual('[1,2]\n', self._run(args, None))

    def test_long_option_errors(self):
        for arg in ('--nope', '--compact=1', '--nope=1', '--'):
            with self.subTest(arg=arg):
                self.assertIn(f'Unknown option: {arg} ', self._run_error([arg], '{}'))
        self.assertIn('Issue reading query file', self._run_error(['--query-file=/nope/nope'], '{}'))
        self.assertIn('Issue reading data file', self._run_error(['--file=/nope/nope'], None))

    def test_unknown_short_option_errors(self):
        for args, option in ((['-z'], 'z'), (['-cz'], 'z'),
                             (['-cf', 'data.json'], 'f'), (['-cq', 'query.py'], 'q')):
            with self.subTest(args=args):
                err = io.StringIO()
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err), \
                     patch.object(sys, 'argv', ['jello'] + args), \
                     self.assertRaises(SystemExit) as cm:
                    jello.cli.main(data='{}')
                self.assertEqual(1, cm.exception.code)
                self.assertEqual(
                    f'jello:  Unknown or misplaced option: -{option}  (use -h for help)\n',
                    err.getvalue())
        self.assertEqual('1\n', self._run(['-rl', '_.a'], '{"a": 1}\n'))

    def test_l_empty_list_prints_nothing(self):
        for args, expected in ((['-l', '_.a'], ''), (['-rl', '_.b'], '\n'), (['-nl', '_.c'], 'null\n')):
            with self.subTest(args=args):
                self._reset_opts()
                self.assertEqual(expected, self._run(args, '{"a": [], "b": [""], "c": [null]}'))

    def test_l_scalar_with_custom_eq(self):
        # numpy.float64 is a float whose == does not return a plain bool for a list
        query = 'class F(float):\n    __eq__ = lambda s, o: 1/0\nF(1)'
        self.assertEqual('1.0\n', self._run(['-l', query], '{}'))

    def test_add_to_scope(self):
        self.assertEqual(42, jello.lib.pyquery({'a': 1}, 'EXTRA', add_to_scope={'EXTRA': 42}))


if __name__ == '__main__':
    unittest.main()
