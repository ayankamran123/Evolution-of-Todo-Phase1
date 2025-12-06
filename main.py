import runpy

import sys

import os



# Project root ko path mein add karein

sys.path.append(os.getcwd())



# App ko run karein (Bilkul waise jaise -m command karti hai)

try:

    runpy.run_module("src.phase_1.main", run_name="__main__")

except ImportError as e:

    print(f"Error: {e}")

    print("Check karein ke aap 'Console_APP' folder mein hain.")

except Exception as e:

    print(f"An error occurred: {e}")
