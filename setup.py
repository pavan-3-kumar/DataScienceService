from setuptools import setup,find_packages

install_requires = ['Flask==3.1.2',
'kafka_python==2.3.0',
'langchain_core==1.2.5',
'langchain_mistralai==1.1.1',
'langchain_openai==1.1.6',
'pydantic==2.12.5',
'python-dotenv==1.2.1',
]

setup(
    name = 'ds_service',
    version = '1.0',
    packages = find_packages('src'),
    package_dir = {'':'src'},
    install_requires = install_requires,
    include_package_data = True
)