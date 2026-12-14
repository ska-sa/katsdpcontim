"""
Patch AegeanTools==2.3.0 for compatibility with newer astropy/lmfit/scipy.
Fixed in AegeanTools>=2.3.4 but that requires numpy>=2.0 which conflicts
with the base image numpy<2.0 constraint (pycuda==2024.1).
"""
import site
import os
import re

base = site.getsitepackages()[0]

# Patch fits_tools.py: handle cube_index=None for newer astropy
ft = os.path.join(base, 'AegeanTools/fits_tools.py')
content = open(ft).read()
old = ('    with fits.open(filename, memmap=True, '
       'do_not_scale_image_data=True) as a:')
new = ('    if cube_index is None:\n        cube_index = 0\n'
       '    with fits.open(filename, memmap=True, '
       'do_not_scale_image_data=True) as a:')
open(ft, 'w').write(content.replace(old, new))
print('Patched fits_tools.py')

# Patch fitting.py and source_finder.py: int() casts for newer lmfit/scipy
for fname in ['AegeanTools/fitting.py', 'AegeanTools/source_finder.py']:
    path = os.path.join(base, fname)
    content = open(path).read()
    content = re.sub(
        r'range\((\w+)\[([^\]]+)\]\.value\)',
        r'range(int(\1[\2].value))',
        content)
    content = re.sub(
        r'(\w+)\s*\|=\s*(\w+)\[([^\]]+)\]\.value',
        r'\1 |= int(\2[\3].value)',
        content)
    open(path, 'w').write(content)
    print(f'Patched {fname}')

print('AegeanTools patched successfully')
