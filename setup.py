from setuptools import setup, find_packages

setup(
    name="tree-emoji-generator",
    version="1.0.0",
    author="Ваше Имя",
    description="Генератор дерева файлов с эмодзи для README.md",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/ваш-username/tree-emoji-generator",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "tree-emoji=tree_generator:main",
        ],
    },
)