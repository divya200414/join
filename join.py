Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #join()
>>> a="python","java","c","c++"
>>> ""join(a)
SyntaxError: invalid syntax
>>> "".join(a)
'pythonjavacc++'
>>> " ".jion(a)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    " ".jion(a)
AttributeError: 'str' object has no attribute 'jion'
>>> "  ".join(a)
'python  java  c  c++'
>>> "k".join(a)
'pythonkjavakckc++'
