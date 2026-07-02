Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict()
a={"name":"chandu","city":"addanki"}
print(a)
{'name': 'chandu', 'city': 'addanki'}
type(a)
<class 'dict'>
type(a)
<class 'dict'>
b={5,6,7,8,9,"name"}
type(b)
<class 'set'>
a={"name":"chandu","mailid":"priya@gmail.com","phoneno":123456789}
print(a)
{'name': 'chandu', 'mailid': 'priya@gmail.com', 'phoneno': 123456789}
a.keys()
dict_keys(['name', 'mailid', 'phoneno'])
a.values()
dict_values(['chandu', 'priya@gmail.com', 123456789])
a={"course":"python","institute":"codegnan"}
a.update({"name":"chandu"})
a
{'course': 'python', 'institute': 'codegnan', 'name': 'chandu'}
a.update({"year":"2026"},{"month":7})
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.update({"year":"2026"},{"month":7})
TypeError: update expected at most 1 argument, got 2
a.update({"year":"2026","month":7})
a
{'course': 'python', 'institute': 'codegnan', 'name': 'chandu', 'year': '2026', 'month': 7}
a={"year":2026,"month":"jult"}
a.setdefault("date",2)
2
a
{'year': 2026, 'month': 'jult', 'date': 2}
#delate
a={"time"12,"hour":1,"min":3)
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a={"time"12,"hour":1,"min":3}
SyntaxError: invalid syntax. Perhaps you forgot a comma?
a={"time":12,"hour":1,"min":3}
a.pop()
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("time")
12
a
{'hour': 1, 'min': 3}
a.popitem()
('min', 3)
a
{'hour': 1}
a={"colleage":"mlwe","branch":"it"}
a.get("colleage")
'mlwe'
a["branch"]
'it'
a
{'colleage': 'mlwe', 'branch': 'it'}
a["it']
  
SyntaxError: unterminated string literal (detected at line 1)
a["it"]
  
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    a["it"]
KeyError: 'it'


a={"hour":12,"min":3,"sec":60}
  
a.copy()
  
{'hour': 12, 'min': 3, 'sec': 60}
a
  
{'hour': 12, 'min': 3, 'sec': 60}
a.clear()
  
a
  
{}
b={}
  
b.update({"name":"chandu"})
  
b
...   
{'name': 'chandu'}
>>> 
...  
>>> a={"name":"chandu","course":"python","year":2026}
...   
>>> len(a)
...   
3
>>> a={"name":"chandu","city":"addaki","name":"chandu"}
...   
>>> print(a)
...   
{'name': 'chandu', 'city': 'addaki'}
>>> a={"name":"chandu","city":"addaki","name":"priya"}
...   
>>> print(a)
...   
{'name': 'priya', 'city': 'addaki'}
>>> a={"name1":"chandu","city":"addaki","name2":"chandu"}
...   
>>> print(a)
...   
{'name1': 'chandu', 'city': 'addaki', 'name2': 'chandu'}
>>> a={"idnos":[10,20,30,40,50],"name":["chandu","priya","saru"],"marks":[60,70,80]}
...   
>>> print(a)
...   
{'idnos': [10, 20, 30, 40, 50], 'name': ['chandu', 'priya', 'saru'], 'marks': [60, 70, 80]}
>>> type(a)
...   
<class 'dict'>
>>> a.keys()
...   
dict_keys(['idnos', 'name', 'marks'])
>>> a.values()
...   
dict_values([[10, 20, 30, 40, 50], ['chandu', 'priya', 'saru'], [60, 70, 80]])
>>> a.items()
...   
dict_items([('idnos', [10, 20, 30, 40, 50]), ('name', ['chandu', 'priya', 'saru']), ('marks', [60, 70, 80])])
