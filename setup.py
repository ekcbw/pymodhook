import site,sys,os,shutil,subprocess,shlex
from setuptools import setup

try:
    os.chdir(os.path.split(__file__)[0])
    sys.path.append(os.getcwd())
except Exception:pass
sys.path.extend(site.getsitepackages()+[site.getusersitepackages()])
import pymodhook

if "sdist" in sys.argv[1:]:
    long_desc=open("README.md",encoding="utf-8").read()
else:
    long_desc=""

desc=pymodhook.__doc__.replace('\n','')

setup(
    name='pymodhook',
    version=pymodhook.__version__,
    description=desc,
    long_description_content_type="text/markdown",
    long_description=long_desc,
    author="ekcbw",
    author_email="u81430728@163.com",
    url="https://github.com/ekcbw/pymodhook",
    py_modules=['pymodhook'],
    packages=["."],
    include_package_data=True,
    keywords=["python","module","hook","reverse","dynamic","逆向"],
    classifiers=[
        "Programming Language :: Python",
        "Topic :: Software Development :: Debuggers",
        "Topic :: Software Development :: Bug Tracking",
        "Topic :: Software Development :: Object Brokering",
        "Topic :: Software Development :: Testing"],
    install_requires=["pyobject>=1.3.2"],
)
