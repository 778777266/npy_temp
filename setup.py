# 启动入口

from setuptools import setup, find_packages

setup(
    name="python_template",
    version="0.1.0",
    description="A clean Python project template",
    author="Your Name",
    author_email="your@email.com",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
)
