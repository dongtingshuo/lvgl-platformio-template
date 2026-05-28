# LVGL PlatformIO Template

[![CI](https://github.com/dongtingshuo/lvgl-platformio-template/actions/workflows/ci.yml/badge.svg)](https://github.com/dongtingshuo/lvgl-platformio-template/actions/workflows/ci.yml)

Template project for running LVGL with PlatformIO. It supports a desktop SDL2
emulator and the STM32F429 Discovery board, with a clean structure you can use
as a starting point for your own UI projects.

## Features

- LVGL demo wired for both PC (SDL2) and STM32F429 Discovery.
- PlatformIO environments preconfigured for emulator and hardware builds.
- HAL adapters and SDL2 drivers under a dedicated `hal/` tree.
- CI build on Linux, macOS, and Windows.

## Requirements

- Visual Studio Code + PlatformIO extension
- Python 3
- SDL2 (for desktop emulator)

## Quick start

1. Open this folder in VS Code.
2. Install the PlatformIO extension when prompted.
3. Build or run from the PlatformIO sidebar.

## Screenshot

![PlatformIO Explorer](support/pio_explorer.jpg)

### Build/Run with CLI

```sh
pio run -e emulator_64bits
pio run -e emulator_64bits -t execute
pio run -e stm32f429_disco
```

## Install SDL2

**Linux (Ubuntu, Debian, ...)**

```sh
sudo apt-get install libsdl2-dev
```

**macOS (Homebrew)**

```sh
brew install sdl2
```

On Apple Silicon, if you see x86_64/arm64 linker mismatches, either add
`-arch arm64` to `build_flags` or run the emulator via system Python:

```sh
pio run -e emulator_64bits -t execute
```

**Windows (MSYS2)**

```sh
pacman -S mingw-w64-x86_64-gcc mingw-w64-x86_64-SDL2
```

Then add the MSYS2 `mingw64/bin` path to your system `PATH`.

## Project structure

```
.
├─ hal/           # Hardware/SDL2 adapters
├─ lib/           # Local libraries
├─ src/           # Application code
├─ support/       # Helper scripts/assets
├─ test/          # PlatformIO tests
└─ platformio.ini # Build environments
```

## Notes

- The emulator environment uses SDL2 and compiles LVGL demos by default.
- Remove demo build flags if you want a clean application skeleton.

## License and credits

MIT License. This project is based on the LVGL PlatformIO example and includes
LVGL under its license. See [LICENSE](LICENSE) for details.
