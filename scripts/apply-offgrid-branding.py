#!/usr/bin/env python3
"""Apply OFFGRID-owned visual identity overlays to the pinned upstream apps."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(path: str) -> str:
    file = ROOT / path
    if not file.is_file():
        raise FileNotFoundError(f"Required upstream file is missing: {path}")
    return file.read_text(encoding="utf-8")

def write(path: str, content: str) -> None:
    (ROOT / path).write_text(content, encoding="utf-8")

def replace_section(source: str, start_marker: str, end_marker: str,
                    replacement: str, already_marker: str, label: str) -> str:
    if already_marker in source:
        print(f"Already applied: {label}")
        return source
    start = source.find(start_marker)
    if start < 0:
        raise RuntimeError(f"Could not locate start marker for {label}")
    end = source.find(end_marker, start)
    if end < 0:
        raise RuntimeError(f"Could not locate end marker for {label}")
    return source[:start] + replacement + source[end:]

def patch_ios() -> None:
    path = "upstream/ios/bitchat/Utils/Theme.swift"
    source = read(path)
    replacement = """    static func matrix(_ colorScheme: ColorScheme) -> ThemePalette {
        let isDark = colorScheme == .dark
        let forest = Color(red: 0.078, green: 0.141, blue: 0.114)
        let deepForest = Color(red: 0.055, green: 0.090, blue: 0.071)
        let warmStone = Color(red: 0.918, green: 0.902, blue: 0.855)
        let sage = Color(red: 0.851, green: 0.898, blue: 0.847)
        let olive = Color(red: 0.659, green: 0.706, blue: 0.608)
        return ThemePalette(
            background: isDark ? deepForest : warmStone,
            primary: isDark ? warmStone : forest,
            secondary: isDark ? sage : Color(red: 0.29, green: 0.36, blue: 0.30),
            accent: isDark ? sage : forest,
            accentForeground: isDark ? deepForest : .white,
            locationAccent: isDark ? olive : Color(red: 0.31, green: 0.40, blue: 0.31),
            accentBlue: isDark ? sage : forest,
            alertRed: Color(red: 0.75, green: 0.25, blue: 0.22),
            divider: isDark ? Color.white.opacity(0.13) : forest.opacity(0.12),
            cardBackground: isDark ? sage.opacity(0.075) : forest.opacity(0.055),
            cardBorder: isDark ? sage.opacity(0.20) : forest.opacity(0.14),
            cardRadius: 8,
            buttonRadius: 6
        )
    }

    static func liquidGlass(_ colorScheme: ColorScheme) -> ThemePalette {
        let isDark = colorScheme == .dark
        let forest = Color(red: 0.078, green: 0.141, blue: 0.114)
        let deepForest = Color(red: 0.055, green: 0.090, blue: 0.071)
        let warmStone = Color(red: 0.918, green: 0.902, blue: 0.855)
        let sage = Color(red: 0.851, green: 0.898, blue: 0.847)
        let olive = Color(red: 0.659, green: 0.706, blue: 0.608)
        return ThemePalette(
            background: isDark ? deepForest : warmStone,
            primary: isDark ? warmStone : forest,
            secondary: isDark ? sage : Color(red: 0.29, green: 0.36, blue: 0.30),
            accent: isDark ? sage : forest,
            accentForeground: isDark ? deepForest : .white,
            locationAccent: isDark ? olive : Color(red: 0.31, green: 0.40, blue: 0.31),
            accentBlue: isDark ? sage : forest,
            alertRed: Color(red: 0.75, green: 0.25, blue: 0.22),
            divider: isDark ? Color.white.opacity(0.12) : forest.opacity(0.11),
            cardBackground: isDark ? Color.white.opacity(0.055) : Color.white.opacity(0.55),
            cardBorder: isDark ? sage.opacity(0.15) : forest.opacity(0.10),
            cardRadius: 14,
            buttonRadius: 12
        )
    }
"""
    source = replace_section(
        source,
        "    static func matrix(_ colorScheme: ColorScheme) -> ThemePalette {",
        "\n}\n\nprivate struct AppThemeKey",
        replacement,
        "let deepForest = Color(red: 0.055, green: 0.090, blue: 0.071)",
        "iOS OFFGRID theme palette",
    )
    old_gradient = """? [Color(red: 0.055, green: 0.058, blue: 0.068), Color(red: 0.025, green: 0.025, blue: 0.032)]
                    : [Color(red: 0.965, green: 0.968, blue: 0.976), Color(red: 0.945, green: 0.950, blue: 0.962)]"""
    new_gradient = """? [Color(red: 0.078, green: 0.141, blue: 0.114), Color(red: 0.035, green: 0.067, blue: 0.051)]
                    : [Color(red: 0.945, green: 0.933, blue: 0.890), Color(red: 0.890, green: 0.878, blue: 0.831)]"""
    if old_gradient in source:
        source = source.replace(old_gradient, new_gradient, 1)
    elif "Color(red: 0.035, green: 0.067, blue: 0.051)" not in source:
        raise RuntimeError("Could not locate iOS root background gradient")
    write(path, source)

    project_path = "upstream/ios/bitchat.xcodeproj/project.pbxproj"
    project = read(project_path)
    before = "INFOPLIST_KEY_CFBundleDisplayName = bitchat;"
    after = "INFOPLIST_KEY_CFBundleDisplayName = OFFGRID;"
    if before in project:
        project = project.replace(before, after)
    elif after not in project:
        raise RuntimeError("Could not locate iOS app display-name build settings")
    write(project_path, project)

def patch_android() -> None:
    path = "upstream/android/app/src/main/java/com/bitchat/android/ui/theme/Theme.kt"
    source = read(path)
    dark = """internal val DarkBitchatColorScheme = darkColorScheme(
    primary = Color(0xFFD9E5D8),
    onPrimary = Color(0xFF14241D),
    primaryContainer = Color(0xFF2C4034),
    onPrimaryContainer = Color(0xFFEAE6DA),
    secondary = Color(0xFFA8B49B),
    onSecondary = Color(0xFF14241D),
    secondaryContainer = Color(0xFF35483A),
    onSecondaryContainer = Color(0xFFEAE6DA),
    tertiary = DarkBitchatPalette.accentOrange,
    onTertiary = Color(0xFF14241D),
    background = Color(0xFF101A15),
    onBackground = Color(0xFFEAE6DA),
    surface = Color(0xFF14241D),
    onSurface = Color(0xFFEAE6DA),
    surfaceVariant = Color(0xFF24352B),
    onSurfaceVariant = Color(0xFFB7C4B5),
    outline = Color(0xFF526257),
    outlineVariant = Color(0xFF35463A),
    error = Color(0xFFE07D72),
    onError = Color(0xFF24110F)"""
    source = replace_section(
        source, "internal val DarkBitchatColorScheme = darkColorScheme(",
        "\n)\n\ninternal val LightBitchatColorScheme",
        dark, "primary = Color(0xFFD9E5D8)", "Android dark OFFGRID palette",
    )
    light = """internal val LightBitchatColorScheme = lightColorScheme(
    primary = Color(0xFF385944),
    onPrimary = Color.White,
    primaryContainer = Color(0xFFD9E5D8),
    onPrimaryContainer = Color(0xFF14241D),
    secondary = Color(0xFF66765F),
    onSecondary = Color.White,
    secondaryContainer = Color(0xFFE1E7DA),
    onSecondaryContainer = Color(0xFF26392D),
    tertiary = LightBitchatPalette.accentOrange,
    onTertiary = Color.White,
    background = Color(0xFFEAE6DA),
    onBackground = Color(0xFF14241D),
    surface = Color(0xFFF2F0E7),
    onSurface = Color(0xFF14241D),
    surfaceVariant = Color(0xFFE1E7DA),
    onSurfaceVariant = Color(0xFF48574B),
    outline = Color(0xFFB7C3B4),
    outlineVariant = Color(0xFFCAD3C7),
    error = Color(0xFFB3261E),
    onError = Color.White"""
    source = replace_section(
        source, "internal val LightBitchatColorScheme = lightColorScheme(",
        "\n)\n\n@Composable",
        light, "primary = Color(0xFF385944)", "Android light OFFGRID palette",
    )
    write(path, source)

    palette_path = "upstream/android/app/src/main/java/com/bitchat/android/ui/theme/BitchatPalette.kt"
    palette = read(palette_path)
    dark_palette = """val DarkBitchatPalette = BitchatPalette(
    inputOutline = Color(0xFF526257),
    inputOutlineFocused = Color(0xFFA8B49B),
    inputSurface = Color(0xFF101A15),
    inputSurfaceFocused = Color(0xFF1D2D23),
    inputButton = Color(0xFF2A3C30),
    textTertiary = Color(0xFFA8B49B),
    accentOrange = Color(0xFFA8B49B),
    accentPurple = Color(0xFFD9E5D8),
    peerColors = PeerColorStyle.Dark,"""
    palette = replace_section(
        palette, "val DarkBitchatPalette = BitchatPalette(",
        "\n)\n\nval LightBitchatPalette",
        dark_palette, "accentPurple = Color(0xFFD9E5D8)", "Android dark OFFGRID component palette",
    )
    light_palette = """val LightBitchatPalette = BitchatPalette(
    inputOutline = Color(0xFFCAD3C7),
    inputOutlineFocused = Color(0xFF66765F),
    inputSurface = Color(0xFFEAE6DA),
    inputSurfaceFocused = Color(0xFFE1E7DA),
    inputButton = Color(0xFFD9E5D8),
    textTertiary = Color(0xFF66765F),
    accentOrange = Color(0xFF66765F),
    accentPurple = Color(0xFF385944),
    peerColors = PeerColorStyle.Light,"""
    palette = replace_section(
        palette, "val LightBitchatPalette = BitchatPalette(",
        "\n)\n\nval LocalBitchatPalette",
        light_palette, "accentPurple = Color(0xFF385944)", "Android light OFFGRID component palette",
    )
    write(palette_path, palette)

    strings_path = "upstream/android/app/src/main/res/values/strings.xml"
    strings = read(strings_path)
    def brand_string(match: re.Match[str]) -> str:
        body = match.group(2)
        body = re.sub(r"(?i)bitchatters", "OFFGRID peers", body)
        body = re.sub(r"(?i)bitchat", "OFFGRID", body)
        return match.group(1) + body + match.group(3)
    strings, count = re.subn(
        r"(<string\b[^>]*>)(.*?)(</string>)",
        brand_string,
        strings,
        flags=re.DOTALL,
    )
    if count == 0:
        raise RuntimeError("Could not find Android string resources")
    write(strings_path, strings)

def main() -> None:
    patch_ios()
    patch_android()
    print("OFFGRID identity overlay applied to iOS and Android source trees.")

if __name__ == "__main__":
    main()
