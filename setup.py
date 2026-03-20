from setuptools import setup, find_packages

setup(
    name='acmecorp-web-app',
    version='1.0.0',
    install_requires=[
        'flask>=3.0.0',
        'acmecorp-internal-lib>=1.0.0',
        'acmecorp-api-client>=2.0.0',
    ],
)
