"""Chain 900: held_public's own check over paths it does not walk (runs/ is published with the repository).
Usage: python held_public_runs.py <top>[,<top>...] -- <held_public arguments>"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "warehouse"))
import held_public
tops = sys.argv[1].split(",")
held_public.PUBLIC = tuple(tops)
sys.exit(held_public.main(sys.argv[3:]))
