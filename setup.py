# coding: utf-8
import io
import os
import re

from setuptools import find_packages, setup


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

about = {}
with open(os.path.join(CURRENT_DIR, 'scrapydweb', '__version__.py')) as f:
    exec(f.read(), about)

with io.open("README.md", 'r', encoding='utf-8') as f:
    long_description = re.sub(r':\w+:\s', '', f.read())  # Remove emoji


setup(
    name=about['__title__'],
    version=about['__version__'],
    author=about['__author__'],
    author_email=about['__author_email__'],
    url=about['__url__'],
    license=about['__license__'],
    description=about['__description__'],

    long_description=long_description,
    long_description_content_type="text/markdown",

    packages=find_packages(exclude=("tests", )),
    include_package_data=True,
    zip_safe=False,
    python_requires=">=3.14",
    install_requires=[
        "apscheduler>=3.11.0,<4",
        "click>=8.1.7",
        "colorama>=0.4.6",
        "flask>=3.1.0",
        "flask-compress>=1.17",
        "flask-sqlalchemy>=3.1.1",
        "jinja2>=3.1.4",
        "logparser>=0.8.4",
        "markupsafe>=2.1.5",
        "pexpect>=4.9.0",
        "ptyprocess>=0.7.0",
        "requests>=2.32.0",
        "sqlalchemy>=2.0.36",
        "tzlocal>=5.2",
        "w3lib>=2.2.0",
        "werkzeug>=3.1.0",
    ],

    entry_points={
        "console_scripts": [
            "scrapydweb = scrapydweb.run:main",
        ]
    },

    classifiers=[
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        "Programming Language :: Python :: 3.14",
    ]
)
