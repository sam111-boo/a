import sys

print("Checking installed libraries...")

try:
    import audioread
    import auto_gptq
    import av
    import babel
    import bitsandbytes
    import blis
    import brotli
    import catalogue
    import certifi
    import cffi
    import charset_normalizer  # Note: Uses underscore instead of hyphen
    import click
    import cloudpathlib
    import colorama
    import confection
    import contourpy
    import csvw
    import ctranslate2

    print("\n Success! All libraries imported successfully.")

except ImportError as e:
    print(f"\n Error: A library failed to import.")
    print(f"Details: {e}")
    sys.exit(1)
