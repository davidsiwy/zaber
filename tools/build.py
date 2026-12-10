"""Build all SEO pages: python3 tools/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages
import content_obory, content_navody, content_data, content_en, plan_cs, plan_en  # noqa: F401
for u in pages.finish():
    print(u)
