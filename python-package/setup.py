from setuptools import find_packages, setup

setup(
    name="employee_events",
    version="0.1.0",
    description="SQL query API for the employee events database",
    packages=find_packages(),
    package_data={"employee_events": ["employee_events.db"]},
    install_requires=["pandas"],
)
