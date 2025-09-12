from setuptools import setup, find_packages

setup(
    name="wia-pincode",
    version="1.0.0",
    author="WIA Family",
    author_email="contact@wiapincode.com",
    description="Python SDK for WIA Pin Code System",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/wia-family/wia-pincode-sdk-python",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)
