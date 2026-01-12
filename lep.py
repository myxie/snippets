# Copyright (c) 2025 R W Bunney
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

"""
lep is a 'Low Effort Parser' argparse wrapper designed for scripts that are intended to be
quick and dirty, or single purpose scripts that are common in science or prototyping
applications, but end up with a bit more staying power than originally expected. 

The primary motivation for this is to twofold: 
- Resist the temptation to hack together some sys.argv[1/2/3] and have it be unclear to 
anyone (including myself 3 days in the future) what those commands mean; and 
- Provide immediate support for the `-h`, which is useful when coming back to the script or 
when running it after some period of time. 

I do not believe this should be used as a package; it is small enough to be copied into a 
file without carrying significant maintenance, and I do not want to promotoe 'left-pad' 
style dependency practices. 
"""


import argparse

def lep(positional: list[str], **kwargs):
    """
    By default, all arguments are optional. This reflects the 'evolving' nature of these
    sorts of scripts, where I often never need a positional argument. 
    
    If positional parameters are required, pass the optional parameters via a list of
    'args' that are positional. 
    """
    parser = argparse.ArgumentParser(__file__)
    for arg, data in kwargs.items():
        parser.add_argument(arg if arg in positional else f"--{arg}", **data)

    return parser, parser.parse_args()


_, args = lep(
    positional=['input'], 
    input={"help": "test input"},
    output={"help": "test output", "action": "store_true"}
)

if args.input:
    print(f"input provided")

if args.output:
    print(f"output option was used to print: {args.input}")
