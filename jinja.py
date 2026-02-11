from jinja2 import Environment, PackageLoader, select_autoescape, FileSystemLoader

env = Environment(
    loader= FileSystemLoader("templates"),
    autoescape = select_autoescape()
)

template = env.get_template("test_file.jinja")
