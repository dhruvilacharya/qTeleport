from setuptools import setup, find_packages

setup(
    name="qteleport",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "qiskit>=1.1,<2",
        "qiskit-aer>=0.13",
        "matplotlib>=3.8",
    ],
    python_requires=">=3.8",
)
