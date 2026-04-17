#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, Extension
import glob
import os
import platform
import re

def get_version():
    init_py = os.path.join(os.path.dirname(__file__), 'pypblib', '__init__.py')
    with open(init_py, encoding='utf-8') as f:
        content = f.read()
        major = re.search(r"VERSION_MAJOR\s*=\s*(\d+)", content)
        minor = re.search(r"VERSION_MINOR\s*=\s*(\d+)", content)
        micro = re.search(r"VERSION_MICRO\s*=\s*(\d+)", content)
        if major and minor and micro:
            return f"{major.group(1)}.{minor.group(1)}.{micro.group(1)}"
        return "0.0.4"

VERSION_STR = get_version()

# comma separated list of names
AUTHORS = 'Carlos Ansótegui, Toni Pacheco, Josep Pon'

# comma separated list of emails, following authors ordering
EMAILS = ''

# Short description
DESCRIPTION = ""

# Long description
with open('README.rst', encoding='utf-8') as f:
    README = f.read()

# Requirements
requirements = []
if os.path.exists('requirements.txt'):
    with open('requirements.txt', encoding='utf-8') as f:
        requirements = f.read().splitlines()

# Additional keyword arguments
kwargs = {
    'install_requires': requirements,
}

# Extensions
##############################################################################

EXTENSIONS = []

# PBLib
#######

PBLIB_ROOT_DIR = os.path.join('External', 'pblib')
PBLIB_ENC_DIR = os.path.join(PBLIB_ROOT_DIR, 'encoder')

PBLIB_SRCS = glob.glob(os.path.join(PBLIB_ROOT_DIR, '*.cpp'))
PBLIB_SRCS.extend(glob.glob(os.path.join(PBLIB_ENC_DIR, '*.cpp')))

PBLIB_MOD_ROOT_DIR = os.path.join('Modules', 'pblib')
PBLIB_MOD_SRCS = glob.glob(os.path.join(PBLIB_MOD_ROOT_DIR, '*.cpp'))
PBLIB_MOD_SRCS.extend(PBLIB_SRCS)

# Detect platform and compiler for appropriate flags
system = platform.system()
is_darwin = system == 'Darwin'
is_windows = system == 'Windows'
is_msys = 'MSYS' in os.environ.get('MSYSTEM', '')

# Check for MSYS2 MinGW/Clang compiler
msys_gcc = None
msys_gxx = None
for msys_path in [r'C:\msys64\mingw64\bin', r'C:\msys64\ucrt64\bin', r'C:\msys64\clang64\bin']:
    if os.path.exists(os.path.join(msys_path, 'gcc.exe')):
        msys_gcc = os.path.join(msys_path, 'gcc.exe')
        msys_gxx = os.path.join(msys_path, 'g++.exe')
        break

use_msys_gcc = is_windows and msys_gcc is not None

if is_darwin:
    EXTENSIONS.append(
        Extension('pypblib.pblib', sources=PBLIB_MOD_SRCS,
                  include_dirs=[PBLIB_ROOT_DIR, PBLIB_MOD_ROOT_DIR],
                  libraries=["c++"], extra_compile_args=["-std=c++11",
                                                         "--stdlib=libc++"])
    )
elif use_msys_gcc:
    EXTENSIONS.append(
        Extension('pypblib.pblib', sources=PBLIB_MOD_SRCS,
                  include_dirs=[PBLIB_ROOT_DIR, PBLIB_MOD_ROOT_DIR],
                  libraries=[], extra_compile_args=['-std=c++11'],
                  extra_link_args=[])
    )
else:
    EXTENSIONS.append(
        Extension('pypblib.pblib', sources=PBLIB_MOD_SRCS,
                  include_dirs=[PBLIB_ROOT_DIR, PBLIB_MOD_ROOT_DIR],
                  libraries=[], extra_compile_args=['-std=c++11'])
    )


##############################################################################

setup(
    name='pypblib',
    version=VERSION_STR,
    description=DESCRIPTION,
    long_description=README,
    long_description_content_type='text/plain',
    author=AUTHORS,
    author_email=EMAILS,
    url="https://arcadia.hardlog.udl.cat/hlog-tools/pypblib",
    license="",
    keywords='PBLib Pseudo-Boolean CNF PB',
    packages=['pypblib'],
    ext_modules=EXTENSIONS,
    zip_safe=True,
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Intended Audience :: Science/Research',
        'Natural Language :: English',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Operating System :: OS Independent',
        'Topic :: Scientific/Engineering',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
    ],
    **kwargs
)
