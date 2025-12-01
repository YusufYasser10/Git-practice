Welcome! This project is a Python tool designed to help you visualize and calculate the data for an 8-Bit Absolute Encoder.

If you are studying sensors or digital logic, you know that drawing a 256-sector disk by hand is nearly impossible. This script does the heavy lifting for you, generating a mathematically perfect, print-ready diagram and a complete truth table in seconds.

1- What It Does

When you run this script, it automatically:

Calculates the Gray Code for all 256 sectors (0 to 255).

Draws a professional-style Encoder Disk (.png) with clear track separation.

Exports a full Data Table (.xlsx) so you can check the Binary vs. Gray code values.

2- Setup & Installation

You'll need Python installed on your computer. To get the graphics and Excel features working, just install these three standard libraries:

pip install matplotlib pandas openpyxl

3- The 2 Outputs

The Diagram:

This is the visual representation of the encoder.

The Rings: There are 8 concentric tracks. The Innermost Track is the Most Significant Bit (B7), and the Outermost Track is the Least Significant Bit (B0).

The Style: We added white gaps between the rings and thin outlines to make it look like a technical schematic rather than a solid blob of black and white.

The Table:

This Excel file is your cheat sheet. It contains 256 rows of data:

Decimal: The position number (0–255).

Range: The exact degrees covered by that sector.

Binary vs. Gray: You can clearly see how the Gray code differs from standard binary to prevent errors.

4- Customization

Need a simpler 4-bit encoder or a massive 10-bit one?
Open encoder.py and look for the tracks = 8 line near the top. Change that number to whatever you need, and the script will handle the rest!
