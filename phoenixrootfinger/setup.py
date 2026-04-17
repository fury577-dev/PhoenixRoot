from setuptools import setup, find_packages

setup(
    name="phoenixrootfinger",
    version="0.2.0",
    author="fury577",
    description="Advanced web fingerprinting engine for PhoenixRoot",
    packages=find_packages(),
    install_requires=[
        "aiohttp",
        "beautifulsoup4",
        "colorama",
        "python-Wappalyzer",
        "lxml"
    ],
    entry_points={
        "console_scripts": [
            "phoenixrootfinger=phoenixrootfinger.cli:main"
        ]
    },
)
