from setuptools import setup, find_packages

setup(
    name="neonweb",
    version="1.0.0",
    description="NeonWeb - Powerful web backend framework.",
    author="Neon Team",
    author_email="dev@neonlib.ai",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
