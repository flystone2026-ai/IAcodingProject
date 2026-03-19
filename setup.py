#!/usr/bin/env python
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

setup(
    name="IAcodingProject",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        # 添加依赖
    ],
    entry_points={
        "console_scripts": [
            "iacoding=main:main",
        ],
    },
)