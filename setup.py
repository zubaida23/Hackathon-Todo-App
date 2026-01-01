from setuptools import setup, find_packages

setup(
    name="todo-app",
    version="0.1.0",
    description="A command-line todo application built with clean architecture",
    packages=find_packages(),
    package_dir={"": "."},
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "todo=src.cli.main:main",
        ],
    },
    install_requires=[],
)