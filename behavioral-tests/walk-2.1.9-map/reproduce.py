import runpy
t=runpy.run_path('tests/test_m0_docs.py')
for value in ['Replay fixture',' ','banana']:
 try:
  page=t['CONTROL'].replace('Replay fixture',value)
  t['check_register'](t['check_markup'](page),t['FIXTURES'])
  print(repr(value),'allowed')
 except ValueError as e:print(repr(value),'denied',str(e))
