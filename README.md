The Wild Bunch disassembly
==========================

A disassembly of the [Spectrum](https://en.wikipedia.org/wiki/ZX_Spectrum)
version of
[The Wild Bunch](https://en.wikipedia.org/wiki/The_Wild_Bunch_(video_game)),
created using [SkoolKit](https://skoolkit.ca).

The published game is mostly Sinclair BASIC with a small machine-code stub.
`LIST` is blocked after line 1; the recovered BASIC listing is on the HTML
**BASIC listing** page after you build.

Decide which number base you prefer and then click the corresponding link below
to browse the latest release:

* [The Wild Bunch disassembly](https://pobtastic.github.io/thewildbunch/) (hexadecimal; mirror [here](https://skoolkit.arcadegeek.co.uk/thewildbunch/))
* [The Wild Bunch disassembly](https://pobtastic.github.io/thewildbunch/dec/) (decimal; mirror [here](https://skoolkit.arcadegeek.co.uk/thewildbunch/dec/))

To build the current development version of the disassembly, first obtain
[SkoolKit](https://github.com/skoolkid/skoolkit). Then:

    $ skool2html.py -H sources/twb.skool

This builds the hexadecimal version. For decimal, use `-D` instead of `-H`.

To build an assembly language source file that can be fed to an assembler:

    $ skool2asm.py -H sources/twb.skool > twb.asm

Disclaimer
----------

You will need to own the original game in order to disassemble the game code.

1984 [Firebird Software Ltd](https://en.wikipedia.org/wiki/Telecomsoft#Firebird)
