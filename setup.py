import os
import re
import setuptools
import subprocess

# Version used when git is not available (e.g. installing from the Zenodo zip).
# Keep this equal to the release tag (without the leading "v").
FALLBACK_VERSION = "4.1.0"


def get_version():
    try:
        tag = subprocess.check_output(
            ['git', 'describe', '--tag', '--abbrev=0'],
            stderr=subprocess.DEVNULL,
        ).decode('ascii').strip()
        tag = tag.lstrip('v')
        # Use the git tag only if it is a valid Python version number (e.g. 4.1.0)
        if re.fullmatch(r'\d+(\.\d+)*((a|b|rc)\d+)?(\.post\d+)?', tag):
            return tag
    except Exception:
        pass
    return FALLBACK_VERSION


version = get_version()

setuptools.setup(
    name="NeuROM-Py",
    version=version,
    author="Alexandre Daby-Seesaram, Katerina Skardova, Martin Genet",
    author_email="[alexandre.daby-seesaram,katerina.skardova,martin.genet]@polytechnique.edu",
    description="NeuROM, a NN-PGD architecture based on the HiDeNN Framework (Finite Element Neural Network Interpolation)",
    long_description = open("README.md", "r").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/AlexandreDabySeesaram/NeuROM",
    package_dir = {
    'neurom.src': 'neurom/src',
    'neurom.Post': 'neurom/Post'},
    packages=['neurom', 'neurom.src', 'neurom.Post'],                            # Automatically finds neurom and its subpackages
    entry_points={
        'console_scripts': [
            'neurom = neurom:main',
        ],
    },
    license="GPLv3",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        "Operating System :: OS Independent",
    ],
    install_requires=["argparse","torch", "matplotlib", "meshio", "numpy", "ipython", "scipy", "gmsh", "vtk", "pyvista"],
)
