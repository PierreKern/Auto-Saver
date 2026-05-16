import os
import sys

chemin_src = os.path.abspath(os.path.join(os.path.dirname(__file__), "src"))

if chemin_src not in sys.path:
    sys.path.insert(0, chemin_src)

import main

if __name__ == "__main__":
    main.autosaver()