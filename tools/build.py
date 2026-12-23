"""Build all SEO pages: python3 tools/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages
import content_obory, content_navody, content_data, content_en, studie, slovnik, seznamy, napady, pojmy, pojmy2, navody2, navody3, plan_cs, plan_en  # noqa: F401
for u in pages.finish():
    print(u)
import pravni; pravni.run()  # podmínky, ochrana údajů, mazání dat, 404
import csp  # bezpečnostní politika do všech stránek, viz tools/csp.py
print('CSP:', len(csp.run()), 'stránek upraveno')
