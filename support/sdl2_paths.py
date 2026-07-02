Import("env")
import glob
import os
import shutil
import subprocess
import sys


def _homebrew_sdl_prefixes():
    """Return installed SDL2 prefixes for both old and current Homebrew names."""
    prefixes = []

    for formula in ("sdl2", "sdl2-compat"):
        try:
            prefix = subprocess.check_output(
                ["brew", "--prefix", formula], text=True, stderr=subprocess.DEVNULL
            ).strip()
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue
        if os.path.isdir(prefix):
            prefixes.append(prefix)

    # Keep compatibility with older installations whose opt symlink is stale.
    for cellar in ("/opt/homebrew/Cellar", "/usr/local/Cellar"):
        prefixes.extend(glob.glob(os.path.join(cellar, "sdl2*", "*")))

    return list(dict.fromkeys(os.path.realpath(path) for path in prefixes))


def _configure_sdl(prefixes):
    for prefix in prefixes:
        include_dir = os.path.join(prefix, "include")
        lib_dir = os.path.join(prefix, "lib")
        if os.path.isfile(os.path.join(include_dir, "SDL2", "SDL.h")):
            print(f"Found SDL include path: {include_dir}")
            env.Append(CPPPATH=[include_dir])
            if os.path.isdir(lib_dir):
                print(f"Found SDL library path: {lib_dir}")
                env.Append(LIBPATH=[lib_dir])
            return True
    return False

if sys.platform.startswith("darwin"):
    if not _configure_sdl(_homebrew_sdl_prefixes()):
        raise RuntimeError(
            "SDL2 headers were not found. Install them with `brew install sdl2`."
        )
elif sys.platform.startswith("win"):
    prefixes = [
        os.environ.get("MINGW_PREFIX"),
        os.path.dirname(os.path.dirname(shutil.which("gcc") or "")),
        r"C:\msys64\mingw64",
        r"C:\msys64\ucrt64",
    ]
    if not _configure_sdl(prefix for prefix in prefixes if prefix):
        raise RuntimeError(
            "SDL2 headers were not found. Install mingw-w64-x86_64-SDL2 with pacman."
        )
