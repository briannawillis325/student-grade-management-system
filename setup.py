from setuptools import setup, find_packages

setup (
    name = "grade_system",
    version = "0.1.0",
    package_dir = {"": "src"},
    packages = find_packages (where = "src"),
    install_requires = ["typer"],
    entry_points = {
        "console_scripts": ["grade-system = grade_system.cli:app",],
        }
        author = "briannawillis325"
        author_email = "briannawillis325@gmail.com"
        description = "Student Grade Management System"
)